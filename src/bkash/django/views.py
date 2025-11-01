import hashlib
import hmac
import json
import logging
from typing import Union

from django.conf import settings
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import BkashPayment
from .signals import payment_completed, payment_failed

logger = logging.getLogger(__name__)


def verify_webhook_signature(request_body: bytes, signature: str) -> bool:
    """
    Verify bKash webhook signature using HMAC SHA256.

    Args:
        request_body: Raw request body
        signature: Signature from X-Webhook-Signature header

    Returns:
        True if signature is valid
    """
    webhook_secret = settings.BKASH.get("WEBHOOK_SECRET", "").encode()

    computed_signature = hmac.new(
        webhook_secret,
        request_body,
        hashlib.sha256,
    ).hexdigest()

    return hmac.compare_digest(computed_signature, signature)


@csrf_exempt
@require_POST
def bkash_webhook(request: HttpRequest) -> HttpResponse:
    """
    Handle bKash webhook notifications.

    Verifies signature and processes payment status updates.
    """
    # Get signature from header
    signature = request.headers.get("X-Webhook-Signature", "")

    # Verify signature if enabled
    if settings.BKASH.get("VERIFY_WEBHOOK_SIGNATURE", True):
        if not signature:
            logger.warning("Webhook received without signature")
            return JsonResponse({"error": "Missing signature"}, status=401)

        if not verify_webhook_signature(request.body, signature):
            logger.warning("Invalid webhook signature")
            return JsonResponse({"error": "Invalid signature"}, status=401)

    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        logger.error("Invalid JSON in webhook payload")
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    # Extract webhook data
    event_type = payload.get("eventType")
    payment_id = payload.get("paymentID")
    trx_id = payload.get("trxID")
    status = payload.get("transactionStatus")

    logger.info(
        f"Webhook received: event={event_type}, "
        f"payment_id={payment_id}, status={status}"
    )

    # Process based on event type
    if event_type == "PaymentCompleted":
        try:
            payment = BkashPayment.objects.get(payment_id=payment_id)
            payment.mark_as_completed(
                trx_id=trx_id,
                customer_msisdn=payload.get("customerMsisdn"),
            )

            # Trigger signal
            payment_completed.send(
                sender=BkashPayment,
                payment=payment,
                webhook_data=payload,
            )

            logger.info(f"Payment {payment_id} marked as completed")

        except BkashPayment.DoesNotExist:
            logger.error(f"Payment {payment_id} not found")
            return JsonResponse({"error": "Payment not found"}, status=404)

    elif event_type == "PaymentFailed":
        try:
            payment = BkashPayment.objects.get(payment_id=payment_id)
            payment.mark_as_failed(
                error_message=payload.get("statusMessage", "Payment failed"),
            )

            # Trigger signal
            payment_failed.send(
                sender=BkashPayment,
                payment=payment,
                webhook_data=payload,
            )

            logger.info(f"Payment {payment_id} marked as failed")

        except BkashPayment.DoesNotExist:
            logger.error(f"Payment {payment_id} not found")
            return JsonResponse({"error": "Payment not found"}, status=404)

    return HttpResponse(status=200)


@csrf_exempt
def bkash_callback(request: HttpRequest) -> Union[JsonResponse, HttpResponse]:
    """
    Handle bKash callback after user completes payment in bKash app.

    This view receives the callback from bKash and executes the payment.
    """
    payment_id = request.GET.get("paymentID")
    status = request.GET.get("status")

    if not payment_id:
        return JsonResponse({"error": "Missing paymentID"}, status=400)

    if status == "success":
        try:
            # Get payment from database
            payment = BkashPayment.objects.get(payment_id=payment_id)

            # Execute payment using bKash client
            from bkash.client import BkashClient

            client = BkashClient(
                app_key=settings.BKASH["APP_KEY"],
                app_secret=settings.BKASH["APP_SECRET"],
                username=settings.BKASH["USERNAME"],
                password=settings.BKASH["PASSWORD"],
                sandbox=settings.BKASH.get("SANDBOX", True),
            )

            result = client.execute_payment(payment_id)

            if result.is_completed:
                payment.mark_as_completed(
                    trx_id=result.trxID,
                    customer_msisdn=result.customerMsisdn,
                )

                # Redirect to success URL
                return JsonResponse(
                    {
                        "status": "success",
                        "message": "Payment completed successfully",
                        "trx_id": result.trxID,
                    }
                )
            else:
                payment.mark_as_failed(error_message=result.statusMessage)
                return JsonResponse(
                    {
                        "status": "failed",
                        "message": result.statusMessage,
                    },
                    status=400,
                )

        except BkashPayment.DoesNotExist:
            return JsonResponse({"error": "Payment not found"}, status=404)
        except Exception as e:
            logger.exception(f"Error executing payment {payment_id}")
            return JsonResponse({"error": str(e)}, status=500)

    elif status in ["cancel", "failure"]:
        try:
            payment = BkashPayment.objects.get(payment_id=payment_id)
            payment.status = (
                BkashPayment.Status.CANCELLED
                if status == "cancel"
                else BkashPayment.Status.FAILED
            )
            payment.save()
        except BkashPayment.DoesNotExist:
            pass

        return JsonResponse(
            {
                "status": status,
                "message": f"Payment {status}",
            }
        )

    return JsonResponse({"error": "Invalid status"}, status=400)

from typing import Any, Union

import httpx

from .auth import AuthenticationManager
from .exceptions import NetworkError, PaymentError, ValidationError
from .models.payment import (
    CreatePaymentRequest,
    CreatePaymentResponse,
    ExecutePaymentRequest,
    ExecutePaymentResponse,
    QueryPaymentResponse,
)


class BkashClient:
    """
    Synchronous bKash API client.

    Provides methods for payment operations, refunds, and transaction queries.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        username: str,
        password: str,
        sandbox: bool = True,
        timeout: int = 30,
    ) -> None:  # type: ignore[no-untyped-def]
        self.sandbox = sandbox
        self.timeout = timeout

        base_url = (
            "https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized"
            if sandbox
            else "https://tokenized.pay.bka.sh/v1.2.0-beta/tokenized"
        )

        self.auth = AuthenticationManager(
            app_key=app_key,
            app_secret=app_secret,
            username=username,
            password=password,
            base_url=base_url,
            timeout=timeout,
        )
        self.base_url = base_url

    def create_payment(
        self,
        amount: Union[str, float],
        invoice_number: str,
        payer_reference: str,
        callback_url: str,
        mode: str = "0011",
        intent: str = "sale",
        **kwargs: Any,
    ) -> CreatePaymentResponse:
        """
        Create a payment request.

        Args:
            amount: Payment amount
            invoice_number: Merchant invoice number
            payer_reference: Payer reference ID
            callback_url: Callback URL for payment status
            mode: Payment mode (0011: wallet, 0001: agreement)
            intent: Payment intent (sale or authorization)
            **kwargs: Additional payment parameters

        Returns:
            CreatePaymentResponse with payment details

        Raises:
            PaymentError: If payment creation fails
            ValidationError: If request validation fails
        """
        try:
            request_data = CreatePaymentRequest(
                mode=mode,
                payerReference=payer_reference,
                callbackURL=callback_url,
                amount=str(amount),
                intent=intent,
                merchantInvoiceNumber=invoice_number,
                **kwargs,
            )
        except Exception as e:
            raise ValidationError(f"Invalid payment request: {str(e)}")

        url = f"{self.base_url}/checkout/create"
        headers = self.auth.get_headers()

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(
                    url,
                    headers=headers,
                    json=request_data.model_dump(exclude_none=True),
                )
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        response_data = CreatePaymentResponse(**response.json())

        if not response_data.is_success:
            raise PaymentError(
                f"Payment creation failed: {response_data.statusMessage}",
                status_code=response_data.statusCode,
                response_data=response.json(),
            )

        return response_data

    def execute_payment(self, payment_id: str) -> ExecutePaymentResponse:
        """
        Execute a payment after user authorization.

        Args:
            payment_id: Payment ID from create_payment

        Returns:
            ExecutePaymentResponse with transaction details

        Raises:
            PaymentError: If payment execution fails
        """
        request_data = ExecutePaymentRequest(paymentID=payment_id)
        url = f"{self.base_url}/checkout/execute"
        headers = self.auth.get_headers()

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(
                    url,
                    headers=headers,
                    json=request_data.model_dump(),
                )
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        response_data = ExecutePaymentResponse(**response.json())

        if not response_data.is_completed:
            raise PaymentError(
                f"Payment execution failed: {response_data.statusMessage}",
                status_code=response_data.statusCode,
                response_data=response.json(),
            )

        return response_data

    def query_payment(self, payment_id: str) -> QueryPaymentResponse:
        """
        Query payment status.

        Args:
            payment_id: Payment ID to query

        Returns:
            QueryPaymentResponse with current payment status
        """
        url = f"{self.base_url}/checkout/payment/status"
        headers = self.auth.get_headers()
        payload = {"paymentID": payment_id}

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(url, headers=headers, json=payload)
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        return QueryPaymentResponse(**response.json())


class AsyncBkashClient:
    """
    Asynchronous bKash API client.

    Async version of BkashClient for concurrent operations.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        username: str,
        password: str,
        sandbox: bool = True,
        timeout: int = 30,
    ) -> None:  # type: ignore[no-untyped-def]
        self.sandbox = sandbox
        self.timeout = timeout

        base_url = (
            "https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized"
            if sandbox
            else "https://tokenized.pay.bka.sh/v1.2.0-beta/tokenized"
        )

        self.auth = AuthenticationManager(
            app_key=app_key,
            app_secret=app_secret,
            username=username,
            password=password,
            base_url=base_url,
            timeout=timeout,
        )
        self.base_url = base_url

    async def create_payment(
        self,
        amount: Union[str, float],
        invoice_number: str,
        payer_reference: str,
        callback_url: str,
        mode: str = "0011",
        intent: str = "sale",
        **kwargs: Any,
    ) -> CreatePaymentResponse:
        """Async version of create_payment."""
        try:
            request_data = CreatePaymentRequest(
                mode=mode,
                payerReference=payer_reference,
                callbackURL=callback_url,
                amount=str(amount),
                intent=intent,
                merchantInvoiceNumber=invoice_number,
                **kwargs,
            )
        except Exception as e:
            raise ValidationError(f"Invalid payment request: {str(e)}")

        url = f"{self.base_url}/checkout/create"
        headers = await self.auth.get_headers_async()

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    url,
                    headers=headers,
                    json=request_data.model_dump(exclude_none=True),
                )
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        response_data = CreatePaymentResponse(**response.json())

        if not response_data.is_success:
            raise PaymentError(
                f"Payment creation failed: {response_data.statusMessage}",
                status_code=response_data.statusCode,
                response_data=response.json(),
            )

        return response_data

    # ... similar async implementations for execute_payment, query_payment, etc.

from typing import Optional

from django.conf import settings
from django.db import models
from django.utils import timezone


class BkashPayment(models.Model):
    """
    Optional model for tracking bKash payments.

    Stores payment lifecycle for auditing and reconciliation.
    """

    class Status(models.TextChoices):
        INITIATED = "INITIATED", "Initiated"
        PENDING = "PENDING", "Pending"
        COMPLETED = "COMPLETED", "Completed"
        FAILED = "FAILED", "Failed"
        CANCELLED = "CANCELLED", "Cancelled"
        REFUNDED = "REFUNDED", "Refunded"

    # Primary identifiers
    payment_id = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
        help_text="bKash payment ID",
    )
    trx_id = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True,
        db_index=True,
        help_text="bKash transaction ID",
    )

    # Merchant data
    merchant_invoice_number = models.CharField(
        max_length=50,
        db_index=True,
        help_text="Merchant invoice number",
    )
    payer_reference = models.CharField(
        max_length=50,
        help_text="Payer reference ID",
    )

    # Payment details
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Payment amount",
    )
    currency = models.CharField(
        max_length=3,
        default="BDT",
    )
    intent = models.CharField(
        max_length=20,
        default="sale",
    )
    mode = models.CharField(
        max_length=4,
        help_text="Payment mode (0011, 0001)",
    )

    # Status tracking
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.INITIATED,
        db_index=True,
    )

    # Customer information
    customer_msisdn = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        help_text="Customer mobile number",
    )

    # URLs
    bkash_url = models.URLField(
        null=True,
        blank=True,
        help_text="bKash payment URL",
    )
    callback_url = models.URLField(
        help_text="Callback URL",
    )

    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )
    updated_at = models.DateTimeField(auto_now=True)
    payment_create_time = models.DateTimeField(null=True, blank=True)
    payment_execute_time = models.DateTimeField(null=True, blank=True)
    completed_time = models.DateTimeField(null=True, blank=True)

    # Additional data
    raw_request = models.JSONField(
        default=dict,
        help_text="Raw request data",
    )
    raw_response = models.JSONField(
        default=dict,
        help_text="Raw response data",
    )
    error_message = models.TextField(
        null=True,
        blank=True,
        help_text="Error message if payment failed",
    )

    # Foreign key (optional - link to your user/order model)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="bkash_payments",
    )

    class Meta:
        db_table = "bkash_payments"
        verbose_name = "bKash Payment"
        verbose_name_plural = "bKash Payments"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-created_at", "status"]),
            models.Index(fields=["merchant_invoice_number", "status"]),
        ]

    def __str__(self) -> str:
        return f"{self.merchant_invoice_number} - {self.status}"

    def mark_as_completed(
        self, trx_id: str, customer_msisdn: Optional[str] = None
    ) -> None:
        """Mark payment as completed."""
        self.status = self.Status.COMPLETED
        self.trx_id = trx_id
        self.completed_time = timezone.now()
        if customer_msisdn:
            self.customer_msisdn = customer_msisdn
        self.save(
            update_fields=[
                "status",
                "trx_id",
                "completed_time",
                "customer_msisdn",
                "updated_at",
            ]
        )

    def mark_as_failed(self, error_message: Optional[str] = None) -> None:
        """Mark payment as failed."""
        self.status = self.Status.FAILED
        if error_message:
            self.error_message = error_message
        self.save(update_fields=["status", "error_message", "updated_at"])


class BkashRefund(models.Model):
    """Track refund transactions."""

    class Status(models.TextChoices):
        INITIATED = "INITIATED", "Initiated"
        COMPLETED = "COMPLETED", "Completed"
        FAILED = "FAILED", "Failed"

    payment = models.ForeignKey(
        BkashPayment,
        on_delete=models.CASCADE,
        related_name="refunds",
    )
    refund_id = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
    )
    trx_id = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    reason = models.TextField()
    sku = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.INITIATED,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_time = models.DateTimeField(null=True, blank=True)

    raw_response = models.JSONField(default=dict)

    class Meta:
        db_table = "bkash_refunds"
        verbose_name = "bKash Refund"
        verbose_name_plural = "bKash Refunds"
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"Refund {self.refund_id} - {self.status}"

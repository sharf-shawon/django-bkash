from typing import cast

from django.contrib import admin
from django.utils.html import format_html

from .models import BkashPayment, BkashRefund


@admin.register(BkashPayment)
class BkashPaymentAdmin(admin.ModelAdmin):
    """Admin interface for bKash payments."""

    list_display = [
        "merchant_invoice_number",
        "payment_id",
        "amount",
        "status_badge",
        "customer_msisdn",
        "created_at",
    ]
    list_filter = [
        "status",
        "currency",
        "created_at",
        "completed_time",
    ]
    search_fields = [
        "payment_id",
        "trx_id",
        "merchant_invoice_number",
        "payer_reference",
        "customer_msisdn",
    ]
    readonly_fields = [
        "payment_id",
        "trx_id",
        "created_at",
        "updated_at",
        "payment_create_time",
        "payment_execute_time",
        "completed_time",
        "raw_request_display",
        "raw_response_display",
    ]
    fieldsets = (
        (
            "Payment Information",
            {
                "fields": (
                    "payment_id",
                    "trx_id",
                    "merchant_invoice_number",
                    "payer_reference",
                ),
            },
        ),
        (
            "Amount & Currency",
            {
                "fields": ("amount", "currency", "intent", "mode"),
            },
        ),
        (
            "Status",
            {
                "fields": ("status", "error_message"),
            },
        ),
        (
            "Customer",
            {
                "fields": ("customer_msisdn", "user"),
            },
        ),
        (
            "URLs",
            {
                "fields": ("bkash_url", "callback_url"),
                "classes": ("collapse",),
            },
        ),
        (
            "Timestamps",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                    "payment_create_time",
                    "payment_execute_time",
                    "completed_time",
                ),
                "classes": ("collapse",),
            },
        ),
        (
            "Raw Data",
            {
                "fields": ("raw_request_display", "raw_response_display"),
                "classes": ("collapse",),
            },
        ),
    )

    def status_badge(self, obj: BkashPayment) -> str:
        """Display status as colored badge."""
        colors = {
            "INITIATED": "gray",
            "PENDING": "orange",
            "COMPLETED": "green",
            "FAILED": "red",
            "CANCELLED": "darkred",
            "REFUNDED": "blue",
        }
        color = colors.get(obj.status, "gray")
        return cast(
            str,
            format_html(
                '<span style="background-color: {}; color: white; padding: 3px 10px; '
                'border-radius: 3px;">{}</span>',
                color,
                obj.get_status_display(),
            ),
        )

    status_badge.short_description = "Status"  # type: ignore[attr-defined]

    def raw_request_display(self, obj: BkashPayment) -> str:
        """Pretty print raw request JSON."""
        import json

        return cast(
            str, format_html("<pre>{}</pre>", json.dumps(obj.raw_request, indent=2))
        )

    raw_request_display.short_description = "Raw Request"  # type: ignore[attr-defined]

    def raw_response_display(self, obj: BkashPayment) -> str:
        """Pretty print raw response JSON."""
        import json

        return cast(
            str, format_html("<pre>{}</pre>", json.dumps(obj.raw_response, indent=2))
        )

    raw_response_display.short_description = "Raw Response"  # type: ignore[attr-defined]  # noqa: E501


@admin.register(BkashRefund)
class BkashRefundAdmin(admin.ModelAdmin):
    """Admin interface for bKash refunds."""

    list_display = [
        "refund_id",
        "payment",
        "amount",
        "status",
        "created_at",
    ]
    list_filter = ["status", "created_at"]
    search_fields = ["refund_id", "trx_id", "payment__payment_id"]
    readonly_fields = [
        "refund_id",
        "created_at",
        "updated_at",
        "completed_time",
    ]

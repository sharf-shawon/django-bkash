from django.dispatch import Signal

# Payment lifecycle signals
payment_initiated = Signal()  # providing_args=["payment", "request_data"]
payment_completed = Signal()  # providing_args=["payment", "webhook_data"]
payment_failed = Signal()  # providing_args=["payment", "webhook_data"]
payment_cancelled = Signal()  # providing_args=["payment"]

# Refund signals
refund_initiated = Signal()  # providing_args=["refund", "payment"]
refund_completed = Signal()  # providing_args=["refund"]
refund_failed = Signal()  # providing_args=["refund", "error"]

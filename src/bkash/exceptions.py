from typing import Any, Dict, Optional


class BkashException(Exception):
    """Base exception for all bKash SDK errors."""

    def __init__(
        self,
        message: str,
        status_code: Optional[str] = None,
        error_code: Optional[str] = None,
        response_data: Optional[Dict[str, Any]] = None,
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code
        self.response_data = response_data or {}
        super().__init__(self.message)


class AuthenticationError(BkashException):
    """Raised when authentication fails."""

    pass


class PaymentError(BkashException):
    """Raised when payment operations fail."""

    pass


class RefundError(BkashException):
    """Raised when refund operations fail."""

    pass


class ValidationError(BkashException):
    """Raised when request validation fails."""

    pass


class NetworkError(BkashException):
    """Raised when network communication fails."""

    pass


class WebhookVerificationError(BkashException):
    """Raised when webhook signature verification fails."""

    pass


class RateLimitError(BkashException):
    """Raised when API rate limits are exceeded."""

    pass

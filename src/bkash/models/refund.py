from typing import Optional

from pydantic import BaseModel, Field


class RefundRequest(BaseModel):
    """Request model for refunding a transaction."""

    paymentID: str = Field(
        description="The payment ID of the transaction to be refunded."
    )
    amount: str = Field(description="The amount to be refunded.")
    reason: str = Field(description="The reason for the refund.")
    sku: Optional[str] = Field(None, description="The SKU of the item to be refunded.")


class RefundResponse(BaseModel):
    """Response model for a refund request."""

    statusCode: str
    statusMessage: str

    @property
    def is_success(self) -> bool:
        """Check if the refund was successful."""
        return self.statusCode == "0000"


class RefundStatusResponse(BaseModel):
    """Response model for a refund status check."""

    statusCode: str
    statusMessage: str
    trxID: Optional[str] = None
    refundTrxID: Optional[str] = None
    transactionStatus: Optional[str] = None
    amount: Optional[str] = None
    currency: Optional[str] = None
    completedTime: Optional[str] = None

from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, Field, field_validator


class CreatePaymentRequest(BaseModel):
    """Request model for creating a payment."""

    mode: Literal["0011", "0001"] = Field(
        description="Payment mode: 0011 (wallet), 0001 (agreement)"
    )
    payerReference: str = Field(min_length=1, max_length=50)
    callbackURL: str = Field(pattern=r"^https?://.*")
    amount: str = Field(pattern=r"^\d+(\.\d{1,2})?$")
    currency: Literal["BDT"] = "BDT"
    intent: Literal["sale", "authorization"] = "sale"
    merchantInvoiceNumber: str = Field(min_length=1, max_length=50)
    merchantAssociationInfo: Optional[str] = Field(None, max_length=255)

    @field_validator("amount")
    @classmethod
    def validate_amount(cls, v: str) -> str:
        """Validate amount is positive."""
        if float(v) <= 0:
            raise ValueError("Amount must be positive")
        return v


class CreatePaymentResponse(BaseModel):
    """Response model for payment creation."""

    statusCode: str
    statusMessage: str
    paymentID: Optional[str] = None
    bkashURL: Optional[str] = None
    callbackURL: Optional[str] = None
    successCallbackURL: Optional[str] = None
    failureCallbackURL: Optional[str] = None
    cancelledCallbackURL: Optional[str] = None
    amount: Optional[str] = None
    intent: Optional[str] = None
    currency: Optional[str] = None
    paymentCreateTime: Optional[datetime] = None
    transactionStatus: Optional[str] = None
    merchantInvoiceNumber: Optional[str] = None

    @property
    def is_success(self) -> bool:
        """Check if payment creation was successful."""
        return self.statusCode == "0000"


class ExecutePaymentRequest(BaseModel):
    """Request model for executing a payment."""

    paymentID: str = Field(min_length=1)


class ExecutePaymentResponse(BaseModel):
    """Response model for payment execution."""

    statusCode: str
    statusMessage: str
    paymentID: Optional[str] = None
    paymentExecuteTime: Optional[datetime] = None
    trxID: Optional[str] = None
    transactionStatus: Optional[str] = None
    amount: Optional[str] = None
    currency: Optional[str] = None
    intent: Optional[str] = None
    merchantInvoiceNumber: Optional[str] = None
    payerReference: Optional[str] = None
    customerMsisdn: Optional[str] = None

    @property
    def is_completed(self) -> bool:
        """Check if payment was completed."""
        return self.transactionStatus == "Completed"


class QueryPaymentResponse(BaseModel):
    """Response model for payment query."""

    statusCode: str
    statusMessage: str
    paymentID: Optional[str] = None
    trxID: Optional[str] = None
    transactionStatus: Optional[str] = None
    amount: Optional[str] = None
    currency: Optional[str] = None
    intent: Optional[str] = None
    merchantInvoiceNumber: Optional[str] = None
    paymentExecuteTime: Optional[datetime] = None
    initiationTime: Optional[datetime] = None
    completedTime: Optional[datetime] = None
    payerType: Optional[str] = None
    payerReference: Optional[str] = None
    customerMsisdn: Optional[str] = None

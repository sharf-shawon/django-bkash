from typing import TYPE_CHECKING, Optional

import httpx

from ..exceptions import NetworkError, RefundError
from ..models.refund import RefundRequest, RefundResponse, RefundStatusResponse

if TYPE_CHECKING:
    from ..client import BkashClient


class RefundAPI:
    """Handles refund operations."""

    def __init__(self, client: "BkashClient") -> None:
        self.client = client

    def refund_transaction(
        self,
        trx_id: str,
        amount: str,
        reason: str,
        sku: Optional[str] = None,
    ) -> RefundResponse:
        """
        Refund a completed transaction.

        Args:
            trx_id: Original transaction ID
            amount: Refund amount
            reason: Refund reason
            sku: Optional SKU for partial refunds

        Returns:
            RefundResponse with refund details
        """
        request_data = RefundRequest(
            paymentID=trx_id,
            amount=amount,
            reason=reason,
            sku=sku,
        )

        url = f"{self.client.base_url}/checkout/payment/refund"
        headers = self.client.auth.get_headers()

        try:
            with httpx.Client(timeout=self.client.timeout) as http_client:
                response = http_client.post(
                    url,
                    headers=headers,
                    json=request_data.model_dump(exclude_none=True),
                )
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        response_data = RefundResponse(**response.json())

        if not response_data.is_success:
            raise RefundError(
                f"Refund failed: {response_data.statusMessage}",
                status_code=response_data.statusCode,
            )

        return response_data

    def get_refund_status(
        self,
        payment_id: str,
        trx_id: str,
    ) -> RefundStatusResponse:
        """Check refund status."""
        url = f"{self.client.base_url}/checkout/payment/refund"
        headers = self.client.auth.get_headers()
        payload = {"paymentID": payment_id, "trxID": trx_id}

        try:
            with httpx.Client(timeout=self.client.timeout) as http_client:
                response = http_client.post(url, headers=headers, json=payload)
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        return RefundStatusResponse(**response.json())

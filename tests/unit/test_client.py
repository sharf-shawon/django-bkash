import pytest
from pytest_httpx import HTTPXMock

from bkash.client import BkashClient
from bkash.exceptions import PaymentError, ValidationError


@pytest.fixture
def client() -> BkashClient:
    return BkashClient(
        app_key="test_key",
        app_secret="test_secret",
        username="test_user",
        password="test_password",
        sandbox=True,
    )


def test_create_payment_success(httpx_mock: HTTPXMock, client: BkashClient) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/token/grant",
        json={
            "id_token": "test_id_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/create",
        json={
            "statusCode": "0000",
            "statusMessage": "Successful",
            "paymentID": "test_payment_id",
            "bkashURL": "https://sandbox.bkash.com/payment/test_payment_id",
        },
        status_code=200,
    )

    response = client.create_payment(
        amount=100,
        invoice_number="inv-123",
        payer_reference="payer-123",
        callback_url="https://example.com/callback",
    )

    assert response.is_success
    assert response.paymentID == "test_payment_id"


def test_create_payment_failure(httpx_mock: HTTPXMock, client: BkashClient) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/token/grant",
        json={
            "id_token": "test_id_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/create",
        json={
            "statusCode": "2004",
            "statusMessage": "Invalid amount",
        },
        status_code=200,
    )

    with pytest.raises(PaymentError):
        client.create_payment(
            amount=100,
            invoice_number="inv-123",
            payer_reference="payer-123",
            callback_url="https://example.com/callback",
        )


def test_create_payment_validation_error(client: BkashClient) -> None:
    with pytest.raises(ValidationError):
        client.create_payment(
            amount=0,  # Invalid amount
            invoice_number="inv-123",
            payer_reference="payer-123",
            callback_url="https://example.com/callback",
        )


def test_execute_payment_success(httpx_mock: HTTPXMock, client: BkashClient) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/token/grant",
        json={
            "id_token": "test_id_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/execute",
        json={
            "statusCode": "0000",
            "statusMessage": "Successful",
            "trxID": "test_trx_id",
            "transactionStatus": "Completed",
        },
        status_code=200,
    )

    response = client.execute_payment(payment_id="test_payment_id")

    assert response.is_completed
    assert response.trxID == "test_trx_id"


def test_execute_payment_failure(httpx_mock: HTTPXMock, client: BkashClient) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/token/grant",
        json={
            "id_token": "test_id_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/execute",
        json={
            "statusCode": "2023",
            "statusMessage": "Payment has been executed previously",
        },
        status_code=200,
    )

    with pytest.raises(PaymentError):
        client.execute_payment(payment_id="test_payment_id")


def test_query_payment_success(httpx_mock: HTTPXMock, client: BkashClient) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/token/grant",
        json={
            "id_token": "test_id_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )
    httpx_mock.add_response(
        method="POST",
        url=f"{client.base_url}/checkout/payment/status",
        json={
            "statusCode": "0000",
            "statusMessage": "Successful",
            "trxID": "test_trx_id",
            "transactionStatus": "Completed",
        },
        status_code=200,
    )

    response = client.query_payment(payment_id="test_payment_id")

    assert response.trxID == "test_trx_id"

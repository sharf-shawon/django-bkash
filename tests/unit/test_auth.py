import time

import pytest
from pytest_httpx import HTTPXMock

from bkash.auth import AuthenticationManager
from bkash.exceptions import NetworkError

BASE_URL = "https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized"


@pytest.fixture
def auth_manager() -> AuthenticationManager:
    return AuthenticationManager(
        app_key="test_key",
        app_secret="test_secret",
        username="test_user",
        password="test_password",
        base_url=BASE_URL,
    )


def test_grant_token_success(
    httpx_mock: HTTPXMock, auth_manager: AuthenticationManager
) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{BASE_URL}/checkout/token/grant",
        json={
            "id_token": "test_id_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )

    headers = auth_manager.get_headers()

    assert headers["Authorization"] == "test_id_token"
    assert auth_manager._id_token == "test_id_token"
    assert auth_manager._refresh_token == "test_refresh_token"
    assert auth_manager._is_token_valid()


def test_grant_token_failure(
    httpx_mock: HTTPXMock, auth_manager: AuthenticationManager
) -> None:
    httpx_mock.add_response(
        method="POST",
        url=f"{BASE_URL}/checkout/token/grant",
        json={"error": "invalid_credentials"},
        status_code=401,
    )

    with pytest.raises(NetworkError):
        auth_manager.get_headers()


def test_refresh_token_success(
    httpx_mock: HTTPXMock, auth_manager: AuthenticationManager
) -> None:
    # First, grant a token
    httpx_mock.add_response(
        method="POST",
        url=f"{BASE_URL}/checkout/token/grant",
        json={
            "id_token": "old_id_token",
            "token_type": "Bearer",
            "expires_in": 1,  # Expires almost immediately
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )
    auth_manager.get_headers()
    time.sleep(2)  # Wait for token to expire

    # Now, the refresh should be triggered
    httpx_mock.add_response(
        method="POST",
        url=f"{BASE_URL}/checkout/token/refresh",
        json={
            "id_token": "new_id_token",
            "token_type": "Bearer",
            "expires_in": 3600,
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )

    headers = auth_manager.get_headers()
    assert headers["Authorization"] == "new_id_token"
    assert auth_manager._id_token == "new_id_token"


def test_refresh_token_failure(
    httpx_mock: HTTPXMock, auth_manager: AuthenticationManager
) -> None:
    # First, grant a token
    httpx_mock.add_response(
        method="POST",
        url=f"{BASE_URL}/checkout/token/grant",
        json={
            "id_token": "old_id_token",
            "token_type": "Bearer",
            "expires_in": 1,  # Expires almost immediately
            "refresh_token": "test_refresh_token",
        },
        status_code=200,
    )
    auth_manager.get_headers()
    time.sleep(2)  # Wait for token to expire

    # Now, the refresh should be triggered and fail
    httpx_mock.add_response(
        method="POST",
        url=f"{BASE_URL}/checkout/token/refresh",
        json={"error": "invalid_refresh_token"},
        status_code=401,
    )

    with pytest.raises(NetworkError):
        auth_manager.get_headers()

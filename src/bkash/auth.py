from datetime import UTC, datetime, timedelta
from typing import Dict, Optional

import httpx
from pydantic import BaseModel

from .exceptions import NetworkError


class TokenResponse(BaseModel):
    """Token response model."""

    id_token: str
    token_type: str
    expires_in: int
    refresh_token: str


class AuthenticationManager:
    """
    Manages bKash API authentication with automatic token refresh.

    Handles token grant, refresh, and expiration tracking.
    Token lifecycle: id_token (1 hour), refresh_token (28 days).
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        username: str,
        password: str,
        base_url: str,
        timeout: int = 30,
    ):
        self.app_key = app_key
        self.app_secret = app_secret
        self.username = username
        self.password = password
        self.base_url = base_url
        self.timeout = timeout

        self._id_token: Optional[str] = None
        self._refresh_token: Optional[str] = None
        self._token_expiry: Optional[datetime] = None
        self._refresh_token_expiry: Optional[datetime] = None

    def get_headers(self) -> Dict[str, str]:
        """Get authentication headers for API requests."""
        if not self._is_token_valid():
            if self._is_refresh_token_valid():
                self._refresh_access_token()
            else:
                self._grant_token()

        return {
            "Authorization": f"{self._id_token}",
            "X-App-Key": self.app_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def _is_token_valid(self) -> bool:
        """Check if current id_token is valid."""
        if not self._id_token or not self._token_expiry:
            return False
        # Add 60-second buffer before expiration
        return datetime.now(UTC) < (self._token_expiry - timedelta(seconds=60))

    def _is_refresh_token_valid(self) -> bool:
        """Check if refresh_token is valid."""
        if not self._refresh_token or not self._refresh_token_expiry:
            return False
        return datetime.now(UTC) < self._refresh_token_expiry

    def _grant_token(self) -> None:
        """Request new tokens from bKash."""
        url = f"{self.base_url}/checkout/token/grant"
        headers = {
            "username": self.username,
            "password": self.password,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(url, headers=headers)
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(
                f"HTTP error occurred during token grant: {str(e)}"
            ) from e

        token_data = TokenResponse(**response.json())
        self._store_tokens(token_data)

    def _refresh_access_token(self) -> None:
        """Refresh id_token using refresh_token."""
        url = f"{self.base_url}/checkout/token/refresh"
        headers = {
            "username": self.username,
            "password": self.password,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        payload = {"refresh_token": self._refresh_token}

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(url, headers=headers, json=payload)
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(
                f"HTTP error occurred during token refresh: {str(e)}"
            ) from e

        token_data = TokenResponse(**response.json())
        # refresh_token stays the same, only update id_token
        self._id_token = token_data.id_token
        self._token_expiry = datetime.now(UTC) + timedelta(
            seconds=token_data.expires_in
        )

    def _store_tokens(self, token_data: TokenResponse) -> None:
        """Store tokens with expiration tracking."""
        self._id_token = token_data.id_token
        self._refresh_token = token_data.refresh_token
        self._token_expiry = datetime.now(UTC) + timedelta(
            seconds=token_data.expires_in
        )
        # refresh_token valid for 28 days
        self._refresh_token_expiry = datetime.now(UTC) + timedelta(days=28)

    async def get_headers_async(self) -> Dict[str, str]:
        """Async version of get_headers."""
        if not self._is_token_valid():
            if self._is_refresh_token_valid():
                await self._refresh_access_token_async()
            else:
                await self._grant_token_async()

        return {
            "Authorization": f"{self._id_token}",
            "X-App-Key": self.app_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    async def _grant_token_async(self) -> None:
        """Async version of token grant."""
        url = f"{self.base_url}/checkout/token/grant"
        headers = {
            "username": self.username,
            "password": self.password,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(url, headers=headers)
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(
                f"HTTP error occurred during async token grant: {str(e)}"
            ) from e

        token_data = TokenResponse(**response.json())
        self._store_tokens(token_data)

    async def _refresh_access_token_async(self) -> None:
        """Async version of token refresh."""
        url = f"{self.base_url}/checkout/token/refresh"
        headers = {
            "username": self.username,
            "password": self.password,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        payload = {"refresh_token": self._refresh_token}

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(url, headers=headers, json=payload)
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(
                f"HTTP error occurred during async token refresh: {str(e)}"
            ) from e

        token_data = TokenResponse(**response.json())
        self._id_token = token_data.id_token
        self._token_expiry = datetime.now(UTC) + timedelta(
            seconds=token_data.expires_in
        )

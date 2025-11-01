from typing import Any

from django.conf import settings
from django.core.management.base import BaseCommand, CommandParser

from bkash.client import BkashClient
from bkash.exceptions import BkashException


class Command(BaseCommand):
    """Test bKash API connection and authentication."""

    help = "Test bKash API connection"

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument(
            "--sandbox",
            action="store_true",
            help="Use sandbox environment",
        )

    def handle(self, *args: Any, **options: Any) -> None:
        use_sandbox = options.get("sandbox", settings.BKASH.get("SANDBOX", True))

        self.stdout.write(
            "Testing bKash API connection "
            f"({'Sandbox' if use_sandbox else 'Production'})..."
        )

        try:
            client = BkashClient(
                app_key=settings.BKASH["APP_KEY"],
                app_secret=settings.BKASH["APP_SECRET"],
                username=settings.BKASH["USERNAME"],
                password=settings.BKASH["PASSWORD"],
                sandbox=use_sandbox,
            )

            # Test authentication by getting headers
            headers = client.auth.get_headers()

            if headers.get("Authorization"):
                self.stdout.write(self.style.SUCCESS("✓ Authentication successful!"))
                self.stdout.write(
                    f"  Token obtained: {headers['Authorization'][:20]}..."
                )
            else:
                self.stdout.write(
                    self.style.ERROR("✗ Authentication failed - No token received")
                )

        except BkashException as e:
            self.stdout.write(self.style.ERROR(f"✗ bKash error: {str(e)}"))

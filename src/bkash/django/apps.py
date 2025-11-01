from django.apps import AppConfig


class BkashConfig(AppConfig):
    """Django app configuration for bKash integration."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "bkash.django"
    verbose_name = "bKash Payment Gateway"

    def ready(self) -> None:
        """Import signals when app is ready."""
        import bkash.django.signals  # noqa

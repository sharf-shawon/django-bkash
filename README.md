# bKash Python SDK

[![PyPI version](https://badge.fury.io/py/bkash-python.svg)](https://badge.fury.io/py/bkash-python)
[![Build Status](https://github.com/yourusername/bkash-python/actions/workflows/ci.yml/badge.svg)](https://github.com/yourusername/bkash-python/actions/workflows/ci.yml)
[![Coverage Status](https://coveralls.io/repos/github/yourusername/bkash-python/badge.svg?branch=main)](https://coveralls.io/github/yourusername/bkash-python?branch=main)

Production-ready Python SDK for bKash Payment Gateway with Django integration.

## Installation

```bash
pip install bkash-python
```

## Quickstart

Here is a quick example of how to use the client to create a payment.

```python
from bkash import BkashClient

client = BkashClient(
    app_key="YOUR_APP_KEY",
    app_secret="YOUR_APP_SECRET",
    username="YOUR_USERNAME",
    password="YOUR_PASSWORD",
    sandbox=True,
)

try:
    payment = client.create_payment(
        amount=100.00,
        invoice_number="INV-12345",
        payer_reference="user@example.com",
        callback_url="https://example.com/bkash/callback",
    )
    print(f"Payment URL: {payment.bkashURL}")
except Exception as e:
    print(e)
```

## Django Integration

This package provides seamless integration with Django. Please refer to the full documentation for more details.

## Contributing

Contributions are welcome! Please read our [contributing guidelines](CONTRIBUTING.md) to get started.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

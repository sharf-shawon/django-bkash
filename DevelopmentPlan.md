<img src="https://r2cdn.perplexity.ai/pplx-full-logo-primary-dark%402x.png" style="height:64px;margin-right:32px"/>

# Objective:

Research the official bKash API documentation at [https://developer.bka.sh/docs/product-overview](https://developer.bka.sh/docs/product-overview).
Using that knowledge, produce a comprehensive, phased development plan for creating a secure, well-documented, and production-ready Python package that fully implements the bKash API and integrates seamlessly with Django.

🧱 Core Requirements

1. Scope \& Functionality
Cover all key bKash API endpoints:
Authentication and token management
Payment creation and execution
Refunds and transaction queries
Webhook registration, reception, and verification
Target the latest stable API version, with a plan for version updates.
Provide both synchronous and asynchronous client interfaces.
Implement structured error handling (custom exceptions for API errors).
Deliver clean, Pythonic abstractions with full type hints and validation (Pydantic or attrs).
2. Django Integration
Package must function as a reusable Django app.
Include:
Django settings integration for credentials and environment switching (sandbox/production).
Views, signals, and webhook utilities.
Optional models for payment and transaction tracking.
Django admin and logging support.
Provide a demo Django project demonstrating integration.

⚙️ Architecture \& Design
Adopt a modular, layered architecture separating:
Core API client
Django integration layer
Optional CLI or management commands
Follow PEP 8, PEP 517/518, and semantic versioning.
Enforce consistent logging and observability (with optional OpenTelemetry support).
Maintain full async/sync parity for core API methods.

🔐 Security \& Compliance
Manage secrets via environment variables or Django settings (never hardcode).
Cache and refresh tokens securely.
Verify webhook signatures using HMAC or equivalent method.
Enforce TLS and sanitize logs to exclude sensitive data.
Provide optional audit logging for transactions and sensitive actions.

🧪 Testing \& QA
Implement:
Unit tests (mocking API calls using responses or httpretty).
Integration tests against sandbox endpoints.
Contract tests using schemathesis or OpenAPI validation.
Maintain ≥ 90 % code coverage.
Test matrix: Python 3.9–3.13, Django 3.2–5.x.
Automate CI/CD using GitHub Actions for:
Linting (Black, Flake8, isort)
Type checking (mypy)
Testing \& coverage reports
Documentation build \& deployment
PyPI publishing on tagged releases

📘 Documentation \& Developer Experience
Auto-generate documentation via Sphinx or MkDocs.
Include:
Installation and setup guides
API reference (autodoc)
Quickstart examples (standalone + Django)
Troubleshooting and FAQs
Jupyter notebook demos
Host documentation on ReadTheDocs or GitHub Pages.
Provide README, CHANGELOG, LICENSE, and CONTRIBUTING.md.

🔄 Automation \& Maintenance
Use pre-commit hooks for linting, formatting, and testing.
Automate versioning and changelog generation (e.g., semantic-release).
Detect and track API schema changes automatically.
Establish a deprecation and update policy for future API versions.
Define clear contribution and support guidelines.

🧭 Deliverable Format
Produce a step-by-step, phased development plan, organized as follows:
Research \& Planning – Study API, define architecture, select dependencies.
Environment \& Project Setup – Configure tooling, packaging, CI/CD, and pre-commit.
Core Client Development – Build core modules, authentication, payment flows.
Django Integration Layer – Implement webhooks, models, and utilities.
Testing \& Automation – Add tests, pipelines, and coverage metrics.
Documentation \& Examples – Write guides, examples, and publish documentation.
Release \& Maintenance – Prepare PyPI release, manage updates, and long-term support.
Each phase should list goals, deliverables, tasks, time estimates, and risk mitigations.

🎯 End Goal
Deliver a production-quality Python + Django SDK for bKash that is:
Secure, performant, and reliable
Easy to install, configure, and use
Fully documented and well-tested
Ready for open-source publication on PyPI and integration into real Django projects

Now I have comprehensive information. Let me create a detailed, phased development plan for this bKash Python/Django SDK.

# Production-Ready Python Package for bKash API Integration with Django

Based on extensive research into the bKash API documentation, best practices for Python SDK development, Django integration patterns, and production deployment strategies, this comprehensive development plan outlines a phased approach to creating a secure, well-documented, and production-ready Python package that fully implements the bKash payment gateway API with seamless Django integration.[^1_1][^1_2][^1_3][^1_4]

## Overview of bKash API

bKash is Bangladesh's leading mobile financial services provider, offering a tokenized payment gateway API that enables merchants to accept payments through their platforms. The API provides multiple products including Checkout (URL-based), Tokenized Checkout, and Payment Gateway services with comprehensive endpoints for payment creation, execution, refunds, transaction queries, and webhook notifications.[^1_2][^1_5][^1_3][^1_4][^1_1]

**Key API Characteristics:**

- **Base URLs**: Sandbox (`https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized`) and Production (`https://tokenized.pay.bka.sh/v1.2.0-beta/tokenized`)[^1_3]
- **Authentication**: OAuth2-based token grant with id_token (1-hour validity) and refresh_token (28-day validity)[^1_1]
- **Core Operations**: Grant/Refresh Token, Create/Execute Payment, Query Payment, Search Transaction, Refund Transaction, Agreement Management[^1_4][^1_2][^1_3][^1_1]
- **Security**: HMAC signature verification for webhooks, TLS encryption, 30-second API timeout requirements[^1_6][^1_7][^1_1]

***

## Phase 1: Research \& Planning (Week 1-2)

### Goals

- Thoroughly understand bKash API specifications, endpoints, and data models
- Define comprehensive SDK architecture and module structure
- Select optimal dependencies and establish technical stack
- Create detailed technical specification document


### Deliverables

**1.1 API Research Document**

- Complete endpoint mapping with request/response schemas for all bKash API products[^1_2][^1_3][^1_4][^1_1]
- Authentication flow diagrams (token grant, refresh, expiration handling)[^1_1]
- Webhook signature verification mechanisms (HMAC SHA256)[^1_7][^1_6]
- Error code catalog and exception handling strategies[^1_2][^1_1]
- Rate limiting and timeout specifications (30-second timeout requirement)[^1_1]
- Sandbox vs. Production environment differences[^1_3]

**1.2 Architecture Design Document**

- **Core Layer**: HTTP client, authentication manager, base response/request models
- **API Layer**: Payment, refund, transaction, agreement, webhook modules
- **Django Integration Layer**: Settings integration, middleware, signals, admin, management commands
- **Testing Layer**: Unit, integration, contract test strategies
- Async/Sync dual-interface patterns[^1_8][^1_9]
- Dependency injection and configuration management[^1_10][^1_11]

**1.3 Technology Stack Selection**

- **HTTP Client**: `httpx` (async/sync support) or `requests` (sync) + `aiohttp` (async)[^1_9][^1_12]
- **Validation**: Pydantic v2 for schemas, request/response validation[^1_13][^1_14][^1_15]
- **Django Integration**: Django 3.2-5.x compatibility matrix[^1_11][^1_10]
- **Testing**: `pytest`, `pytest-asyncio`, `pytest-django`, `responses`/`httpretty`, `schemathesis`[^1_16][^1_17][^1_18]
- **Linting/Formatting**: Black, isort, Flake8, mypy[^1_19][^1_20][^1_16]
- **Documentation**: Sphinx with autodoc OR MkDocs with mkdocstrings[^1_21][^1_22][^1_23]
- **CI/CD**: GitHub Actions[^1_24][^1_25][^1_16]
- **Packaging**: PEP 517/518 with `pyproject.toml`[^1_26][^1_27]

**1.4 Dependency Analysis**

```python
# Core dependencies
httpx>=0.27.0  # Async/sync HTTP client
pydantic>=2.0.0  # Data validation
cryptography>=42.0.0  # Webhook signature verification
python-dateutil>=2.8.0  # Date parsing

# Django integration
Django>=3.2  # Framework support

# Testing
pytest>=8.0.0
pytest-asyncio>=0.23.0
pytest-django>=4.8.0
pytest-cov>=4.1.0
responses>=0.25.0  # HTTP mocking
schemathesis>=3.27.0  # Contract testing

# Development
black>=24.0.0
isort>=5.13.0
flake8>=7.0.0
mypy>=1.8.0
pre-commit>=3.6.0

# Documentation
mkdocs>=1.5.0
mkdocstrings[python]>=0.24.0
mkdocs-material>=9.5.0
```

**1.5 Risk Assessment \& Mitigation**

- **Risk**: bKash API version changes → **Mitigation**: Version abstraction layer, automated schema validation
- **Risk**: Token expiration during long operations → **Mitigation**: Automatic token refresh middleware, retry logic[^1_1]
- **Risk**: Webhook replay attacks → **Mitigation**: Timestamp validation, signature verification[^1_6][^1_7]
- **Risk**: Django version compatibility → **Mitigation**: Matrix testing across Django 3.2-5.x[^1_17][^1_16]


### Time Estimate: 10-14 days


***

## Phase 2: Environment \& Project Setup (Week 2-3)

### Goals

- Establish repository structure following Python packaging best practices
- Configure development tooling (linting, formatting, type checking)
- Set up CI/CD pipelines for automated testing and deployment
- Implement pre-commit hooks for code quality enforcement


### Deliverables

**2.1 Repository Structure**

```
bkash-python/
├── .github/
│   ├── workflows/
│   │   ├── ci.yml               # Continuous Integration
│   │   ├── publish-pypi.yml     # PyPI publishing
│   │   └── docs.yml             # Documentation deployment
│   └── ISSUE_TEMPLATE/
├── src/
│   └── bkash/
│       ├── __init__.py
│       ├── client.py            # Main client classes
│       ├── auth.py              # Authentication manager
│       ├── models/              # Pydantic models
│       │   ├── __init__.py
│       │   ├── payment.py
│       │   ├── refund.py
│       │   ├── agreement.py
│       │   └── webhook.py
│       ├── api/                 # API endpoint modules
│       │   ├── __init__.py
│       │   ├── payment.py
│       │   ├── refund.py
│       │   ├── transaction.py
│       │   └── agreement.py
│       ├── exceptions.py        # Custom exceptions
│       ├── utils.py            # Utility functions
│       ├── django/             # Django integration
│       │   ├── __init__.py
│       │   ├── apps.py
│       │   ├── models.py       # Payment tracking models
│       │   ├── views.py        # Webhook views
│       │   ├── signals.py
│       │   ├── admin.py
│       │   ├── middleware.py
│       │   └── management/
│       │       └── commands/
│       └── py.typed             # PEP 561 marker
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── contract/
│   └── conftest.py
├── docs/
│   ├── index.md
│   ├── installation.md
│   ├── quickstart.md
│   ├── django-integration.md
│   ├── api-reference/
│   └── examples/
├── examples/
│   ├── standalone/
│   │   └── simple_payment.py
│   └── django_project/
├── .pre-commit-config.yaml
├── pyproject.toml
├── README.md
├── CHANGELOG.md
├── LICENSE
├── CONTRIBUTING.md
└── .gitignore
```

**2.2 pyproject.toml Configuration**

```toml
[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "bkash-python"
version = "0.1.0"
description = "Production-ready Python SDK for bKash Payment Gateway with Django integration"
readme = "README.md"
requires-python = ">=3.9"
license = {text = "MIT"}
authors = [
    {name = "Your Name", email = "your.email@example.com"}
]
keywords = ["bkash", "payment", "gateway", "django", "bangladesh", "mobile-payment"]
classifiers = [
    "Development Status :: 4 - Beta",
    "Intended Audience :: Developers",
    "License :: OSI Approved :: MIT License",
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
    "Programming Language :: Python :: 3.13",
    "Framework :: Django",
    "Framework :: Django :: 3.2",
    "Framework :: Django :: 4.0",
    "Framework :: Django :: 4.1",
    "Framework :: Django :: 4.2",
    "Framework :: Django :: 5.0",
]
dependencies = [
    "httpx>=0.27.0",
    "pydantic>=2.0.0",
    "cryptography>=42.0.0",
    "python-dateutil>=2.8.0",
]

[project.optional-dependencies]
django = ["Django>=3.2"]
async = ["aiofiles>=23.0.0"]
dev = [
    "pytest>=8.0.0",
    "pytest-asyncio>=0.23.0",
    "pytest-cov>=4.1.0",
    "pytest-django>=4.8.0",
    "responses>=0.25.0",
    "black>=24.0.0",
    "isort>=5.13.0",
    "flake8>=7.0.0",
    "mypy>=1.8.0",
    "pre-commit>=3.6.0",
]
docs = [
    "mkdocs>=1.5.0",
    "mkdocstrings[python]>=0.24.0",
    "mkdocs-material>=9.5.0",
]

[project.urls]
Homepage = "https://github.com/yourusername/bkash-python"
Documentation = "https://bkash-python.readthedocs.io"
Repository = "https://github.com/yourusername/bkash-python"
Changelog = "https://github.com/yourusername/bkash-python/blob/main/CHANGELOG.md"

[tool.setuptools.packages.find]
where = ["src"]

[tool.black]
line-length = 88
target-version = ['py39', 'py310', 'py311', 'py312']
include = '\.pyi?$'

[tool.isort]
profile = "black"
line_length = 88
multi_line_output = 3

[tool.mypy]
python_version = "3.9"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true
plugins = ["pydantic.mypy"]

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "--cov=bkash --cov-report=html --cov-report=term-missing"
asyncio_mode = "auto"
DJANGO_SETTINGS_MODULE = "tests.django_settings"

[tool.coverage.run]
source = ["src"]
omit = ["tests/*", "*/migrations/*"]

[tool.coverage.report]
exclude_lines = [
    "pragma: no cover",
    "def __repr__",
    "raise AssertionError",
    "raise NotImplementedError",
    "if TYPE_CHECKING:",
]
```

**2.3 Pre-commit Configuration (.pre-commit-config.yaml)**

```yaml
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.5.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-json
      - id: check-toml
      - id: check-merge-conflict
      - id: detect-private-key

  - repo: https://github.com/psf/black
    rev: 24.1.0
    hooks:
      - id: black
        language_version: python3.9

  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
        args: ["--profile", "black"]

  - repo: https://github.com/pycqa/flake8
    rev: 7.0.0
    hooks:
      - id: flake8
        args: ["--max-line-length=88", "--extend-ignore=E203"]

  - repo: https://github.com/pre-commit/mirrors-mypy
    rev: v1.8.0
    hooks:
      - id: mypy
        additional_dependencies: [pydantic>=2.0.0, types-requests]
        args: ["--ignore-missing-imports"]
```

**2.4 GitHub Actions CI/CD Workflows**

**CI Workflow (.github/workflows/ci.yml)**

```yaml
name: CI

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  lint:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.9"
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install black isort flake8 mypy
      - name: Run Black
        run: black --check src tests
      - name: Run isort
        run: isort --check-only src tests
      - name: Run Flake8
        run: flake8 src tests
      - name: Run mypy
        run: mypy src

  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]
        python-version: ["3.9", "3.10", "3.11", "3.12", "3.13"]
        django-version: ["3.2", "4.0", "4.1", "4.2", "5.0"]
        exclude:
          - python-version: "3.9"
            django-version: "5.0"
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python ${{ matrix.python-version }}
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -e .[dev,django]
          pip install Django==${{ matrix.django-version }}
      - name: Run tests
        run: pytest tests/ --cov=bkash --cov-report=xml
      - name: Upload coverage
        uses: codecov/codecov-action@v4
        with:
          file: ./coverage.xml
          flags: unittests

  contract-tests:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.9"
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -e .[dev]
          pip install schemathesis
      - name: Run contract tests
        run: pytest tests/contract/
```

**PyPI Publishing Workflow (.github/workflows/publish-pypi.yml)**

```yaml
name: Publish to PyPI

on:
  release:
    types: [created]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.9"
      - name: Install build dependencies
        run: |
          python -m pip install --upgrade pip
          pip install build
      - name: Build package
        run: python -m build
      - name: Store distribution packages
        uses: actions/upload-artifact@v4
        with:
          name: python-package-distributions
          path: dist/

  publish-to-pypi:
    needs: [build]
    runs-on: ubuntu-latest
    environment:
      name: pypi
      url: https://pypi.org/p/bkash-python
    permissions:
      id-token: write
    steps:
      - name: Download distributions
        uses: actions/download-artifact@v4
        with:
          name: python-package-distributions
          path: dist/
      - name: Publish to PyPI
        uses: pypa/gh-action-pypi-publish@release/v1
```

**2.5 Development Environment Setup Script**

```bash
#!/bin/bash
# setup_dev.sh

set -e

echo "Setting up bkash-python development environment..."

# Create virtual environment
python3.9 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install package in editable mode with dev dependencies
pip install -e ".[dev,django,docs]"

# Install pre-commit hooks
pre-commit install

# Run initial formatting
black src tests
isort src tests

echo "Development environment setup complete!"
echo "Activate with: source venv/bin/activate"
```


### Time Estimate: 7-10 days


***

## Phase 3: Core Client Development (Week 3-5)

### Goals

- Implement authentication manager with token caching and automatic refresh
- Build HTTP client with async/sync support
- Create Pydantic models for all API requests and responses
- Develop core API modules for payments, refunds, transactions, agreements
- Implement comprehensive error handling and custom exceptions


### Deliverables

**3.1 Authentication Manager (src/bkash/auth.py)**

```python
import time
from typing import Optional, Dict, Any
from datetime import datetime, timedelta
import httpx
from pydantic import BaseModel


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
        return datetime.utcnow() < (self._token_expiry - timedelta(seconds=60))

    def _is_refresh_token_valid(self) -> bool:
        """Check if refresh_token is valid."""
        if not self._refresh_token or not self._refresh_token_expiry:
            return False
        return datetime.utcnow() < self._refresh_token_expiry

    def _grant_token(self) -> None:
        """Request new tokens from bKash."""
        url = f"{self.base_url}/checkout/token/grant"
        headers = {
            "username": self.username,
            "password": self.password,
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

        with httpx.Client(timeout=self.timeout) as client:
            response = client.post(url, headers=headers)
            response.raise_for_status()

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

        with httpx.Client(timeout=self.timeout) as client:
            response = client.post(url, headers=headers, json=payload)
            response.raise_for_status()

        token_data = TokenResponse(**response.json())
        # refresh_token stays the same, only update id_token
        self._id_token = token_data.id_token
        self._token_expiry = datetime.utcnow() + timedelta(seconds=token_data.expires_in)

    def _store_tokens(self, token_data: TokenResponse) -> None:
        """Store tokens with expiration tracking."""
        self._id_token = token_data.id_token
        self._refresh_token = token_data.refresh_token
        self._token_expiry = datetime.utcnow() + timedelta(seconds=token_data.expires_in)
        # refresh_token valid for 28 days
        self._refresh_token_expiry = datetime.utcnow() + timedelta(days=28)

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

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(url, headers=headers)
            response.raise_for_status()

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

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(url, headers=headers, json=payload)
            response.raise_for_status()

        token_data = TokenResponse(**response.json())
        self._id_token = token_data.id_token
        self._token_expiry = datetime.utcnow() + timedelta(seconds=token_data.expires_in)
```

**3.2 Pydantic Models (src/bkash/models/payment.py)**

```python
from typing import Optional, Literal
from datetime import datetime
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
```

**3.3 Custom Exceptions (src/bkash/exceptions.py)**

```python
from typing import Optional, Dict, Any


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
```

**3.4 Main Client (src/bkash/client.py)**

```python
from typing import Optional, Union
import httpx
from .auth import AuthenticationManager
from .models.payment import (
    CreatePaymentRequest,
    CreatePaymentResponse,
    ExecutePaymentRequest,
    ExecutePaymentResponse,
    QueryPaymentResponse,
)
from .exceptions import (
    BkashException,
    PaymentError,
    NetworkError,
    ValidationError,
)


class BkashClient:
    """
    Synchronous bKash API client.

    Provides methods for payment operations, refunds, and transaction queries.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        username: str,
        password: str,
        sandbox: bool = True,
        timeout: int = 30,
    ):
        """
        Initialize bKash client.

        Args:
            app_key: bKash application key
            app_secret: bKash application secret
            username: bKash merchant username
            password: bKash merchant password
            sandbox: Use sandbox environment (default: True)
            timeout: Request timeout in seconds (default: 30)
        """
        self.sandbox = sandbox
        self.timeout = timeout

        base_url = (
            "https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized"
            if sandbox
            else "https://tokenized.pay.bka.sh/v1.2.0-beta/tokenized"
        )

        self.auth = AuthenticationManager(
            app_key=app_key,
            app_secret=app_secret,
            username=username,
            password=password,
            base_url=base_url,
            timeout=timeout,
        )
        self.base_url = base_url

    def create_payment(
        self,
        amount: Union[str, float],
        invoice_number: str,
        payer_reference: str,
        callback_url: str,
        mode: str = "0011",
        intent: str = "sale",
        **kwargs,
    ) -> CreatePaymentResponse:
        """
        Create a payment request.

        Args:
            amount: Payment amount
            invoice_number: Merchant invoice number
            payer_reference: Payer reference ID
            callback_url: Callback URL for payment status
            mode: Payment mode (0011: wallet, 0001: agreement)
            intent: Payment intent (sale or authorization)
            **kwargs: Additional payment parameters

        Returns:
            CreatePaymentResponse with payment details

        Raises:
            PaymentError: If payment creation fails
            ValidationError: If request validation fails
        """
        try:
            request_data = CreatePaymentRequest(
                mode=mode,
                payerReference=payer_reference,
                callbackURL=callback_url,
                amount=str(amount),
                intent=intent,
                merchantInvoiceNumber=invoice_number,
                **kwargs,
            )
        except Exception as e:
            raise ValidationError(f"Invalid payment request: {str(e)}")

        url = f"{self.base_url}/checkout/create"
        headers = self.auth.get_headers()

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(
                    url,
                    headers=headers,
                    json=request_data.model_dump(exclude_none=True),
                )
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        response_data = CreatePaymentResponse(**response.json())

        if not response_data.is_success:
            raise PaymentError(
                f"Payment creation failed: {response_data.statusMessage}",
                status_code=response_data.statusCode,
                response_data=response.json(),
            )

        return response_data

    def execute_payment(self, payment_id: str) -> ExecutePaymentResponse:
        """
        Execute a payment after user authorization.

        Args:
            payment_id: Payment ID from create_payment

        Returns:
            ExecutePaymentResponse with transaction details

        Raises:
            PaymentError: If payment execution fails
        """
        request_data = ExecutePaymentRequest(paymentID=payment_id)
        url = f"{self.base_url}/checkout/execute"
        headers = self.auth.get_headers()

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(
                    url,
                    headers=headers,
                    json=request_data.model_dump(),
                )
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        response_data = ExecutePaymentResponse(**response.json())

        if not response_data.is_completed:
            raise PaymentError(
                f"Payment execution failed: {response_data.statusMessage}",
                status_code=response_data.statusCode,
                response_data=response.json(),
            )

        return response_data

    def query_payment(self, payment_id: str) -> QueryPaymentResponse:
        """
        Query payment status.

        Args:
            payment_id: Payment ID to query

        Returns:
            QueryPaymentResponse with current payment status
        """
        url = f"{self.base_url}/checkout/payment/status"
        headers = self.auth.get_headers()
        payload = {"paymentID": payment_id}

        try:
            with httpx.Client(timeout=self.timeout) as client:
                response = client.post(url, headers=headers, json=payload)
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        return QueryPaymentResponse(**response.json())


class AsyncBkashClient:
    """
    Asynchronous bKash API client.

    Async version of BkashClient for concurrent operations.
    """

    def __init__(
        self,
        app_key: str,
        app_secret: str,
        username: str,
        password: str,
        sandbox: bool = True,
        timeout: int = 30,
    ):
        self.sandbox = sandbox
        self.timeout = timeout

        base_url = (
            "https://tokenized.sandbox.bka.sh/v1.2.0-beta/tokenized"
            if sandbox
            else "https://tokenized.pay.bka.sh/v1.2.0-beta/tokenized"
        )

        self.auth = AuthenticationManager(
            app_key=app_key,
            app_secret=app_secret,
            username=username,
            password=password,
            base_url=base_url,
            timeout=timeout,
        )
        self.base_url = base_url

    async def create_payment(
        self,
        amount: Union[str, float],
        invoice_number: str,
        payer_reference: str,
        callback_url: str,
        mode: str = "0011",
        intent: str = "sale",
        **kwargs,
    ) -> CreatePaymentResponse:
        """Async version of create_payment."""
        try:
            request_data = CreatePaymentRequest(
                mode=mode,
                payerReference=payer_reference,
                callbackURL=callback_url,
                amount=str(amount),
                intent=intent,
                merchantInvoiceNumber=invoice_number,
                **kwargs,
            )
        except Exception as e:
            raise ValidationError(f"Invalid payment request: {str(e)}")

        url = f"{self.base_url}/checkout/create"
        headers = await self.auth.get_headers_async()

        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.post(
                    url,
                    headers=headers,
                    json=request_data.model_dump(exclude_none=True),
                )
                response.raise_for_status()
        except httpx.HTTPError as e:
            raise NetworkError(f"HTTP error occurred: {str(e)}")

        response_data = CreatePaymentResponse(**response.json())

        if not response_data.is_success:
            raise PaymentError(
                f"Payment creation failed: {response_data.statusMessage}",
                status_code=response_data.statusCode,
                response_data=response.json(),
            )

        return response_data

    # ... similar async implementations for execute_payment, query_payment, etc.
```

**3.5 Refund API Module (src/bkash/api/refund.py)**

```python
from typing import Optional
from ..models.refund import (
    RefundRequest,
    RefundResponse,
    RefundStatusResponse,
)
from ..exceptions import RefundError, NetworkError
import httpx


class RefundAPI:
    """Handles refund operations."""

    def __init__(self, client):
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
```


### Time Estimate: 14-21 days


***

## Phase 4: Django Integration Layer (Week 5-7)

### Goals

- Create Django reusable app structure
- Implement Django settings integration
- Build webhook views with signature verification
- Create optional payment tracking models
- Develop Django admin interface
- Add Django signals for payment events
- Create management commands for testing


### Deliverables

**4.1 Django App Configuration (src/bkash/django/apps.py)**

```python
from django.apps import AppConfig


class BkashConfig(AppConfig):
    """Django app configuration for bKash integration."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "bkash.django"
    verbose_name = "bKash Payment Gateway"

    def ready(self):
        """Import signals when app is ready."""
        import bkash.django.signals  # noqa
```

**4.2 Django Settings Integration**

```python
# settings.py example configuration

BKASH = {
    # Credentials
    "APP_KEY": env("BKASH_APP_KEY"),
    "APP_SECRET": env("BKASH_APP_SECRET"),
    "USERNAME": env("BKASH_USERNAME"),
    "PASSWORD": env("BKASH_PASSWORD"),

    # Environment
    "SANDBOX": env.bool("BKASH_SANDBOX", default=True),

    # API Configuration
    "TIMEOUT": 30,
    "VERSION": "v1.2.0-beta",

    # Webhook Configuration
    "WEBHOOK_SECRET": env("BKASH_WEBHOOK_SECRET"),
    "WEBHOOK_PATH": "/webhooks/bkash/",

    # Payment Options
    "DEFAULT_CURRENCY": "BDT",
    "DEFAULT_INTENT": "sale",
    "DEFAULT_MODE": "0011",

    # Security
    "VERIFY_WEBHOOK_SIGNATURE": True,
    "LOG_SENSITIVE_DATA": False,

    # Tracking
    "TRACK_PAYMENTS": True,  # Enable payment model tracking
    "AUDIT_LOG_ENABLED": True,
}

INSTALLED_APPS = [
    # ...
    "bkash.django",
    # ...
]
```

**4.3 Payment Tracking Models (src/bkash/django/models.py)**

```python
from django.db import models
from django.conf import settings
from django.utils import timezone


class BkashPayment(models.Model):
    """
    Optional model for tracking bKash payments.

    Stores payment lifecycle for auditing and reconciliation.
    """

    class Status(models.TextChoices):
        INITIATED = "INITIATED", "Initiated"
        PENDING = "PENDING", "Pending"
        COMPLETED = "COMPLETED", "Completed"
        FAILED = "FAILED", "Failed"
        CANCELLED = "CANCELLED", "Cancelled"
        REFUNDED = "REFUNDED", "Refunded"

    # Primary identifiers
    payment_id = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
        help_text="bKash payment ID",
    )
    trx_id = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True,
        db_index=True,
        help_text="bKash transaction ID",
    )

    # Merchant data
    merchant_invoice_number = models.CharField(
        max_length=50,
        db_index=True,
        help_text="Merchant invoice number",
    )
    payer_reference = models.CharField(
        max_length=50,
        help_text="Payer reference ID",
    )

    # Payment details
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Payment amount",
    )
    currency = models.CharField(
        max_length=3,
        default="BDT",
    )
    intent = models.CharField(
        max_length=20,
        default="sale",
    )
    mode = models.CharField(
        max_length=4,
        help_text="Payment mode (0011, 0001)",
    )

    # Status tracking
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.INITIATED,
        db_index=True,
    )

    # Customer information
    customer_msisdn = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        help_text="Customer mobile number",
    )

    # URLs
    bkash_url = models.URLField(
        null=True,
        blank=True,
        help_text="bKash payment URL",
    )
    callback_url = models.URLField(
        help_text="Callback URL",
    )

    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )
    updated_at = models.DateTimeField(auto_now=True)
    payment_create_time = models.DateTimeField(null=True, blank=True)
    payment_execute_time = models.DateTimeField(null=True, blank=True)
    completed_time = models.DateTimeField(null=True, blank=True)

    # Additional data
    raw_request = models.JSONField(
        default=dict,
        help_text="Raw request data",
    )
    raw_response = models.JSONField(
        default=dict,
        help_text="Raw response data",
    )
    error_message = models.TextField(
        null=True,
        blank=True,
        help_text="Error message if payment failed",
    )

    # Foreign key (optional - link to your user/order model)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="bkash_payments",
    )

    class Meta:
        db_table = "bkash_payments"
        verbose_name = "bKash Payment"
        verbose_name_plural = "bKash Payments"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-created_at", "status"]),
            models.Index(fields=["merchant_invoice_number", "status"]),
        ]

    def __str__(self):
        return f"{self.merchant_invoice_number} - {self.status}"

    def mark_as_completed(self, trx_id: str, customer_msisdn: str = None):
        """Mark payment as completed."""
        self.status = self.Status.COMPLETED
        self.trx_id = trx_id
        self.completed_time = timezone.now()
        if customer_msisdn:
            self.customer_msisdn = customer_msisdn
        self.save(update_fields=["status", "trx_id", "completed_time", "customer_msisdn", "updated_at"])

    def mark_as_failed(self, error_message: str = None):
        """Mark payment as failed."""
        self.status = self.Status.FAILED
        if error_message:
            self.error_message = error_message
        self.save(update_fields=["status", "error_message", "updated_at"])


class BkashRefund(models.Model):
    """Track refund transactions."""

    class Status(models.TextChoices):
        INITIATED = "INITIATED", "Initiated"
        COMPLETED = "COMPLETED", "Completed"
        FAILED = "FAILED", "Failed"

    payment = models.ForeignKey(
        BkashPayment,
        on_delete=models.CASCADE,
        related_name="refunds",
    )
    refund_id = models.CharField(
        max_length=50,
        unique=True,
        db_index=True,
    )
    trx_id = models.CharField(max_length=50)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    reason = models.TextField()
    sku = models.CharField(max_length=100, null=True, blank=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.INITIATED,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    completed_time = models.DateTimeField(null=True, blank=True)

    raw_response = models.JSONField(default=dict)

    class Meta:
        db_table = "bkash_refunds"
        verbose_name = "bKash Refund"
        verbose_name_plural = "bKash Refunds"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Refund {self.refund_id} - {self.status}"
```

**4.4 Webhook Views (src/bkash/django/views.py)**

```python
import json
import hmac
import hashlib
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.conf import settings
from django.utils import timezone
from .models import BkashPayment
from .signals import payment_completed, payment_failed
import logging

logger = logging.getLogger(__name__)


def verify_webhook_signature(request_body: bytes, signature: str) -> bool:
    """
    Verify bKash webhook signature using HMAC SHA256.

    Args:
        request_body: Raw request body
        signature: Signature from X-Webhook-Signature header

    Returns:
        True if signature is valid
    """
    webhook_secret = settings.BKASH.get("WEBHOOK_SECRET", "").encode()

    computed_signature = hmac.new(
        webhook_secret,
        request_body,
        hashlib.sha256,
    ).hexdigest()

    return hmac.compare_digest(computed_signature, signature)


@csrf_exempt
@require_POST
def bkash_webhook(request):
    """
    Handle bKash webhook notifications.

    Verifies signature and processes payment status updates.
    """
    # Get signature from header
    signature = request.headers.get("X-Webhook-Signature", "")

    # Verify signature if enabled
    if settings.BKASH.get("VERIFY_WEBHOOK_SIGNATURE", True):
        if not signature:
            logger.warning("Webhook received without signature")
            return JsonResponse({"error": "Missing signature"}, status=401)

        if not verify_webhook_signature(request.body, signature):
            logger.warning("Invalid webhook signature")
            return JsonResponse({"error": "Invalid signature"}, status=401)

    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        logger.error("Invalid JSON in webhook payload")
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    # Extract webhook data
    event_type = payload.get("eventType")
    payment_id = payload.get("paymentID")
    trx_id = payload.get("trxID")
    status = payload.get("transactionStatus")

    logger.info(f"Webhook received: event={event_type}, payment_id={payment_id}, status={status}")

    # Process based on event type
    if event_type == "PaymentCompleted":
        try:
            payment = BkashPayment.objects.get(payment_id=payment_id)
            payment.mark_as_completed(
                trx_id=trx_id,
                customer_msisdn=payload.get("customerMsisdn"),
            )

            # Trigger signal
            payment_completed.send(
                sender=BkashPayment,
                payment=payment,
                webhook_data=payload,
            )

            logger.info(f"Payment {payment_id} marked as completed")

        except BkashPayment.DoesNotExist:
            logger.error(f"Payment {payment_id} not found")
            return JsonResponse({"error": "Payment not found"}, status=404)

    elif event_type == "PaymentFailed":
        try:
            payment = BkashPayment.objects.get(payment_id=payment_id)
            payment.mark_as_failed(
                error_message=payload.get("statusMessage", "Payment failed"),
            )

            # Trigger signal
            payment_failed.send(
                sender=BkashPayment,
                payment=payment,
                webhook_data=payload,
            )

            logger.info(f"Payment {payment_id} marked as failed")

        except BkashPayment.DoesNotExist:
            logger.error(f"Payment {payment_id} not found")
            return JsonResponse({"error": "Payment not found"}, status=404)

    return HttpResponse(status=200)


@csrf_exempt
def bkash_callback(request):
    """
    Handle bKash callback after user completes payment in bKash app.

    This view receives the callback from bKash and executes the payment.
    """
    payment_id = request.GET.get("paymentID")
    status = request.GET.get("status")

    if not payment_id:
        return JsonResponse({"error": "Missing paymentID"}, status=400)

    if status == "success":
        try:
            # Get payment from database
            payment = BkashPayment.objects.get(payment_id=payment_id)

            # Execute payment using bKash client
            from bkash import BkashClient

            client = BkashClient(
                app_key=settings.BKASH["APP_KEY"],
                app_secret=settings.BKASH["APP_SECRET"],
                username=settings.BKASH["USERNAME"],
                password=settings.BKASH["PASSWORD"],
                sandbox=settings.BKASH.get("SANDBOX", True),
            )

            result = client.execute_payment(payment_id)

            if result.is_completed:
                payment.mark_as_completed(
                    trx_id=result.trxID,
                    customer_msisdn=result.customerMsisdn,
                )

                # Redirect to success URL
                return JsonResponse({
                    "status": "success",
                    "message": "Payment completed successfully",
                    "trx_id": result.trxID,
                })
            else:
                payment.mark_as_failed(error_message=result.statusMessage)
                return JsonResponse({
                    "status": "failed",
                    "message": result.statusMessage,
                }, status=400)

        except BkashPayment.DoesNotExist:
            return JsonResponse({"error": "Payment not found"}, status=404)
        except Exception as e:
            logger.exception(f"Error executing payment {payment_id}")
            return JsonResponse({"error": str(e)}, status=500)

    elif status in ["cancel", "failure"]:
        try:
            payment = BkashPayment.objects.get(payment_id=payment_id)
            payment.status = BkashPayment.Status.CANCELLED if status == "cancel" else BkashPayment.Status.FAILED
            payment.save()
        except BkashPayment.DoesNotExist:
            pass

        return JsonResponse({
            "status": status,
            "message": f"Payment {status}",
        })

    return JsonResponse({"error": "Invalid status"}, status=400)
```

**4.5 Django Signals (src/bkash/django/signals.py)**

```python
from django.dispatch import Signal

# Payment lifecycle signals
payment_initiated = Signal()  # providing_args=["payment", "request_data"]
payment_completed = Signal()  # providing_args=["payment", "webhook_data"]
payment_failed = Signal()  # providing_args=["payment", "webhook_data"]
payment_cancelled = Signal()  # providing_args=["payment"]

# Refund signals
refund_initiated = Signal()  # providing_args=["refund", "payment"]
refund_completed = Signal()  # providing_args=["refund"]
refund_failed = Signal()  # providing_args=["refund", "error"]
```

**4.6 Django Admin (src/bkash/django/admin.py)**

```python
from django.contrib import admin
from django.utils.html import format_html
from .models import BkashPayment, BkashRefund


@admin.register(BkashPayment)
class BkashPaymentAdmin(admin.ModelAdmin):
    """Admin interface for bKash payments."""

    list_display = [
        "merchant_invoice_number",
        "payment_id",
        "amount",
        "status_badge",
        "customer_msisdn",
        "created_at",
    ]
    list_filter = [
        "status",
        "currency",
        "created_at",
        "completed_time",
    ]
    search_fields = [
        "payment_id",
        "trx_id",
        "merchant_invoice_number",
        "payer_reference",
        "customer_msisdn",
    ]
    readonly_fields = [
        "payment_id",
        "trx_id",
        "created_at",
        "updated_at",
        "payment_create_time",
        "payment_execute_time",
        "completed_time",
        "raw_request_display",
        "raw_response_display",
    ]
    fieldsets = (
        ("Payment Information", {
            "fields": (
                "payment_id",
                "trx_id",
                "merchant_invoice_number",
                "payer_reference",
            ),
        }),
        ("Amount & Currency", {
            "fields": ("amount", "currency", "intent", "mode"),
        }),
        ("Status", {
            "fields": ("status", "error_message"),
        }),
        ("Customer", {
            "fields": ("customer_msisdn", "user"),
        }),
        ("URLs", {
            "fields": ("bkash_url", "callback_url"),
            "classes": ("collapse",),
        }),
        ("Timestamps", {
            "fields": (
                "created_at",
                "updated_at",
                "payment_create_time",
                "payment_execute_time",
                "completed_time",
            ),
            "classes": ("collapse",),
        }),
        ("Raw Data", {
            "fields": ("raw_request_display", "raw_response_display"),
            "classes": ("collapse",),
        }),
    )

    def status_badge(self, obj):
        """Display status as colored badge."""
        colors = {
            "INITIATED": "gray",
            "PENDING": "orange",
            "COMPLETED": "green",
            "FAILED": "red",
            "CANCELLED": "darkred",
            "REFUNDED": "blue",
        }
        color = colors.get(obj.status, "gray")
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 3px;">{}</span>',
            color,
            obj.get_status_display(),
        )
    status_badge.short_description = "Status"

    def raw_request_display(self, obj):
        """Pretty print raw request JSON."""
        import json
        return format_html("<pre>{}</pre>", json.dumps(obj.raw_request, indent=2))
    raw_request_display.short_description = "Raw Request"

    def raw_response_display(self, obj):
        """Pretty print raw response JSON."""
        import json
        return format_html("<pre>{}</pre>", json.dumps(obj.raw_response, indent=2))
    raw_response_display.short_description = "Raw Response"


@admin.register(BkashRefund)
class BkashRefundAdmin(admin.ModelAdmin):
    """Admin interface for bKash refunds."""

    list_display = [
        "refund_id",
        "payment",
        "amount",
        "status",
        "created_at",
    ]
    list_filter = ["status", "created_at"]
    search_fields = ["refund_id", "trx_id", "payment__payment_id"]
    readonly_fields = [
        "refund_id",
        "created_at",
        "updated_at",
        "completed_time",
    ]
```

**4.7 Management Commands (src/bkash/django/management/commands/bkash_test.py)**

```python
from django.core.management.base import BaseCommand
from django.conf import settings
from bkash import BkashClient
from bkash.exceptions import BkashException


class Command(BaseCommand):
    """Test bKash API connection and authentication."""

    help = "Test bKash API connection"

    def add_arguments(self, parser):
        parser.add_argument(
            "--sandbox",
            action="store_true",
            help="Use sandbox environment",
        )

    def handle(self, *args, **options):
        use_sandbox = options.get("sandbox", settings.BKASH.get("SANDBOX", True))

        self.stdout.write(
            f"Testing bKash API connection ({'Sandbox' if use_sandbox else 'Production'})..."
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
                self.stdout.write(
                    self.style.SUCCESS("✓ Authentication successful!")
                )
                self.stdout.write(f"  Token obtained: {headers['Authorization'][:20]}...")
            else:
                self.stdout.write(
                    self.style.ERROR("✗ Authentication failed - No token received")
                )

        except BkashException as e:
            self.stdout.write(
                self.style.ERROR(f"✗ bKash error: {str(e)}")
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f"✗ Unexpected error: {str(e)}")
            )
```


### Time Estimate: 14-21 days


***

## Phase 5: Testing \& Automation (Week 7-9)

### Goals

- Implement comprehensive unit tests with >90% coverage
- Create integration tests against sandbox API
- Set up contract testing with schemathesis
- Configure code coverage reporting
- Implement automated testing in CI/CD pipeline


### Deliverables

**5.1 Unit Tests (tests/unit/test_auth.py)**

```python
import pytest
from datetime import datetime, timedelta
from unittest.mock import Mock, patch
from bkash.auth import AuthenticationManager, TokenResponse


@pytest.fixture
def auth_manager():
    """Create auth manager fixture."""
    return AuthenticationManager(
        app_key="test_key",
        app_secret="test_secret",
        username="test_user",
        password="test_pass",
        base_url="https://test.bka.sh",
    )


@pytest.fixture
def mock_token_response():
    """Mock token response."""
    return {
        "id_token": "test_id_token_123",
        "token_type": "Bearer",
        "expires_in": 3600,
        "refresh_token": "test_refresh_token_456",
    }


def test_token_response_model(mock_token_response):
    """Test TokenResponse model validation."""
    token = TokenResponse(**mock_token_response)
    assert token.id_token == "test_id_token_123"
    assert token.expires_in == 3600


def test_is_token_valid_no_token(auth_manager):
    """Test token validity check when no token exists."""
    assert not auth_manager._is_token_valid()


def test_is_token_valid_expired(auth_manager):
    """Test token validity check for expired token."""
    auth_manager._id_token = "expired_token"
    auth_manager._token_expiry = datetime.utcnow() - timedelta(minutes=5)
    assert not auth_manager._is_token_valid()


def test_is_token_valid_active(auth_manager):
    """Test token validity check for active token."""
    auth_manager._id_token = "active_token"
    auth_manager._token_expiry = datetime.utcnow() + timedelta(minutes=30)
    assert auth_manager._is_token_valid()


@patch("httpx.Client")
def test_grant_token_success(mock_client, auth_manager, mock_token_response):
    """Test successful token grant."""
    mock_response = Mock()
    mock_response.json.return_value = mock_token_response
    mock_client.return_value.__enter__.return_value.post.return_value = mock_response

    auth_manager._grant_token()

    assert auth_manager._id_token == "test_id_token_123"
    assert auth_manager._refresh_token == "test_refresh_token_456"
    assert auth_manager._token_expiry is not None


@patch("httpx.Client")
def test_get_headers_triggers_grant(mock_client, auth_manager, mock_token_response):
    """Test that get_headers triggers token grant when no token exists."""
    mock_response = Mock()
    mock_response.json.return_value = mock_token_response
    mock_client.return_value.__enter__.return_value.post.return_value = mock_response

    headers = auth_manager.get_headers()

    assert "Authorization" in headers
    assert headers["X-App-Key"] == "test_key"
```

**5.2 Integration Tests (tests/integration/test_payment_flow.py)**

```python
import pytest
import os
from bkash import BkashClient
from bkash.exceptions import PaymentError


@pytest.fixture(scope="module")
def bkash_client():
    """Create bKash client for sandbox testing."""
    return BkashClient(
        app_key=os.getenv("BKASH_APP_KEY"),
        app_secret=os.getenv("BKASH_APP_SECRET"),
        username=os.getenv("BKASH_USERNAME"),
        password=os.getenv("BKASH_PASSWORD"),
        sandbox=True,
    )


@pytest.mark.integration
def test_create_payment_success(bkash_client):
    """Test successful payment creation."""
    response = bkash_client.create_payment(
        amount=100.50,
        invoice_number=f"INV-{int(time.time())}",
        payer_reference="TEST-USER-001",
        callback_url="https://example.com/callback",
    )

    assert response.is_success
    assert response.paymentID is not None
    assert response.bkashURL is not None
    assert float(response.amount) == 100.50


@pytest.mark.integration
def test_create_payment_invalid_amount(bkash_client):
    """Test payment creation with invalid amount."""
    with pytest.raises(ValidationError):
        bkash_client.create_payment(
            amount=-100,
            invoice_number="INV-123",
            payer_reference="TEST-USER-001",
            callback_url="https://example.com/callback",
        )


@pytest.mark.integration
def test_query_payment(bkash_client):
    """Test payment query."""
    # First create a payment
    create_response = bkash_client.create_payment(
        amount=50.00,
        invoice_number=f"INV-{int(time.time())}",
        payer_reference="TEST-USER-002",
        callback_url="https://example.com/callback",
    )

    # Then query it
    query_response = bkash_client.query_payment(create_response.paymentID)

    assert query_response.paymentID == create_response.paymentID
    assert query_response.transactionStatus in ["Initiated", "Pending"]
```

**5.3 Contract Tests (tests/contract/test_api_schema.py)**

```python
import pytest
import schemathesis
from hypothesis import settings


schema = schemathesis.from_uri("https://developer.bka.sh/openapi.json")


@pytest.mark.contract
@schema.parametrize()
@settings(max_examples=50, deadline=5000)
def test_api_schema_compliance(case):
    """
    Test API responses comply with OpenAPI specification.

    Uses schemathesis to generate test cases from OpenAPI spec.
    """
    response = case.call()
    case.validate_response(response)
```

**5.4 Django Integration Tests (tests/integration/test_django.py)**

```python
import pytest
from django.test import TestCase, override_settings
from django.urls import reverse
from bkash.django.models import BkashPayment


@pytest.mark.django_db
class TestBkashPaymentModel(TestCase):
    """Test BkashPayment model."""

    def test_create_payment_record(self):
        """Test creating payment record."""
        payment = BkashPayment.objects.create(
            payment_id="TEST123",
            merchant_invoice_number="INV-001",
            payer_reference="USER-001",
            amount=100.00,
            callback_url="https://example.com/callback",
            mode="0011",
        )

        assert payment.status == BkashPayment.Status.INITIATED
        assert str(payment.amount) == "100.00"

    def test_mark_as_completed(self):
        """Test marking payment as completed."""
        payment = BkashPayment.objects.create(
            payment_id="TEST123",
            merchant_invoice_number="INV-001",
            payer_reference="USER-001",
            amount=100.00,
            callback_url="https://example.com/callback",
            mode="0011",
        )

        payment.mark_as_completed(trx_id="TRX123", customer_msisdn="01712345678")
        payment.refresh_from_db()

        assert payment.status == BkashPayment.Status.COMPLETED
        assert payment.trx_id == "TRX123"
        assert payment.customer_msisdn == "01712345678"


@pytest.mark.django_db
class TestWebhookView(TestCase):
    """Test webhook view."""

    @override_settings(BKASH={"VERIFY_WEBHOOK_SIGNATURE": False})
    def test_webhook_payment_completed(self):
        """Test webhook for completed payment."""
        payment = BkashPayment.objects.create(
            payment_id="TEST123",
            merchant_invoice_number="INV-001",
            payer_reference="USER-001",
            amount=100.00,
            callback_url="https://example.com/callback",
            mode="0011",
        )

        webhook_payload = {
            "eventType": "PaymentCompleted",
            "paymentID": "TEST123",
            "trxID": "TRX123",
            "transactionStatus": "Completed",
            "customerMsisdn": "01712345678",
        }

        response = self.client.post(
            reverse("bkash:webhook"),
            data=webhook_payload,
            content_type="application/json",
        )

        assert response.status_code == 200
        payment.refresh_from_db()
        assert payment.status == BkashPayment.Status.COMPLETED
```

**5.5 Test Configuration (tests/conftest.py)**

```python
import pytest
import os
from dotenv import load_dotenv

# Load test environment variables
load_dotenv(".env.test")


@pytest.fixture(scope="session")
def django_db_setup():
    """Configure test database."""
    from django.conf import settings
    settings.DATABASES["default"] = {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": ":memory:",
    }


@pytest.fixture
def bkash_credentials():
    """Provide test credentials."""
    return {
        "app_key": os.getenv("BKASH_APP_KEY", "test_key"),
        "app_secret": os.getenv("BKASH_APP_SECRET", "test_secret"),
        "username": os.getenv("BKASH_USERNAME", "test_user"),
        "password": os.getenv("BKASH_PASSWORD", "test_pass"),
    }


def pytest_configure(config):
    """Configure pytest with custom markers."""
    config.addinivalue_line("markers", "integration: Integration tests")
    config.addinivalue_line("markers", "contract: Contract tests")
```


### Time Estimate: 14-21 days


***

## Phase 6: Documentation \& Examples (Week 9-10)

### Goals

- Generate API reference documentation
- Write comprehensive user guides
- Create quickstart tutorials
- Develop example projects (standalone + Django)
- Publish documentation to ReadTheDocs/GitHub Pages


### Deliverables

**6.1 MkDocs Configuration (mkdocs.yml)**

```yaml
site_name: bKash Python SDK
site_description: Production-ready Python SDK for bKash Payment Gateway
site_author: Your Name
site_url: https://bkash-python.readthedocs.io

repo_name: yourusername/bkash-python
repo_url: https://github.com/yourusername/bkash-python
edit_uri: edit/main/docs/

theme:
  name: material
  palette:
    - scheme: default
      primary: pink
      accent: pink
      toggle:
        icon: material/brightness-7
        name: Switch to dark mode
    - scheme: slate
      primary: pink
      accent: pink
      toggle:
        icon: material/brightness-4
        name: Switch to light mode
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.top
    - search.suggest
    - search.highlight
    - content.code.copy

plugins:
  - search
  - mkdocstrings:
      handlers:
        python:
          options:
            docstring_style: google
            show_source: true
            show_root_heading: true
            heading_level: 2

markdown_extensions:
  - pymdownx.highlight:
      anchor_linenums: true
  - pymdownx.inlinehilite
  - pymdownx.snippets
  - pymdownx.superfences
  - admonition
  - pymdownx.details
  - pymdownx.tabbed:
      alternate_style: true
  - toc:
      permalink: true

nav:
  - Home: index.md
  - Getting Started:
    - Installation: installation.md
    - Quickstart: quickstart.md
    - Configuration: configuration.md
  - Django Integration:
    - Setup: django-integration.md
    - Models: django-models.md
    - Webhooks: django-webhooks.md
    - Admin: django-admin.md
  - API Reference:
    - Client: api-reference/client.md
    - Authentication: api-reference/auth.md
    - Models: api-reference/models.md
    - Exceptions: api-reference/exceptions.md
  - Examples:
    - Standalone Usage: examples/standalone.md
    - Django Project: examples/django-project.md
    - Async Usage: examples/async.md
  - Advanced:
    - Webhook Security: advanced/webhook-security.md
    - Testing: advanced/testing.md
    - Troubleshooting: advanced/troubleshooting.md
  - Contributing: contributing.md
  - Changelog: changelog.md
```

**6.2 Installation Guide (docs/installation.md)**

```markdown
# Installation

## Requirements

- Python 3.9 or higher
- pip package manager

## Install from PyPI

Install the latest stable version:

\`\`\`bash
pip install bkash-python
\`\`\`

### Optional Dependencies

For Django integration:

\`\`\`bash
pip install bkash-python[django]
\`\`\`

For async support:

\`\`\`bash
pip install bkash-python[async]
\`\`\`

Install all optional dependencies:

\`\`\`bash
pip install bkash-python[django,async]
\`\`\`

## Install from Source

Clone the repository and install in editable mode:

\`\`\`bash
git clone https://github.com/yourusername/bkash-python.git
cd bkash-python
pip install -e .
\`\`\`

## Verify Installation

\`\`\`python
import bkash
print(bkash.__version__)
\`\`\`

## Next Steps

- [Quickstart Guide](quickstart.md)
- [Django Integration](django-integration.md)
```

**6.3 Quickstart Guide (docs/quickstart.md)**

```markdown
# Quickstart Guide

Get started with bKash Python SDK in 5 minutes.

## 1. Get Your Credentials

Sign up for bKash merchant account and obtain:

- App Key
- App Secret
- Username
- Password

## 2. Initialize Client

\`\`\`python
from bkash import BkashClient

client = BkashClient(
    app_key="your_app_key",
    app_secret="your_app_secret",
    username="your_username",
    password="your_password",
    sandbox=True,  # Use False for production
)
\`\`\`

## 3. Create a Payment

\`\`\`python
# Create payment
payment = client.create_payment(
    amount=100.50,
    invoice_number="INV-001",
    payer_reference="CUSTOMER-123",
    callback_url="https://yoursite.com/callback",
)

print(f"Payment ID: {payment.paymentID}")
print(f"Redirect user to: {payment.bkashURL}")
\`\`\`

## 4. Execute Payment

After user completes payment in bKash app:

\`\`\`python
# Execute the payment
result = client.execute_payment(payment.paymentID)

if result.is_completed:
    print(f"Payment successful! Transaction ID: {result.trxID}")
else:
    print(f"Payment failed: {result.statusMessage}")
\`\`\`

## 5. Query Payment Status

\`\`\`python
status = client.query_payment(payment.paymentID)
print(f"Status: {status.transactionStatus}")
\`\`\`

## Error Handling

\`\`\`python
from bkash.exceptions import PaymentError, BkashException

try:
    payment = client.create_payment(...)
except PaymentError as e:
    print(f"Payment error: {e.message}")
    print(f"Status code: {e.status_code}")
except BkashException as e:
    print(f"bKash error: {e}")
\`\`\`

## Async Usage

\`\`\`python
import asyncio
from bkash import AsyncBkashClient

async def main():
    client = AsyncBkashClient(...)
    payment = await client.create_payment(...)
    result = await client.execute_payment(payment.paymentID)

asyncio.run(main())
\`\`\`

## Next Steps

- [Django Integration](django-integration.md)
- [API Reference](api-reference/client.md)
- [Examples](examples/standalone.md)
```

**6.4 Example Django Project (examples/django_project/)**

```python
# examples/django_project/settings.py
INSTALLED_APPS = [
    # ...
    "bkash.django",
    # ...
]

BKASH = {
    "APP_KEY": os.getenv("BKASH_APP_KEY"),
    "APP_SECRET": os.getenv("BKASH_APP_SECRET"),
    "USERNAME": os.getenv("BKASH_USERNAME"),
    "PASSWORD": os.getenv("BKASH_PASSWORD"),
    "SANDBOX": True,
    "WEBHOOK_SECRET": os.getenv("BKASH_WEBHOOK_SECRET"),
    "TRACK_PAYMENTS": True,
}


# examples/django_project/views.py
from django.shortcuts import render, redirect
from bkash import BkashClient
from bkash.django.models import BkashPayment
from django.conf import settings

def checkout(request):
    """Create bKash payment and redirect to bKash."""
    client = BkashClient(
        app_key=settings.BKASH["APP_KEY"],
        app_secret=settings.BKASH["APP_SECRET"],
        username=settings.BKASH["USERNAME"],
        password=settings.BKASH["PASSWORD"],
        sandbox=settings.BKASH["SANDBOX"],
    )

    # Create payment
    result = client.create_payment(
        amount=request.POST.get("amount"),
        invoice_number=f"INV-{request.user.id}-{timezone.now().timestamp()}",
        payer_reference=str(request.user.id),
        callback_url=request.build_absolute_uri("/payment/callback/"),
    )

    # Save to database
    BkashPayment.objects.create(
        payment_id=result.paymentID,
        merchant_invoice_number=result.merchantInvoiceNumber,
        payer_reference=result.payerReference,
        amount=result.amount,
        callback_url=result.callbackURL,
        bkash_url=result.bkashURL,
        mode="0011",
        status=BkashPayment.Status.INITIATED,
        user=request.user,
        raw_response=result.model_dump(),
    )

    # Redirect to bKash
    return redirect(result.bkashURL)
```


### Time Estimate: 7-14 days


***

## Phase 7: Release \& Maintenance (Week 10-11)

### Goals

- Prepare package for PyPI publication
- Create comprehensive CHANGELOG
- Set up semantic versioning
- Establish maintenance guidelines
- Plan long-term support strategy


### Deliverables

**7.1 Release Checklist**

```markdown
# Release Checklist

## Pre-release
- [ ] All tests passing (unit, integration, contract)
- [ ] Code coverage ≥90%
- [ ] Documentation complete and deployed
- [ ] CHANGELOG.md updated with release notes
- [ ] Version number updated in pyproject.toml
- [ ] Security audit completed (bandit, safety)
- [ ] License file included
- [ ] README.md comprehensive

## Release Process
- [ ] Create release branch
- [ ] Tag release (e.g., v0.1.0)
- [ ] Create GitHub release
- [ ] Automated PyPI publishing triggered
- [ ] Verify package on PyPI
- [ ] Test installation from PyPI
- [ ] Update documentation version

## Post-release
- [ ] Announce on social media
- [ ] Update examples/tutorials
- [ ] Monitor issue tracker
- [ ] Respond to initial feedback
```

**7.2 Semantic Versioning Strategy**

```markdown
# Versioning Policy

We follow [Semantic Versioning 2.0.0](https://semver.org/):

## Version Format: MAJOR.MINOR.PATCH

### MAJOR version (Breaking Changes)
- Incompatible API changes
- Removal of deprecated features
- Major architecture changes

### MINOR version (New Features)
- New functionality (backward-compatible)
- New API endpoints support
- Deprecation warnings

### PATCH version (Bug Fixes)
- Backward-compatible bug fixes
- Documentation improvements
- Performance improvements

## Pre-release Versions
- Alpha: `0.1.0a1` - Early development
- Beta: `0.1.0b1` - Feature complete, testing
- Release Candidate: `0.1.0rc1` - Final testing

## Version Lifecycle
- **v0.x.x**: Initial development, API may change
- **v1.0.0**: First stable release
- **v1.x.x**: Stable, backward-compatible updates
- **v2.0.0**: Breaking changes, migration guide provided
```

**7.3 CHANGELOG.md**

```markdown
# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2025-XX-XX

### Added
- Initial release of bKash Python SDK
- Synchronous and asynchronous client interfaces
- Support for bKash Tokenized Checkout API v1.2.0-beta
- Authentication with automatic token refresh
- Payment operations: create, execute, query
- Refund operations: create refund, query refund status
- Transaction search functionality
- Agreement management for tokenized payments
- Webhook signature verification (HMAC SHA256)
- Django integration app with models, views, signals, admin
- Pydantic models for request/response validation
- Comprehensive test suite (unit, integration, contract)
- Full documentation with examples
- Type hints throughout codebase

### Security
- Secure token management with expiration tracking
- Webhook signature verification
- TLS-only communication
- Sensitive data exclusion from logs

## [0.1.0b1] - 2025-XX-XX (Beta)

### Added
- Beta release for community testing
- Core payment functionality
- Basic Django integration

### Fixed
- Token refresh edge case handling
- Webhook verification on Python 3.9

## [0.1.0a1] - 2025-XX-XX (Alpha)

### Added
- Alpha release for early adopters
- Basic payment creation and execution
```

**7.4 Contributing Guidelines (CONTRIBUTING.md)**

```markdown
# Contributing to bKash Python SDK

We welcome contributions! This document explains how to contribute.

## Development Setup

1. Fork and clone the repository
2. Create virtual environment: `python -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install with dev dependencies: `pip install -e ".[dev,django,docs]"`
5. Install pre-commit hooks: `pre-commit install`

## Code Standards

- Follow PEP 8 style guide
- Use Black for code formatting (line length: 88)
- Use isort for import sorting
- Add type hints to all functions
- Write docstrings (Google style)
- Maintain test coverage ≥90%

## Pull Request Process

1. Create feature branch: `git checkout -b feature/your-feature`
2. Write tests for new functionality
3. Run tests: `pytest tests/`
4. Run linters: `black src tests && isort src tests && flake8 src tests && mypy src`
5. Update documentation
6. Commit with clear message
7. Push and create pull request

## Commit Messages

Follow conventional commits:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `test:` Test additions/changes
- `refactor:` Code refactoring
- `chore:` Build/tooling changes

Example: `feat: add refund status query endpoint`

## Testing

- Write tests for all new code
- Run full test suite before submitting PR
- Include integration tests for API changes
- Test on Python 3.9-3.13

## Documentation

- Update docstrings for code changes
- Add examples for new features
- Update README.md if needed
- Build docs locally: `mkdocs serve`

## Reporting Issues

- Check existing issues first
- Provide minimal reproduction case
- Include Python version, OS, package version
- Share relevant logs (redact sensitive data)

## Questions?

Open a discussion on GitHub or contact maintainers.
```

**7.5 Long-term Maintenance Plan**

```markdown
# Maintenance Plan

## Support Schedule

### Active Support
- Latest MAJOR.MINOR version
- Security patches
- Bug fixes
- New features

### Security Support
- Previous MAJOR version (1 year)
- Critical security patches only

### End of Life
- Announced 6 months in advance
- Migration guide provided

## Dependency Updates

### Monthly
- Check for dependency updates
- Run tests against new versions
- Update if compatible

### Quarterly
- Review bKash API changes
- Update to latest API version if needed
- Deprecate old API versions (12-month notice)

## Issue Triage

### Response Times
- Critical security: 24 hours
- Bugs: 7 days
- Features: 14 days
- Questions: 7 days

### Priority Labels
- P0: Critical (production blocking)
- P1: High (major functionality)
- P2: Medium (minor issues)
- P3: Low (nice to have)

## Community Engagement

- Monthly release cycle (patch versions)
- Quarterly feature releases (minor versions)
- Annual major version consideration
- Regular security audits
- Community feedback surveys

## Breaking Change Policy

- 12-month deprecation period
- Deprecation warnings in code
- Migration guides for major versions
- Backward compatibility when feasible
```


### Time Estimate: 7-10 days


***

## Risk Mitigation Strategies

### Technical Risks

**1. bKash API Changes**

- **Risk**: API endpoints or schemas change without notice
- **Mitigation**: Version abstraction layer, automated schema validation, contract testing with schemathesis[^1_4][^1_28][^1_1]

**2. Token Expiration Edge Cases**

- **Risk**: Token expires mid-request or during concurrent operations
- **Mitigation**: Automatic retry with exponential backoff, thread-safe token management, 60-second expiration buffer[^1_1]

**3. Django Version Compatibility**

- **Risk**: Breaking changes in Django versions
- **Mitigation**: Matrix testing across Django 3.2-5.x, deprecation policy aligned with Django LTS support[^1_10][^1_11][^1_17][^1_16]

**4. Webhook Security Vulnerabilities**

- **Risk**: Replay attacks, signature bypass, timing attacks
- **Mitigation**: HMAC SHA256 verification, timestamp validation, constant-time comparison[^1_29][^1_30][^1_7][^1_6]


### Operational Risks

**5. Package Distribution Issues**

- **Risk**: PyPI publishing failures, package corruption
- **Mitigation**: Automated CI/CD with trusted publishing, test installations from TestPyPI first[^1_31][^1_24][^1_25]

**6. Documentation Drift**

- **Risk**: Code changes not reflected in documentation
- **Mitigation**: Auto-generated API reference from docstrings, documentation review in PR process[^1_23][^1_22][^1_21]

**7. Community Support Burden**

- **Risk**: Unsustainable issue volume
- **Mitigation**: Comprehensive troubleshooting guide, community templates, automated issue triage[^1_32][^1_33]

***

## Success Metrics

### Development Phase

- ✅ All CI/CD pipelines passing
- ✅ Code coverage ≥90%
- ✅ Zero high-severity security vulnerabilities (bandit, safety)
- ✅ All API endpoints implemented and tested
- ✅ Documentation completeness score ≥95%


### Post-Release

- 📊 PyPI downloads >100/month (first 3 months)
- 📊 GitHub stars >50 (first 6 months)
- 📊 Issue resolution time <7 days average
- 📊 Community contributions >5 PRs (first year)
- 📊 Zero critical bugs in production

***

## Total Timeline Estimate

| Phase | Duration | Cumulative |
| :-- | :-- | :-- |
| Phase 1: Research \& Planning | 10-14 days | 2 weeks |
| Phase 2: Environment Setup | 7-10 days | 3.5 weeks |
| Phase 3: Core Development | 14-21 days | 7.5 weeks |
| Phase 4: Django Integration | 14-21 days | 11.5 weeks |
| Phase 5: Testing \& Automation | 14-21 days | 15.5 weeks |
| Phase 6: Documentation | 7-14 days | 17.5 weeks |
| Phase 7: Release \& Maintenance | 7-10 days | 19 weeks |
| **TOTAL** | **~19-20 weeks** | **~5 months** |

**Note**: Timeline assumes 1 full-time developer. Parallel work by multiple developers could reduce to 3-4 months.

***

## Conclusion

This comprehensive, phased development plan provides a production-ready roadmap for creating a secure, well-documented, and maintainable Python package for the bKash payment gateway with full Django integration. The plan prioritizes:[^1_34][^1_3][^1_4][^1_11][^1_2][^1_10][^1_1]

- **Security**: HMAC webhook verification, secure token management, TLS enforcement[^1_30][^1_29][^1_7][^1_6]
- **Reliability**: Automatic token refresh, comprehensive error handling, retry logic[^1_9][^1_8][^1_1]
- **Developer Experience**: Intuitive API, extensive documentation, rich examples[^1_22][^1_23][^1_21]
- **Production Readiness**: >90% test coverage, CI/CD automation, semantic versioning[^1_35][^1_17][^1_32][^1_16]
- **Django Integration**: Reusable app, signals, admin interface, webhook handling[^1_11][^1_36][^1_34][^1_10]

By following this plan, you'll deliver an enterprise-grade SDK that Bangladesh's Python/Django developers can confidently integrate into their production applications for secure bKash payment processing.
<span style="display:none">[^1_37][^1_38][^1_39][^1_40][^1_41][^1_42][^1_43][^1_44][^1_45][^1_46][^1_47][^1_48][^1_49][^1_50][^1_51][^1_52][^1_53][^1_54][^1_55][^1_56][^1_57][^1_58][^1_59][^1_60][^1_61][^1_62][^1_63][^1_64][^1_65][^1_66][^1_67][^1_68][^1_69][^1_70][^1_71][^1_72][^1_73][^1_74][^1_75][^1_76][^1_77][^1_78][^1_79][^1_80][^1_81][^1_82][^1_83][^1_84][^1_85][^1_86][^1_87][^1_88][^1_89][^1_90][^1_91][^1_92][^1_93][^1_94][^1_95][^1_96][^1_97]</span>

<div align="center">⁂</div>

[^1_1]: https://bkash.devarif.me/doc.pdf

[^1_2]: https://github.com/rahulhaque/bKash-payment-gateway-web-demo

[^1_3]: https://github.com/Irfan-Chowdhury/bkash-tokenized-checkout

[^1_4]: https://packagist.org/packages/sabitahmad/laravel-bkash

[^1_5]: https://shashangka.com/2020/01/04/bkash-pgw-checkout-angular8-asp-net-core-webapi/

[^1_6]: https://github.com/bKash-developer/webhook-endpoint-php

[^1_7]: https://gist.github.com/prabalsslw/facfa1c0ae8b0dd09a22a878e5430eb4

[^1_8]: https://discuss.python.org/t/how-can-async-support-dispatch-between-sync-and-async-variants-of-the-same-code/15014

[^1_9]: https://www.aeracode.org/2018/02/19/python-async-simplified/

[^1_10]: https://www.bluetickconsultants.com/building-a-scalable-and-maintainable-architecture-for-large-scale-django-projects/

[^1_11]: https://www.hostinger.com/tutorials/django-best-practices

[^1_12]: https://realpython.com/async-io-python/

[^1_13]: https://testdriven.io/blog/django-and-pydantic/

[^1_14]: https://docs.pydantic.dev/latest/concepts/models/

[^1_15]: https://realpython.com/python-pydantic/

[^1_16]: https://atmosly.com/blog/python-ci-cd-pipeline-mastery-a-complete-guide-for-2025

[^1_17]: https://www.pyopensci.org/python-package-guide/continuous-integration/ci.html

[^1_18]: https://semaphore.io/blog/python-continuous-integration-continuous-delivery

[^1_19]: https://autoresearch.github.io/autora/contribute/pre-commit-hooks/

[^1_20]: https://www.pythonsnacks.com/p/pre-commit-hooks-python-git

[^1_21]: https://realpython.com/python-project-documentation-with-mkdocs/

[^1_22]: https://www.pythonsnacks.com/p/python-documentation-generator

[^1_23]: https://towardsdatascience.com/switching-from-sphinx-to-mkdocs-documentation-what-did-i-gain-and-lose-04080338ad38/

[^1_24]: https://www.paigeniedringhaus.com/blog/automatically-publish-a-repo-as-a-py-pi-library-with-git-hub-actions

[^1_25]: https://packaging.python.org/guides/publishing-package-distribution-releases-using-github-actions-ci-cd-workflows/

[^1_26]: https://realpython.com/installable-django-app/

[^1_27]: https://docs.djangoproject.com/en/5.2/intro/reusable-apps/

[^1_28]: https://github.com/ShejanMahamud/bkash-js

[^1_29]: https://developers.apideck.com/guides/webhook-signature-verification

[^1_30]: https://hookdeck.com/webhooks/guides/how-to-implement-sha256-webhook-signature-verification

[^1_31]: https://til.simonwillison.net/pypi/pypi-releases-from-github

[^1_32]: https://azure.github.io/azure-sdk/python_design.html

[^1_33]: https://www.reddit.com/r/datascience/comments/1e5kuhp/for_those_here_who_maintain_internal_libraries/

[^1_34]: https://www.b-list.org/weblog/2007/mar/27/reusable-django-apps/

[^1_35]: https://packaging.python.org/en/latest/discussions/versioning/

[^1_36]: https://dev.to/ksaaskil/tips-for-building-a-clean-rest-api-in-django-2pae

[^1_37]: https://www.linkedin.com/pulse/bkash-payment-integration-app-monotosh-roy

[^1_38]: https://pub.dev/documentation/bkash/latest/

[^1_39]: https://github.com/shariar99/Android-Bkash-Payment-Gateway

[^1_40]: https://www.facebook.com/groups/669771924935289/posts/1080137917232019/

[^1_41]: https://developer.sslcommerz.com/doc/v4/

[^1_42]: https://www.giveturn.com/bkash-payment-gateway-laravel/

[^1_43]: https://www.reddit.com/r/Dhaka/comments/1o25ytw/how_to_get_bkash_api_keys_pgw_access_now/

[^1_44]: https://pypi.org/project/bkash-client/

[^1_45]: https://easycommerce.dev/docs/addons/bkash-payment-integration/

[^1_46]: https://github.com/bKash-developer

[^1_47]: https://codesandbox.io/s/bkash-payment-gateway-p4h5qt

[^1_48]: https://www.scribd.com/document/812217293/Bkash-Technical-Doc

[^1_49]: https://www.youtube.com/watch?v=Oh137yqqU44

[^1_50]: https://www.facebook.com/groups/programmingherocommunity/posts/1163354585119981/

[^1_51]: https://github.com/AbdullahValley/bkash

[^1_52]: https://docs.saasquatch.com/api/webhooks/security

[^1_53]: http://codesandbox.io/p/github/itsrafsanjani/laravel-bkash

[^1_54]: https://www.scribd.com/document/759264452/59f67c44-b153-4643-b743-840b5fd9cb09

[^1_55]: https://socket.dev/npm/package/bkash-payment-api

[^1_56]: https://www.npmjs.com/search?type=61\&q=bkash\&BKASH鉁旓笍Login+[+456win33.com+]

[^1_57]: https://uddoktapay.readme.io/reference/verify-payment-api-guideline

[^1_58]: https://developers.cash.app/cash-app-pay-partner-api/guides/technical-guides/webhooks/webhook-signature-generation

[^1_59]: https://wordpress.org/plugins/woo-payment-bkash/

[^1_60]: https://developers.cash.app/cash-app-afterpay/guides/api-development/webhook-signature-generation

[^1_61]: https://github.com/bKash-developer/bKash-for-woocommerce

[^1_62]: https://www.cashfree.com/docs/api-reference/vrs/webhook-signature-verification

[^1_63]: https://developers.anduintransact.com/docs/webhook-signature-verification

[^1_64]: https://stackoverflow.com/questions/27971156/pattern-for-writing-synchronous-and-asynchronous-methods-in-libraries-and-keepin

[^1_65]: https://forum.djangoproject.com/t/structuring-large-complex-django-projects-and-using-a-services-layer-in-django-projects/1487

[^1_66]: https://www.reddit.com/r/devops/comments/jo8jy4/developers_testing_things_in_a_real_cicd_pipeline/

[^1_67]: https://www.reddit.com/r/django/comments/1gsuhmj/what_is_the_industry_standard_for_django_project/

[^1_68]: https://www.reddit.com/r/Python/comments/1m6rzqv/superfunctions_solving_the_problem_of_duplication/

[^1_69]: https://realpython.com/python-continuous-integration/

[^1_70]: https://python.plainenglish.io/scalable-django-project-architecture-best-practices-for-2025-6be2f9665f7e

[^1_71]: https://www.reddit.com/r/Python/comments/j531n0/an_introduction_to_async_programming_python/

[^1_72]: https://www.reddit.com/r/learnprogramming/comments/1ar08zd/how_to_approach_projectwide_testing_for_a/

[^1_73]: https://stackoverflow.com/questions/41204248/best-practices-for-django-web-app-rest-api-architecture-as-one-project

[^1_74]: https://about.gitlab.com/blog/secure-and-publish-python-packages-a-guide-to-ci-integration/

[^1_75]: https://stackoverflow.com/questions/30743720/how-to-develop-include-a-django-custom-reusable-app-in-a-new-project-are-there

[^1_76]: https://github.com/georgebv/drf-pydantic

[^1_77]: https://www.reddit.com/r/Python/comments/1juie2r/sphinx_vs_mkdocs_vs_your_favorite_pythonic_doc/

[^1_78]: https://forum.djangoproject.com/t/packaging-my-first-reusable-app/10218

[^1_79]: https://stackoverflow.com/questions/78148615/why-use-pydantic-with-django

[^1_80]: https://www.sphinx-doc.org

[^1_81]: https://www.reddit.com/r/django/comments/ffv9ox/has_anyone_actually_been_able_to_make_an_app/

[^1_82]: https://www.reddit.com/r/django/comments/1awb8uk/using_pydantic_for_django_db_models_standard/

[^1_83]: https://github.com/encode/httpx/discussions/1220

[^1_84]: https://forum.djangoproject.com/t/django-official-advanced-tutorial-on-writing-reusable-apps-analysis-and-revision/38033

[^1_85]: https://docs.pydantic.dev/latest/concepts/validators/

[^1_86]: https://stackoverflow.com/questions/76038513/isort-black-strange-behavior

[^1_87]: https://github.com/joergschultzelutter/pypi-publish-workflow

[^1_88]: https://stackoverflow.com/questions/2864448/best-practice-software-versioning

[^1_89]: https://www.speakeasy.com/blog/how-to-create-a-custom-python-sdk

[^1_90]: https://forums.fast.ai/t/howto-add-formating-and-linting-to-nbdev-black-isort-mypy-flake8-pylint/102743

[^1_91]: https://github.com/marketplace/actions/pypi-publish

[^1_92]: https://github.com/gabrielsantello/black-isort-flake8

[^1_93]: https://discuss.python.org/t/documenting-python-versioning-and-stability-expectations/11090

[^1_94]: https://docs.github.com/actions/guides/building-and-testing-python

[^1_95]: https://ljvmiranda921.github.io/notebook/2018/06/21/precommits-using-black-and-flake8/

[^1_96]: https://community.splunk.com/t5/Developing-for-Splunk-Enterprise/Python-SDK-Best-Practices/m-p/430879

[^1_97]: https://www.reddit.com/r/Python/comments/1cyj6w6/how_to_publish_a_python_package_with_github/

#!/bin/bash
# setup_dev.sh

set -e

echo "Setting up bkash-python development environment..."

# Create virtual environment
python3 -m venv venv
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

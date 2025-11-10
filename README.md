# python-package-basic

Simple Python utility package ready for PyPI publishing and Docker builds.

## 🎯 Purpose

This repository serves as a starting point for:
- Setting up Python package publishing to PyPI using pip and twine
- Building and pushing Docker images
- Adding GitHub Actions workflows for automation

## 🚀 Quick Start

### Local Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Run tests
pytest
```

### Using the Package

```python
from frog_utils import greet, add, factorial

print(greet("World"))  # Hello, World!
print(add(2, 3))       # 5
print(factorial(5))    # 120
```

### Using Docker

```bash
# Build the image
docker build -t python-package-example .

# Run the container
docker run python-package-example
```

## 📦 Package Contents

### Text Utilities (`frog_utils.text_utils`)
- `greet(name)` - Generate a greeting message
- `reverse_string(text)` - Reverse a string
- `count_words(text)` - Count words in text

### Math Utilities (`frog_utils.math_utils`)
- `add(a, b)` - Add two numbers
- `multiply(a, b)` - Multiply two numbers
- `factorial(n)` - Calculate factorial

## 🔄 GitHub Actions Workflows

This repository does NOT include GitHub Actions workflows yet. This is intentional to allow you to:
- Set up CI/CD from scratch
- Learn the process of adding automation for Python packages
- Configure PyPI and Docker registry integration step-by-step

## 🧪 Testing

Run the test suite:

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run tests with coverage
pytest --cov=frog_utils --cov-report=html
```

## 📦 Package Information

- **Package Name:** `frog-utils`
- **Registry:** PyPI (default)
- **Python Version:** >=3.9

## 🐳 Docker Image

- **Base Image:** `python:3.11-slim`
- **Health Check:** Included
- **Entry Point:** Demonstrates package functionality

## 📝 License

MIT


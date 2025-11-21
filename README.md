# django-document-generator

Django app for generating documents (PDF, Word, Excel, CSV, etc.).

## Installation

```bash
pip install django-document-generator
```

## Quick Start

Add `document_generator` to your `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    # ...
    "document_generator",
]
```

## Development

This project uses a `dev.py` script for common development tasks:

```bash
# Create virtual environment
python dev.py venv

# Install in development mode
python dev.py install-dev

# Run linting
python dev.py lint

# Format code
python dev.py format

# Run tests
python dev.py test

# Run security checks
python dev.py security
```

## License

MIT


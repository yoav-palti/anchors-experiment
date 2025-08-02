# Anchors Experiment

A modern Python project with a clean, distributable structure.

## Features

- Modern `pyproject.toml` configuration
- Source layout (`src/` directory)
- Type hints
- Testing with pytest
- Code formatting with black
- Linting with flake8
- Type checking with mypy

## Installation

### For Development

1. Clone the repository
2. Install in development mode:

```bash
pip install -e .
```

### For Users

Install directly from the repository:

```bash
pip install git+https://github.com/yoav-palti/anchors-experiment.git
```

## Usage

### As a Command Line Tool

```bash
anchors-experiment
```

### As a Python Module

```python
from tamar_experiment.main import greet

message = greet("World")
print(message)  # Hello, World!
```

## Development

### Setup Development Environment

```bash
pip install -e ".[dev]"
```

### Running Tests

```bash
pytest
```

### Code Formatting

```bash
black src/ tests/
```

### Type Checking

```bash
mypy src/
```

### Linting

```bash
flake8 src/ tests/
```

## Project Structure

```
tamar_experiment/
├── src/
│   └── tamar_experiment/
│       ├── __init__.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── test_main.py
├── pyproject.toml
├── README.md
└── .gitignore
```

## License

MIT License

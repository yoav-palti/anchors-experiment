"""
Tests for the main module.
"""

import pytest
from tamar_experiment.main import greet


def test_greet():
    """Test the greet function."""
    result = greet("World")
    assert result == "Hello, World!"


def test_greet_with_different_name():
    """Test the greet function with a different name."""
    result = greet("Alice")
    assert result == "Hello, Alice!"


def test_greet_empty_string():
    """Test the greet function with an empty string."""
    result = greet("")
    assert result == "Hello, !"

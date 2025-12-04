"""Pytest configuration and shared fixtures for Lean Python tests."""

import pytest


@pytest.fixture
def sample_data():
    """Sample data fixture for testing examples."""
    return {
        "numbers": [1, 2, 3, 4, 5],
        "strings": ["hello", "world", "python"],
        "dict_data": {"name": "Python", "version": "3.11"},
    }


@pytest.fixture
def temp_file(tmp_path):
    """Create a temporary file for testing file operations."""
    file_path = tmp_path / "test_file.txt"
    file_path.write_text("Sample content for testing")
    return file_path

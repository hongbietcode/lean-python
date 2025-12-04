"""
Example tests demonstrating pytest for Phase 1 concepts.

These tests serve as learning examples for students to understand
how to write tests in Python using pytest.
"""

import pytest


class TestDataTypes:
    """Tests demonstrating Python data types testing."""

    def test_string_operations(self):
        """Test string methods and operations."""
        name = "python"
        assert name.upper() == "PYTHON"
        assert name.capitalize() == "Python"
        assert len(name) == 6
        assert "py" in name

    def test_list_operations(self):
        """Test list methods and operations."""
        numbers = [1, 2, 3]
        numbers.append(4)
        assert numbers == [1, 2, 3, 4]
        assert len(numbers) == 4
        assert 3 in numbers

    def test_dictionary_operations(self):
        """Test dictionary methods and operations."""
        person = {"name": "Alice", "age": 30}
        person["city"] = "Hanoi"
        assert person["name"] == "Alice"
        assert "city" in person
        assert len(person) == 3


class TestFunctions:
    """Tests demonstrating function testing."""

    def test_simple_function(self):
        """Test a simple addition function."""

        def add(a, b):
            return a + b

        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0

    @pytest.mark.parametrize(
        "a,b,expected",
        [
            (1, 2, 3),
            (0, 0, 0),
            (-1, 1, 0),
            (10, 20, 30),
        ],
    )
    def test_add_function_parametrized(self, a, b, expected):
        """Test addition with multiple inputs using parametrize."""

        def add(x, y):
            return x + y

        assert add(a, b) == expected

    def test_function_with_default_args(self):
        """Test function with default arguments."""

        def greet(name, greeting="Hello"):
            return f"{greeting}, {name}!"

        assert greet("Alice") == "Hello, Alice!"
        assert greet("Bob", "Hi") == "Hi, Bob!"


class TestControlFlow:
    """Tests demonstrating control flow testing."""

    def test_if_else(self):
        """Test conditional logic."""

        def check_positive(num):
            if num > 0:
                return "positive"
            elif num < 0:
                return "negative"
            else:
                return "zero"

        assert check_positive(5) == "positive"
        assert check_positive(-3) == "negative"
        assert check_positive(0) == "zero"

    def test_for_loop(self):
        """Test loop operations."""

        def sum_list(numbers):
            total = 0
            for num in numbers:
                total += num
            return total

        assert sum_list([1, 2, 3, 4, 5]) == 15
        assert sum_list([]) == 0
        assert sum_list([10]) == 10


class TestListComprehensions:
    """Tests demonstrating list comprehension testing."""

    def test_simple_comprehension(self):
        """Test basic list comprehension."""
        numbers = [1, 2, 3, 4, 5]
        squared = [x**2 for x in numbers]
        assert squared == [1, 4, 9, 16, 25]

    def test_comprehension_with_condition(self):
        """Test list comprehension with filter."""
        numbers = [1, 2, 3, 4, 5, 6]
        evens = [x for x in numbers if x % 2 == 0]
        assert evens == [2, 4, 6]


class TestExceptionHandling:
    """Tests demonstrating exception handling."""

    def test_exception_raised(self):
        """Test that an exception is raised."""

        def divide(a, b):
            if b == 0:
                raise ValueError("Cannot divide by zero")
            return a / b

        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)

    def test_no_exception(self):
        """Test that no exception is raised for valid input."""

        def divide(a, b):
            if b == 0:
                raise ValueError("Cannot divide by zero")
            return a / b

        result = divide(10, 2)
        assert result == 5.0


class TestFixtureUsage:
    """Tests demonstrating pytest fixture usage."""

    def test_with_sample_data(self, sample_data):
        """Test using the sample_data fixture."""
        assert len(sample_data["numbers"]) == 5
        assert "python" in sample_data["strings"]
        assert sample_data["dict_data"]["name"] == "Python"

    def test_with_temp_file(self, temp_file):
        """Test using the temp_file fixture."""
        content = temp_file.read_text()
        assert "Sample content" in content
        assert temp_file.exists()

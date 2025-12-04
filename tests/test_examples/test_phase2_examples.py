"""
Example tests demonstrating pytest for Phase 2 concepts (OOP).

These tests show how to test object-oriented Python code.
"""

import pytest


class BankAccount:
    """Sample class for testing OOP concepts."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance

    def __str__(self):
        return f"BankAccount({self.owner}, balance={self.balance})"


class TestBankAccount:
    """Tests for BankAccount class."""

    def test_account_creation(self):
        """Test creating a bank account."""
        account = BankAccount("Alice", 1000)
        assert account.owner == "Alice"
        assert account.balance == 1000

    def test_account_default_balance(self):
        """Test default balance is zero."""
        account = BankAccount("Bob")
        assert account.balance == 0

    def test_deposit(self):
        """Test depositing money."""
        account = BankAccount("Alice", 100)
        new_balance = account.deposit(50)
        assert new_balance == 150
        assert account.balance == 150

    def test_deposit_invalid_amount(self):
        """Test depositing invalid amount raises error."""
        account = BankAccount("Alice", 100)
        with pytest.raises(ValueError, match="must be positive"):
            account.deposit(-50)

    def test_withdraw(self):
        """Test withdrawing money."""
        account = BankAccount("Alice", 100)
        new_balance = account.withdraw(30)
        assert new_balance == 70
        assert account.balance == 70

    def test_withdraw_insufficient_funds(self):
        """Test withdrawing more than balance raises error."""
        account = BankAccount("Alice", 50)
        with pytest.raises(ValueError, match="Insufficient funds"):
            account.withdraw(100)

    def test_str_representation(self):
        """Test string representation of account."""
        account = BankAccount("Alice", 1000)
        assert "Alice" in str(account)
        assert "1000" in str(account)


class Rectangle:
    """Sample class demonstrating properties and methods."""

    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        """Calculate rectangle area."""
        return self.width * self.height

    @property
    def perimeter(self):
        """Calculate rectangle perimeter."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Check if rectangle is a square."""
        return self.width == self.height


class TestRectangle:
    """Tests for Rectangle class."""

    def test_rectangle_creation(self):
        """Test creating a rectangle."""
        rect = Rectangle(5, 3)
        assert rect.width == 5
        assert rect.height == 3

    def test_area_calculation(self):
        """Test area property."""
        rect = Rectangle(4, 6)
        assert rect.area == 24

    def test_perimeter_calculation(self):
        """Test perimeter property."""
        rect = Rectangle(4, 6)
        assert rect.perimeter == 20

    def test_is_square_true(self):
        """Test is_square returns True for square."""
        rect = Rectangle(5, 5)
        assert rect.is_square() is True

    def test_is_square_false(self):
        """Test is_square returns False for rectangle."""
        rect = Rectangle(5, 3)
        assert rect.is_square() is False


class TestInheritance:
    """Tests demonstrating inheritance testing."""

    class Animal:
        """Base class for inheritance example."""

        def __init__(self, name):
            self.name = name

        def speak(self):
            return "Some sound"

    class Dog(Animal):
        """Dog class inheriting from Animal."""

        def speak(self):
            return "Woof!"

    class Cat(Animal):
        """Cat class inheriting from Animal."""

        def speak(self):
            return "Meow!"

    def test_dog_inheritance(self):
        """Test Dog inherits from Animal."""
        dog = self.Dog("Buddy")
        assert isinstance(dog, self.Animal)
        assert dog.name == "Buddy"
        assert dog.speak() == "Woof!"

    def test_cat_inheritance(self):
        """Test Cat inherits from Animal."""
        cat = self.Cat("Whiskers")
        assert isinstance(cat, self.Animal)
        assert cat.name == "Whiskers"
        assert cat.speak() == "Meow!"


@pytest.fixture
def bank_account():
    """Fixture providing a bank account for testing."""
    return BankAccount("Test User", 1000)


class TestWithFixtures:
    """Tests using fixtures for setup."""

    def test_account_operations(self, bank_account):
        """Test multiple operations on same account."""
        bank_account.deposit(500)
        assert bank_account.balance == 1500

        bank_account.withdraw(200)
        assert bank_account.balance == 1300

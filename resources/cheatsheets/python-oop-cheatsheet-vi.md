# 🎯 Python OOP Cheat Sheet - Tiếng Việt

Quick reference cho Object-Oriented Programming trong Python.

---

## 📦 Classes & Objects

### Tạo Class Cơ Bản
```python
class Dog:
    """Represents a dog."""

    def __init__(self, name, age):
        """Constructor - khởi tạo object."""
        self.name = name  # Instance attribute
        self.age = age

    def bark(self):
        """Instance method."""
        return f"{self.name} says Woof!"

# Tạo objects (instances)
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)
print(dog1.bark())  # "Buddy says Woof!"
```

### Instance vs Class Attributes
```python
class Car:
    # Class attribute (shared bởi tất cả instances)
    wheels = 4

    def __init__(self, brand, model):
        # Instance attributes (unique cho mỗi instance)
        self.brand = brand
        self.model = model

car = Car("Toyota", "Camry")
print(car.wheels)  # 4 (class attribute)
print(car.brand)   # "Toyota" (instance attribute)

# Thay đổi class attribute cho tất cả instances
Car.wheels = 6
```

---

## 🔧 Methods

### Instance Methods
```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        """Instance method - dùng self để access instance."""
        self.balance += amount
        return self.balance
```

### Class Methods
```python
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        """Class method - dùng cls thay vì self."""
        year, month, day = map(int, date_string.split('-'))
        return cls(year, month, day)  # Trả về instance mới

# Gọi class method
date = Date.from_string("2024-12-04")
```

### Static Methods
```python
class Math:
    @staticmethod
    def add(x, y):
        """Static method - không cần self hay cls."""
        return x + y

# Gọi static method
result = Math.add(5, 3)  # 8
```

---

## 🔒 Encapsulation (Đóng Gói)

### Private Attributes
```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance      # Protected (convention)
        self.__secret = "password"   # Private (name mangling)

    def get_balance(self):
        """Public method để access private data."""
        return self._balance

account = BankAccount(1000)
print(account._balance)      # Có thể access (nhưng không nên)
# print(account.__secret)    # AttributeError!
```

### Properties
```python
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        """Getter - read attribute."""
        return self._name

    @name.setter
    def name(self, value):
        """Setter - write attribute."""
        if not value:
            raise ValueError("Name cannot be empty")
        self._name = value

person = Person("Alice")
print(person.name)     # Gọi getter
person.name = "Bob"    # Gọi setter
```

---

## 👨‍👩‍👧 Inheritance (Kế Thừa)

### Inheritance Cơ Bản
```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

class Dog(Animal):
    """Dog inherits from Animal."""

    def speak(self):
        """Override parent method."""
        return f"{self.name} says Woof!"

dog = Dog("Buddy")
print(dog.speak())  # "Buddy says Woof!"
```

### super() Function
```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Gọi parent __init__
        self.breed = breed

dog = Dog("Buddy", "Labrador")
```

### Multiple Inheritance
```python
class Flyable:
    def fly(self):
        return "Flying!"

class Swimmable:
    def swim(self):
        return "Swimming!"

class Duck(Flyable, Swimmable):
    """Duck can fly and swim."""
    pass

duck = Duck()
print(duck.fly())   # "Flying!"
print(duck.swim())  # "Swimming!"

# Method Resolution Order (MRO)
print(Duck.__mro__)
```

---

## 🎭 Polymorphism (Đa Hình)

### Duck Typing
```python
class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

def make_sound(animal):
    """Polymorphism - không cần check type."""
    return animal.speak()

dog = Dog()
cat = Cat()
print(make_sound(dog))  # "Woof!"
print(make_sound(cat))  # "Meow!"
```

### Abstract Base Classes
```python
from abc import ABC, abstractmethod

class Shape(ABC):
    """Abstract class - không thể instantiate."""

    @abstractmethod
    def area(self):
        """Abstract method - phải implement ở child class."""
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        """Implement abstract method."""
        return 3.14 * self.radius ** 2

# shape = Shape()  # TypeError!
circle = Circle(5)
print(circle.area())  # 78.5
```

---

## ✨ Magic Methods (Dunder Methods)

### String Representation
```python
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        """For print() and str()."""
        return f"{self.title} by {self.author}"

    def __repr__(self):
        """For developers - should be unambiguous."""
        return f"Book('{self.title}', '{self.author}')"

book = Book("1984", "Orwell")
print(book)        # Gọi __str__
print(repr(book))  # Gọi __repr__
```

### Comparison Methods
```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        """Equal: =="""
        return self.age == other.age

    def __lt__(self, other):
        """Less than: <"""
        return self.age < other.age

    def __le__(self, other):
        """Less than or equal: <="""
        return self.age <= other.age

p1 = Person("Alice", 25)
p2 = Person("Bob", 30)
print(p1 < p2)   # True
print(p1 == p2)  # False
```

### Arithmetic Operators
```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Addition: +"""
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, scalar):
        """Multiplication: *"""
        return Vector(self.x * scalar, self.y * scalar)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

v1 = Vector(1, 2)
v2 = Vector(3, 4)
print(v1 + v2)   # Vector(4, 6)
print(v1 * 3)    # Vector(3, 6)
```

### Container Emulation
```python
class Playlist:
    def __init__(self):
        self._songs = []

    def __len__(self):
        """len(playlist)"""
        return len(self._songs)

    def __getitem__(self, index):
        """playlist[0]"""
        return self._songs[index]

    def __setitem__(self, index, value):
        """playlist[0] = 'song'"""
        self._songs[index] = value

    def __contains__(self, item):
        """'song' in playlist"""
        return item in self._songs

    def add(self, song):
        self._songs.append(song)

playlist = Playlist()
playlist.add("Song 1")
playlist.add("Song 2")
print(len(playlist))           # 2
print(playlist[0])             # "Song 1"
print("Song 1" in playlist)    # True
```

### Context Managers
```python
class FileHandler:
    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        """Called when entering 'with' block."""
        self.file = open(self.filename, 'w')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Called when exiting 'with' block."""
        if self.file:
            self.file.close()
        return False  # Don't suppress exceptions

# Sử dụng
with FileHandler('data.txt') as f:
    f.write('Hello')
# File tự động đóng
```

### Callable Objects
```python
class Multiplier:
    def __init__(self, factor):
        self.factor = factor

    def __call__(self, x):
        """Make object callable like a function."""
        return x * self.factor

double = Multiplier(2)
triple = Multiplier(3)
print(double(5))  # 10
print(triple(5))  # 15
```

---

## 📋 Composition vs Inheritance

### Inheritance (IS-A Relationship)
```python
class Animal:
    def breathe(self):
        return "Breathing"

class Dog(Animal):
    """Dog IS-A Animal."""
    pass
```

### Composition (HAS-A Relationship)
```python
class Engine:
    def start(self):
        return "Engine started"

class Car:
    """Car HAS-A Engine."""
    def __init__(self):
        self.engine = Engine()  # Composition

    def start(self):
        return self.engine.start()

car = Car()
print(car.start())  # "Engine started"
```

**Khi nào dùng?**
- **Inheritance**: Khi có quan hệ "is-a" rõ ràng (Dog is an Animal)
- **Composition**: Khi muốn flexibility và reusability (Car has an Engine)

---

## 🛡️ Exception Handling với Classes

### Custom Exceptions
```python
class ValidationError(Exception):
    """Custom exception cho validation errors."""
    pass

class AgeValidationError(ValidationError):
    """Specific error cho age validation."""
    pass

def validate_age(age):
    if age < 0:
        raise AgeValidationError("Age cannot be negative")
    if age > 150:
        raise AgeValidationError("Age too high")
    return True

try:
    validate_age(-5)
except AgeValidationError as e:
    print(f"Error: {e}")
```

---

## 📊 Type Checking

### isinstance() & issubclass()
```python
class Animal:
    pass

class Dog(Animal):
    pass

dog = Dog()

# Check instance type
print(isinstance(dog, Dog))     # True
print(isinstance(dog, Animal))  # True (inheritance)
print(isinstance(dog, str))     # False

# Check class inheritance
print(issubclass(Dog, Animal))  # True
print(issubclass(Animal, Dog))  # False
```

---

## 🎯 Best Practices

### ✅ DO (Nên Làm)
```python
# Descriptive class names (CamelCase)
class ShoppingCart:
    pass

# Use properties for computed attributes
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def area(self):
        return self.width * self.height

# Prefer composition over inheritance
class Car:
    def __init__(self):
        self.engine = Engine()  # Good!

# Use __repr__ for debugging
def __repr__(self):
    return f"MyClass({self.attr})"
```

### ❌ DON'T (Không Nên)
```python
# Mutable default arguments
class Bad:
    def __init__(self, items=[]):  # BAD!
        self.items = items

    # FIX:
    def __init__(self, items=None):
        self.items = items if items else []

# Modifying class attributes from instances
class Bad:
    count = 0

    def increment(self):
        self.count += 1  # Creates instance attribute!

    # FIX:
    def increment(self):
        Bad.count += 1  # Modify class attribute

# Too deep inheritance hierarchy
# Bad: A -> B -> C -> D -> E -> F
# Good: Prefer composition
```

---

## 📖 Quick Reference Table

| Concept | Syntax | Purpose |
|---------|--------|---------|
| **Define Class** | `class Name:` | Tạo class mới |
| **Constructor** | `def __init__(self):` | Khởi tạo object |
| **Instance Method** | `def method(self):` | Method cho instance |
| **Class Method** | `@classmethod` | Method cho class |
| **Static Method** | `@staticmethod` | Utility method |
| **Property** | `@property` | Getter cho attribute |
| **Inheritance** | `class Child(Parent):` | Kế thừa |
| **Multiple Inheritance** | `class C(A, B):` | Kế thừa nhiều class |
| **Super** | `super().__init__()` | Gọi parent method |
| **Abstract Class** | `from abc import ABC` | Define interface |
| **Private Attribute** | `self.__attr` | Name mangling |
| **Protected Attribute** | `self._attr` | Convention only |

---

## 🔗 References

- [Python Official Docs - Classes](https://docs.python.org/3/tutorial/classes.html)
- [Real Python - OOP](https://realpython.com/python3-object-oriented-programming/)
- [Python Data Model](https://docs.python.org/3/reference/datamodel.html)

---

**Tip:** Practice bằng cách implement các classes đơn giản rồi dần dần phức tạp hơn! 🚀

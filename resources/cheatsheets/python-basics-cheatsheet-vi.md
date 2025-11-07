# 🐍 Python Basics Cheat Sheet - Tiếng Việt

## 📌 Kiểu Dữ Liệu Cơ Bản

### Numbers (Số)
```python
# Integer (Số nguyên)
age = 25
count = -10
big_num = 1_000_000  # Dùng _ để dễ đọc

# Float (Số thực)
price = 19.99
pi = 3.14159
scientific = 1.5e3  # 1500.0

# Complex (Số phức)
z = 3 + 4j
```

### Strings (Chuỗi)
```python
# Tạo strings
name = 'Alice'
message = "Hello"
multiline = """Line 1
Line 2"""

# String operations
full = "Hello" + " " + "World"  # Concatenation
repeat = "Ha" * 3               # "HaHaHa"

# F-strings (Khuyến khích! ⭐)
age = 25
msg = f"I am {age} years old"
calc = f"2 + 2 = {2 + 2}"

# String methods
text = "python"
text.upper()        # "PYTHON"
text.capitalize()   # "Python"
text.replace("p", "j")  # "jython"
len(text)          # 6
```

### Booleans
```python
is_active = True
is_deleted = False

# Comparisons trả về boolean
5 > 3      # True
10 == 10   # True
"a" != "b" # True
```

### None
```python
result = None  # Không có giá trị

# Kiểm tra None (dùng 'is', không dùng '==')
if result is None:
    print("No value")
```

## 🔧 Operators (Toán Tử)

### Arithmetic (Số học)
```python
10 + 3   # 13  (Cộng)
10 - 3   # 7   (Trừ)
10 * 3   # 30  (Nhân)
10 / 3   # 3.33... (Chia)
10 // 3  # 3   (Chia nguyên)
10 % 3   # 1   (Chia lấy dư)
10 ** 3  # 1000 (Lũy thừa)
```

### Comparison (So sánh)
```python
5 == 5   # True  (Bằng)
5 != 3   # True  (Khác)
5 > 3    # True  (Lớn hơn)
5 < 10   # True  (Nhỏ hơn)
5 >= 5   # True  (Lớn hơn hoặc bằng)
5 <= 5   # True  (Nhỏ hơn hoặc bằng)
```

### Logical (Logic)
```python
True and False  # False (Cả hai phải True)
True or False   # True  (Một trong hai True)
not True        # False (Đảo ngược)

# Kết hợp
age = 25
has_license = True
can_drive = age >= 18 and has_license
```

### Assignment (Gán)
```python
x = 10
x += 5   # x = x + 5  -> 15
x -= 3   # x = x - 3  -> 12
x *= 2   # x = x * 2  -> 24
x /= 4   # x = x / 4  -> 6.0
```

## 🎛️ Control Flow

### If/Elif/Else
```python
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

# Inline if-else (ternary)
status = "Pass" if score >= 60 else "Fail"
```

### For Loops
```python
# Lặp qua list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(fruit)

# Lặp với range
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)

for i in range(1, 6):     # 1, 2, 3, 4, 5
    print(i)

for i in range(0, 10, 2): # 0, 2, 4, 6, 8
    print(i)

# Enumerate (lấy cả index)
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")
```

### While Loops
```python
count = 0
while count < 5:
    print(count)
    count += 1  # Quan trọng! Tránh infinite loop
```

### Break & Continue
```python
# Break - Thoát loop ngay lập tức
for i in range(10):
    if i == 5:
        break
    print(i)  # 0, 1, 2, 3, 4

# Continue - Bỏ qua iteration hiện tại
for i in range(5):
    if i == 2:
        continue
    print(i)  # 0, 1, 3, 4
```

## 📦 Data Structures

### Lists (Danh Sách)
```python
# Tạo list
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]
empty = []

# Indexing
numbers[0]    # 1 (phần tử đầu)
numbers[-1]   # 5 (phần tử cuối)

# Slicing
numbers[1:3]  # [2, 3]
numbers[:3]   # [1, 2, 3]
numbers[2:]   # [3, 4, 5]

# Methods
numbers.append(6)        # Thêm vào cuối
numbers.insert(0, 0)     # Thêm vào vị trí
numbers.remove(3)        # Xóa giá trị
numbers.pop()            # Xóa phần tử cuối
len(numbers)             # Độ dài
numbers.sort()           # Sắp xếp
numbers.reverse()        # Đảo ngược
```

### Tuples (Bất Biến)
```python
# Tạo tuple (không thể thay đổi)
coords = (10, 20)
single = (1,)  # Tuple 1 phần tử cần dấu phẩy

# Unpacking
x, y = coords
```

### Dictionaries (Từ Điển)
```python
# Tạo dict
person = {
    "name": "Alice",
    "age": 25,
    "city": "Hanoi"
}

# Truy cập
person["name"]           # "Alice"
person.get("age")        # 25
person.get("email", "")  # "" (default)

# Methods
person["email"] = "alice@email.com"  # Thêm/sửa
del person["city"]       # Xóa
person.keys()            # dict_keys(['name', 'age', 'email'])
person.values()          # dict_values(['Alice', 25, 'alice@email.com'])
person.items()           # Key-value pairs

# Lặp qua dict
for key, value in person.items():
    print(f"{key}: {value}")
```

### Sets (Tập Hợp)
```python
# Tạo set (không trùng lặp, không thứ tự)
numbers = {1, 2, 3, 4, 5}
unique = {1, 1, 2, 2, 3}  # {1, 2, 3}

# Operations
numbers.add(6)           # Thêm
numbers.remove(1)        # Xóa
numbers.discard(10)      # Xóa (không lỗi nếu không tồn tại)

# Set operations
a = {1, 2, 3}
b = {3, 4, 5}
a | b  # {1, 2, 3, 4, 5} (Union)
a & b  # {3} (Intersection)
a - b  # {1, 2} (Difference)
```

## 🔨 Functions

### Định Nghĩa Function
```python
# Function cơ bản
def greet(name):
    return f"Hello, {name}!"

result = greet("Alice")

# Multiple parameters
def add(a, b):
    return a + b

# Default parameters
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Alice")              # "Hello, Alice!"
greet("Bob", "Hi")          # "Hi, Bob!"

# *args - Variable positional arguments
def sum_all(*numbers):
    return sum(numbers)

sum_all(1, 2, 3, 4)  # 10

# **kwargs - Variable keyword arguments
def print_info(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25)
```

### Lambda Functions
```python
# Lambda (anonymous function)
square = lambda x: x ** 2
square(5)  # 25

add = lambda a, b: a + b
add(3, 4)  # 7

# Thường dùng với map, filter
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))
# [1, 4, 9, 16, 25]

evens = list(filter(lambda x: x % 2 == 0, numbers))
# [2, 4]
```

## 📥 Input/Output

### Print
```python
# Print cơ bản
print("Hello")
print("Name:", name, "Age:", age)

# F-string (best practice)
print(f"Name: {name}, Age: {age}")

# Custom separator & ending
print("A", "B", "C", sep="-")  # A-B-C
print("Loading", end="...")    # Loading...
```

### Input
```python
# Nhận input (luôn trả về string)
name = input("Your name: ")
age = int(input("Your age: "))  # Convert sang int
price = float(input("Price: ")) # Convert sang float
```

## 🎨 List Comprehensions

```python
# Cách cũ
squares = []
for i in range(10):
    squares.append(i ** 2)

# List comprehension (ngắn gọn hơn)
squares = [i**2 for i in range(10)]

# Với điều kiện
evens = [i for i in range(10) if i % 2 == 0]
# [0, 2, 4, 6, 8]

# Dict comprehension
squares_dict = {i: i**2 for i in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Set comprehension
unique_lengths = {len(word) for word in ["hi", "hello", "hey"]}
# {2, 5, 3}
```

## 📚 Modules

### Import
```python
# Import toàn bộ module
import math
print(math.pi)

# Import specific items
from math import pi, sqrt
print(pi)

# Import với alias
import numpy as np
import pandas as pd

# Import tất cả (không khuyến khích)
from math import *
```

### Common Built-in Modules
```python
import math       # Toán học
import random     # Random numbers
import datetime   # Date & time
import json       # JSON handling
import os         # OS operations
import sys        # System-specific
```

## 🎯 Useful Built-in Functions

```python
# Type checking & conversion
type(x)          # Kiểm tra type
int("42")        # String -> int
float("3.14")    # String -> float
str(42)          # Number -> string
bool(1)          # Any -> boolean

# Math
abs(-5)          # 5 (Giá trị tuyệt đối)
round(3.7)       # 4 (Làm tròn)
pow(2, 3)        # 8 (2^3)
min(1, 2, 3)     # 1
max(1, 2, 3)     # 3
sum([1, 2, 3])   # 6

# Collections
len([1, 2, 3])   # 3 (Độ dài)
sorted([3, 1, 2]) # [1, 2, 3] (Sắp xếp)
reversed([1,2,3]) # [3, 2, 1] (Đảo ngược)
enumerate(list)   # Index + value pairs
zip(list1, list2) # Ghép 2 lists

# String
ord('A')         # 65 (ASCII value)
chr(65)          # 'A' (Char từ ASCII)

# Utility
range(5)         # 0, 1, 2, 3, 4
isinstance(x, int) # Kiểm tra instance
help(function)   # Xem documentation
```

## 💡 Best Practices

### Naming Conventions (PEP 8)
```python
# Variables & functions: snake_case
user_name = "Alice"
def calculate_total(): pass

# Constants: UPPER_CASE
MAX_SIZE = 100
API_KEY = "secret"

# Classes: PascalCase
class UserProfile: pass
class ShoppingCart: pass

# Private: _leading_underscore
_internal_var = "private"
```

### Code Style
```python
# Thụt lề: 4 spaces (không dùng tabs)
if True:
    print("4 spaces")

# Spacing
x = 5               # ✅
x=5                 # ❌

result = func(a, b) # ✅
result=func(a,b)    # ❌

# Line length: <= 79 characters
# Comment: <= 72 characters
```

## 🐛 Common Errors

```python
# IndentationError
# if True:
# print("Forgot indent!")  # ❌

# NameError
# print(undefined_var)  # ❌

# TypeError
# "5" + 5  # ❌ Không thể + string và int
"5" + str(5)  # ✅

# IndexError
# list[10]  # ❌ Index không tồn tại

# KeyError
# dict["key"]  # ❌ Key không tồn tại
dict.get("key")  # ✅ Trả về None nếu không có

# ZeroDivisionError
# 10 / 0  # ❌ Chia cho 0
```

## 🔗 Quick References

### String Formatting
```python
name = "Alice"
age = 25

# Old style (avoid)
"%s is %d years old" % (name, age)

# .format() (okay)
"{} is {} years old".format(name, age)

# f-strings (best! Python 3.6+) ⭐
f"{name} is {age} years old"
f"{name.upper()} - {age + 1}"
f"Price: ${price:.2f}"  # 2 decimal places
```

### File Operations
```python
# Đọc file
with open("file.txt", "r") as f:
    content = f.read()

# Ghi file
with open("file.txt", "w") as f:
    f.write("Hello")

# Append
with open("file.txt", "a") as f:
    f.write("More text")

# Đọc từng dòng
with open("file.txt", "r") as f:
    for line in f:
        print(line.strip())
```

---

## 📖 Tham Khảo Nhanh

| Tác vụ | Code |
|--------|------|
| In ra màn hình | `print(x)` |
| Nhận input | `input("Prompt: ")` |
| Kiểm tra type | `type(x)` |
| Convert type | `int()`, `str()`, `float()` |
| Độ dài | `len(x)` |
| Làm tròn | `round(x, 2)` |
| Tạo range | `range(start, stop, step)` |
| Sắp xếp | `sorted(list)` |
| Đảo ngược | `reversed(list)` |
| Tìm min/max | `min(list)`, `max(list)` |
| Tổng | `sum(list)` |
| Kiểm tra thành viên | `x in list` |

---

**💾 Save this cheat sheet và refer back thường xuyên!**

**📚 Full documentation:** [docs.python.org](https://docs.python.org/3/)

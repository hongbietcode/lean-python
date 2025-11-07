# 🤝 Contributing to Lean Python

Cảm ơn bạn quan tâm đến Lean Python! Guide này hướng dẫn cách tiếp tục phát triển và mở rộng nội dung.

---

## 📊 Current Status (Updated 2025-11-07)

### ✅ Hoàn Thành 100%

**Project Structure:**
- ✅ 54 Jupyter notebooks (all phases)
- ✅ 10 Phase READMEs
- ✅ Complete documentation (README, QUICK_START, etc.)
- ✅ Project configuration (pyproject.toml, .gitignore)
- ✅ Resources & cheat sheets

**Phase 1: Python Basics** - **FULLY DETAILED**
- ✅ 6 notebooks with complete content
- ✅ 200+ code examples
- ✅ 24+ exercises with solutions
- ✅ 6 mini challenges
- ✅ Vietnamese explanations

**Phases 2-10** - **TEMPLATES READY**
- ✅ 48 notebooks with structure
- ✅ Topic outlines
- ✅ Ready for content expansion

---

## 🎯 How to Contribute

There are several ways to contribute:

### 1. Expand Template Notebooks (Phases 2-10)
The easiest way! All notebooks have structure - just add content.

### 2. Improve Existing Content
Enhance Phase 1 notebooks with more examples or exercises.

### 3. Add Resources
Create cheat sheets, templates, or additional materials.

### 4. Fix Issues
Report bugs, fix typos, or improve documentation.

### 5. Translate Content
Help translate to other languages.

---

## 📝 Expanding Template Notebooks

All Phase 2-10 notebooks have this basic structure:

```json
{
  "cells": [
    {"cell_type": "markdown", "source": ["# Title\n## Topics\n- Topic 1\n- Topic 2"]},
    {"cell_type": "markdown", "source": ["## Introduction"]},
    {"cell_type": "code", "source": ["# Example code"]},
    {"cell_type": "markdown", "source": ["## Exercises"]},
    {"cell_type": "code", "source": ["# Your code here"]},
    {"cell_type": "markdown", "source": ["## Summary"]}
  ]
}
```

### Step-by-Step: Expanding a Template

**Example: Expanding `02-oop-and-modules/03-magic-methods.ipynb`**

#### Step 1: Open the Notebook
```bash
cd lean-python
source .venv/bin/activate
jupyter notebook
# Navigate to 02-oop-and-modules/03-magic-methods.ipynb
```

#### Step 2: Review Current Structure
The template already has:
- Title and topics
- Basic introduction
- Placeholder code
- Exercise section
- Summary

#### Step 3: Add Detailed Content

**Cell 1: Keep Title, Expand Topics**
```markdown
# 📘 Magic Methods (Dunder Methods)

## Mục Tiêu
- ✅ Hiểu magic methods là gì
- ✅ Sử dụng __str__ và __repr__
- ✅ Implement __len__, __getitem__
- ✅ Operator overloading (+, -, *, ==, etc.)
- ✅ Context managers (__enter__, __exit__)

**Thời lượng:** 2-3 giờ | **Cấp độ:** Intermediate
```

**Cell 2: Add Theory Section**
```markdown
## 1. Magic Methods Là Gì?

Magic methods (dunder methods) là các methods đặc biệt trong Python được bao quanh bởi double underscores (__).

Chúng cho phép classes của bạn tương tác với Python's built-in operations.

**Ví dụ:**
- `__init__` - Constructor
- `__str__` - String representation
- `__len__` - len() function
- `__add__` - + operator
```

**Cell 3: Add Code Example**
```python
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        """Human-readable string."""
        return f"{self.title} by {self.author}"

    def __repr__(self):
        """Developer-friendly representation."""
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __len__(self):
        """Return number of pages."""
        return self.pages

# Test
book = Book("Python Basics", "Alice", 300)
print(str(book))     # Calls __str__
print(repr(book))    # Calls __repr__
print(len(book))     # Calls __len__
```

**Cell 4: Add More Sections**
Continue adding:
- More magic methods (__eq__, __lt__, __add__, etc.)
- Operator overloading examples
- Context managers
- Best practices

**Cell 5: Add Exercises**
```markdown
## 🎯 Exercise 1: Vector Class

Tạo class `Vector2D` với:
- Attributes: x, y
- Magic methods: __str__, __add__, __sub__, __mul__
- Implement vector addition and scalar multiplication

```python
# Your code here

# Test cases:
v1 = Vector2D(1, 2)
v2 = Vector2D(3, 4)
print(v1 + v2)      # Vector2D(4, 6)
print(v1 * 2)       # Vector2D(2, 4)
```
```

**Cell 6: Add Solutions**
```markdown
## 📚 Solutions

<details>
<summary>Click to see solution</summary>

```python
class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Vector2D({self.x}, {self.y})"

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector2D(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        return Vector2D(self.x * scalar, self.y * scalar)

# Test
v1 = Vector2D(1, 2)
v2 = Vector2D(3, 4)
print(v1 + v2)  # Vector2D(4, 6)
```
```
</details>
```

**Cell 7: Update Summary**
```markdown
## 📖 Tổng Kết

✅ Magic methods customize class behavior
✅ __str__ for user-friendly output
✅ __repr__ for developer representation
✅ __len__, __getitem__ for built-in functions
✅ Operator overloading with __add__, __sub__, etc.
✅ Context managers with __enter__/__exit__

### 🎯 Next Steps
- **Next:** `04-file-handling.ipynb`
- **Practice:** Implement more magic methods
- **Read:** [Python Data Model](https://docs.python.org/3/reference/datamodel.html)
```

#### Step 4: Test Everything
- Run all cells (Cell → Run All)
- Check for errors
- Verify outputs look correct
- Test on different Python versions if possible

#### Step 5: Save and Commit
```bash
# Save notebook in Jupyter (Ctrl+S)

# Git workflow
git add 02-oop-and-modules/03-magic-methods.ipynb
git commit -m "Expand: magic methods notebook with detailed examples"
git push
```

---

## 📚 Content Guidelines

### Language & Style

**Vietnamese for Explanations:**
```markdown
## Magic Methods

Magic methods là các methods đặc biệt cho phép bạn customize cách class của bạn hoạt động với Python's built-in operations.
```

**English for Code:**
```python
class BankAccount:
    """Represents a bank account."""

    def __init__(self, owner, balance=0):
        """Initialize account with owner and optional balance."""
        self.owner = owner
        self.balance = balance
```

**Vietnamese for Comments:**
```python
# Kiểm tra số dư trước khi rút tiền
if amount > self.balance:
    raise ValueError("Số dư không đủ")
```

### Code Quality Standards

#### ✅ GOOD Examples

```python
def calculate_total_price(items, tax_rate=0.1):
    """
    Tính tổng giá sau thuế.

    Args:
        items (list): Danh sách items với price
        tax_rate (float): Tax rate (default 10%)

    Returns:
        float: Total price including tax

    Examples:
        >>> calculate_total_price([10, 20, 30])
        66.0
    """
    subtotal = sum(items)
    tax = subtotal * tax_rate
    return subtotal + tax

# Test với example rõ ràng
items = [10.00, 20.00, 30.00]
total = calculate_total_price(items)
print(f"Subtotal: ${sum(items):.2f}")
print(f"Tax (10%): ${sum(items) * 0.1:.2f}")
print(f"Total: ${total:.2f}")
```

#### ❌ BAD Examples

```python
# Bad: Không comments, unclear names
def calc(x, y):
    return x + x * y

# Bad: Không explanation
result = calc(100, 0.1)
print(result)  # What is this?
```

### Exercise Design

**Good Exercise Structure:**

```markdown
### Exercise 3: Shopping Cart

Tạo class `ShoppingCart` để quản lý giỏ hàng.

**Requirements:**
1. Add items with name and price
2. Remove items by name
3. Calculate total with optional discount
4. Display cart contents

**Starter Code:**
```python
class ShoppingCart:
    def __init__(self):
        # Your code here
        pass

    def add_item(self, name, price):
        # Your code here
        pass

    def get_total(self, discount=0):
        # Your code here
        pass

# Test your implementation
cart = ShoppingCart()
cart.add_item("Book", 15.99)
cart.add_item("Pen", 2.50)
print(cart.get_total())  # Expected: 18.49
print(cart.get_total(discount=0.1))  # Expected: 16.64
```

**Hints:**
- Use a list or dict to store items
- Consider edge cases (negative prices, empty cart)
- Format prices to 2 decimal places
```

---

## 🎨 Formatting Best Practices

### Markdown Structure

```markdown
# 📘 Main Title (H1) - Only once at top

## Major Section (H2) - For main topics
Content here...

### Subsection (H3) - For sub-topics
More specific content...

#### Detail (H4) - For fine details (use sparingly)
```

### Using Emojis Effectively

**Good Usage:**
- 📘 Chapter/main titles
- ✅ Checkmarks for completed items
- ⭐ Important highlights
- 🎯 Exercises
- 💡 Tips
- ⚠️ Warnings
- 📖 Summaries

**Avoid Overuse:**
```markdown
❌ Every 🎉 single 💻 sentence 🚀 doesn't 🔥 need 👍 emojis! 😱

✅ Use emojis sparingly for visual breaks and emphasis.
```

### Code Cell Best Practices

```python
# ✅ GOOD: Clear structure

# 1. Import at top
import math
from datetime import datetime

# 2. Define constants
MAX_RETRIES = 3
DEFAULT_TIMEOUT = 30

# 3. Define functions
def fetch_data(url, timeout=DEFAULT_TIMEOUT):
    """Fetch data from URL with timeout."""
    # Implementation here
    pass

# 4. Main execution
if __name__ == "__main__":
    # Test code
    result = fetch_data("https://api.example.com")
    print(f"Result: {result}")
```

```python
# ❌ BAD: Mixed everything

result=fetch("https://api.com")  # What does this do?
print(result)  # No context
import random  # Import in middle
x=5  # What is x?
```

---

## 🔧 Development Workflow

### 1. Setup Development Environment

```bash
# Navigate to project
cd lean-python

# Ensure virtual environment is activated
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\activate  # Windows

# Install dev dependencies (if not already)
uv pip install -e ".[dev]"

# Launch Jupyter
jupyter notebook
```

### 2. Choose What to Work On

**Priority Order:**
1. **Expand Phase 2** (OOP) - Next logical step after Phase 1
2. **Expand Phase 3** (Advanced Python) - Build on OOP
3. **Expand Phase 4** (Web Fundamentals) - Prepare for frameworks
4. **Expand Phases 5-8** (Frameworks) - Core web development
5. **Expand Phase 9** (Testing/Deployment) - Production skills

**OR:** Pick any topic you're passionate about!

### 3. Content Creation Process

1. **Research** (30 min - 1 hour)
   - Read official documentation
   - Review existing tutorials
   - Check roadmap.sh for topics
   - Note best practices

2. **Outline** (15-30 min)
   - List main concepts
   - Plan code examples
   - Design 3-5 exercises
   - Plan mini challenge

3. **Write Content** (2-4 hours)
   - Theory sections with Vietnamese
   - Code examples with comments
   - Progressive difficulty
   - Real-world applications

4. **Create Exercises** (1-2 hours)
   - 3-5 exercises per notebook
   - Varying difficulty
   - Clear requirements
   - Starter code provided

5. **Write Solutions** (30 min - 1 hour)
   - Complete solutions
   - Multiple approaches if applicable
   - Explanations for complex parts

6. **Test Everything** (30 min)
   - Run all cells
   - Verify outputs
   - Check for errors
   - Test solutions

7. **Polish** (30 min)
   - Fix typos
   - Improve explanations
   - Add emojis/formatting
   - Ensure consistency

### 4. Quality Checklist

Before considering a notebook complete:

- [ ] All cells run without errors
- [ ] Vietnamese explanations are clear
- [ ] Code has proper comments
- [ ] At least 3 exercises included
- [ ] Solutions provided (in collapsible section)
- [ ] Real-world examples included
- [ ] Summary section complete
- [ ] Links to next notebook
- [ ] References to documentation
- [ ] Consistent formatting
- [ ] No typos or grammar errors

### 5. Git Workflow

```bash
# Check what changed
git status

# Review changes
git diff

# Stage specific file
git add 02-oop-and-modules/03-magic-methods.ipynb

# Or stage all changes
git add .

# Commit with descriptive message
git commit -m "feat: expand magic methods notebook with examples and exercises"

# Push to repository
git push origin main

# Or if working on branch
git push origin feature/expand-phase2
```

**Commit Message Format:**
```
feat: add new feature
fix: bug fix
docs: documentation changes
style: formatting changes
refactor: code restructuring
test: adding tests
chore: maintenance tasks
```

---

## 📖 Resources for Content Creation

### Official Documentation
- [Python Tutorial](https://docs.python.org/3/tutorial/)
- [Python Language Reference](https://docs.python.org/3/reference/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Django Documentation](https://docs.djangoproject.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)

### Learning Resources
- [Real Python](https://realpython.com/) - High-quality tutorials
- [roadmap.sh/python](https://roadmap.sh/python) - Learning roadmap
- [Python for Everybody](https://www.py4e.com/)
- [Automate the Boring Stuff](https://automatetheboringstuff.com/)
- [Full Stack Python](https://www.fullstackpython.com/)

### Code Examples & Inspiration
- [Python Standard Library](https://docs.python.org/3/library/)
- [Awesome Python](https://github.com/vinta/awesome-python)
- [Python Patterns](https://python-patterns.guide/)
- [The Hitchhiker's Guide to Python](https://docs.python-guide.org/)

### Vietnamese Resources
- [Học Python Cơ Bản](https://www.python.org/)
- Python tutorials on Vietnamese tech blogs
- Vietnamese programming forums

---

## 💡 Tips for Great Content

### 1. Start with Why
```markdown
## Why Learn Magic Methods?

Magic methods cho phép bạn tạo classes hoạt động giống built-in types của Python. Điều này giúp code của bạn:

- ✅ Intuitive và dễ sử dụng
- ✅ Tích hợp tốt với Python ecosystem
- ✅ Pythonic và professional
```

### 2. Show, Don't Just Tell
```python
# ❌ Just telling
# Magic methods let you customize operators

# ✅ Show with example
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        """Add two money amounts."""
        return Money(self.amount + other.amount)

    def __str__(self):
        return f"${self.amount:.2f}"

# Now you can use + operator naturally!
wallet = Money(20) + Money(30)
print(wallet)  # $50.00 - Looks just like built-in types!
```

### 3. Relate to Real World
```markdown
## Real-World Use Case: E-commerce

Trong một ứng dụng e-commerce, bạn có thể dùng magic methods để:

- `__add__`: Cộng items vào cart
- `__len__`: Đếm số items trong cart
- `__str__`: Display cart summary
- `__getitem__`: Access items by index
```

### 4. Progressive Difficulty
```python
# Example 1: Simple (Beginner)
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# Example 2: Intermediate
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

# Example 3: Advanced
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if isinstance(other, Point):
            return Point(self.x + other.x, self.y + other.y)
        elif isinstance(other, (int, float)):
            return Point(self.x + other, self.y + other)
        return NotImplemented
```

### 5. Include Common Pitfalls

```markdown
## ⚠️ Common Mistakes

### Mistake 1: Forgetting to Return self
```python
# ❌ Wrong
class Builder:
    def set_name(self, name):
        self.name = name
        # Forgot to return self!

# Can't chain methods
builder = Builder()
builder.set_name("Alice").set_age(25)  # Error!

# ✅ Correct
class Builder:
    def set_name(self, name):
        self.name = name
        return self  # Return self for chaining

builder = Builder().set_name("Alice").set_age(25)  # Works!
```
```

---

## 🎯 Quick Start for Contributors

### Expanding One Notebook (30 min - 2 hours)

```bash
# 1. Open notebook
jupyter notebook
# Navigate to any Phase 2-10 notebook

# 2. Add content following Phase 1 style
# - Theory with Vietnamese
# - Code with comments
# - 3-5 exercises
# - Solutions

# 3. Test all cells

# 4. Save and commit
git add <notebook-file>
git commit -m "expand: <notebook-name> with examples"
git push
```

### Creating a Cheat Sheet (1-2 hours)

```bash
# 1. Create new markdown file
cd resources/cheatsheets
touch python-oop-cheatsheet-vi.md

# 2. Follow format from python-basics-cheatsheet-vi.md

# 3. Include:
# - Quick reference tables
# - Common patterns
# - Code snippets
# - Best practices

# 4. Commit
git add resources/cheatsheets/python-oop-cheatsheet-vi.md
git commit -m "docs: add OOP cheat sheet in Vietnamese"
git push
```

---

## 🤝 Community Guidelines

### Be Respectful
- Constructive feedback only
- Help others learn
- Share knowledge freely

### Quality Over Quantity
- One well-written notebook > Five rushed ones
- Take time to test and polish
- Accuracy is critical

### Ask for Help
- Not sure about something? Ask!
- Discuss ideas before implementing
- Review each other's work

---

## 📞 Need Help?

- **Questions:** Create an issue with "question" label
- **Bugs:** Create an issue with "bug" label
- **Ideas:** Create an issue with "enhancement" label
- **Examples:** Check Phase 1 notebooks for reference

---

## 🎉 Thank You!

Your contributions help thousands of Vietnamese learners master Python web development!

**Popular tasks to start:**
1. Expand any Phase 2 notebook (OOP)
2. Add more exercises to Phase 1
3. Create additional cheat sheets
4. Translate English resources to Vietnamese
5. Add real-world project examples

**Let's build something amazing together! 🚀**

---

*Last updated: 2025-11-07*
*Contributors welcome!*

# Phase 1: Python Basics

**Thời lượng:** 2 tuần | **Cấp độ:** Beginner-friendly | **Notebooks:** 6

## 📋 Mục Tiêu

Giai đoạn này giúp bạn nắm vững nền tảng Python. Vì bạn đã có kinh nghiệm lập trình với ngôn ngữ khác, chúng ta sẽ đi nhanh qua các khái niệm cơ bản và tập trung vào những điểm khác biệt của Python.

## 📚 Danh Sách Notebooks

### 1. [Syntax & Data Types](01-syntax-datatypes.ipynb)
**Thời lượng:** 2-3 giờ

Học về:
- Python syntax và indentation
- Variables và naming conventions (PEP 8)
- Data types: int, float, string, bool, None
- Type conversion
- Operators (arithmetic, comparison, logical)
- Input/Output với print() và input()
- F-strings

**Mini Project:** CLI Calculator

---

### 2. [Control Flow](02-control-flow.ipynb)
**Thời lượng:** 2-3 giờ

Học về:
- If/elif/else statements
- Logical operators (and, or, not)
- For loops và range()
- While loops
- Break, continue, pass
- Nested loops
- Match-case (Python 3.10+)

**Mini Project:** Number Guessing Game

---

### 3. Data Structures *(Coming soon)*
**Thời lượng:** 3-4 giờ

Học về:
- Lists và list methods
- Tuples
- Dictionaries
- Sets
- List slicing và indexing
- Nested data structures

**Mini Project:** Contact Book

---

### 4. Functions *(Coming soon)*
**Thời lượng:** 3-4 giờ

Học về:
- Defining functions
- Parameters và arguments
- Return values
- *args và **kwargs
- Lambda functions
- Scope và namespaces

**Mini Project:** Calculator Module

---

### 5. Comprehensions *(Coming soon)*
**Thời lượng:** 2 giờ

Học về:
- List comprehensions
- Dict comprehensions
- Set comprehensions
- Generator expressions

**Mini Project:** Data Filtering Tool

---

### 6. Modules & Packages *(Coming soon)*
**Thời lượng:** 2-3 giờ

Học về:
- Importing modules
- Standard library overview
- Creating custom modules
- Package management với uv
- Virtual environments

**Mini Project:** Custom Utility Package

---

## 🎯 Lộ Trình Học 2 Tuần

### Tuần 1: Fundamentals
- **Ngày 1-2:** Notebook 1 - Syntax & Data Types
- **Ngày 3-4:** Notebook 2 - Control Flow
- **Ngày 5-6:** Notebook 3 - Data Structures
- **Ngày 7:** Review + Quiz + Mini projects

### Tuần 2: Advanced Basics
- **Ngày 8-10:** Notebook 4 - Functions
- **Ngày 11:** Notebook 5 - Comprehensions
- **Ngày 12-13:** Notebook 6 - Modules & Packages
- **Ngày 14:** Phase 1 Capstone Project

## 💡 Tips Học Tập

1. **Chạy mọi code cell** - Đừng chỉ đọc, hãy chạy và thử nghiệm
2. **Làm hết exercises** - Bài tập giúp củng cố kiến thức
3. **Thử modify code** - Thay đổi giá trị, xem điều gì xảy ra
4. **Debug by yourself** - Khi gặp lỗi, hãy thử tìm hiểu trước khi search
5. **Code mỗi ngày** - 1-2 giờ mỗi ngày hiệu quả hơn 10 giờ cuối tuần

## 🚀 Setup

### Bước 1: Activate Virtual Environment

```bash
# Từ thư mục gốc lean-python
source .venv/bin/activate  # macOS/Linux
# hoặc
.venv\Scripts\activate  # Windows
```

### Bước 2: Khởi Động Jupyter Notebook

```bash
# Khởi động Jupyter
jupyter notebook

# Browser sẽ mở tại http://localhost:8888
# Navigate vào thư mục 01-python-basics/
```

### Bước 3: Bắt Đầu Học

1. Mở `01-syntax-datatypes.ipynb`
2. Đọc kỹ lý thuyết
3. Chạy từng code cell (Shift + Enter)
4. Làm exercises
5. Làm mini project

## 📊 Progress Tracking

Đánh dấu khi hoàn thành:

- [ ] 01-syntax-datatypes.ipynb
  - [ ] Lý thuyết
  - [ ] Exercises
  - [ ] Mini project
- [ ] 02-control-flow.ipynb
  - [ ] Lý thuyết
  - [ ] Exercises
  - [ ] Mini project
- [ ] 03-data-structures.ipynb
- [ ] 04-functions.ipynb
- [ ] 05-comprehensions.ipynb
- [ ] 06-modules-packages.ipynb
- [ ] Phase 1 Capstone Project

## 🎓 Phase 1 Capstone Project

Sau khi hoàn thành tất cả notebooks, làm **CLI Todo List Application**:

### Requirements:
1. Thêm/xóa/sửa tasks
2. Đánh dấu task hoàn thành
3. Xem danh sách tasks
4. Lưu data vào file (JSON/CSV)
5. Search và filter tasks
6. Sử dụng functions để tổ chức code

### Example:
```
=== TODO LIST ===
1. [ ] Learn Python basics
2. [x] Setup environment
3. [ ] Build first project

Commands:
[a]dd [v]iew [d]elete [e]dit [c]omplete [q]uit
>
```

## 🔗 Tài Nguyên Bổ Sung

### Trong Repository
- `/resources/cheatsheets/python-basics-cheatsheet.md` - Quick reference
- `/resources/cheatsheets/python-syntax-vi.md` - Cheat sheet tiếng Việt

### External Resources
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Real Python - Beginners](https://realpython.com/tutorials/basics/)
- [Python Tutor](http://pythontutor.com/) - Visualize code execution

## ❓ Troubleshooting

### Jupyter kernel không chạy?
```bash
python -m ipykernel install --user --name=lean-python
```

### Import errors?
```bash
# Verify virtual environment
which python  # Should point to .venv

# Reinstall packages
uv pip install -e .
```

### Code cell không chạy?
- Kiểm tra kernel đã started chưa (góc trên phải)
- Restart kernel: Kernel > Restart

## 🎯 Đánh Giá Tự Thân

Sau Phase 1, bạn nên có thể:

✅ Viết Python code với syntax đúng
✅ Sử dụng tất cả data types cơ bản
✅ Viết if/else và loops tự tin
✅ Tạo và sử dụng functions
✅ Làm việc với lists, dicts, sets
✅ Import và sử dụng modules
✅ Đọc hiểu code Python của người khác
✅ Debug lỗi cơ bản

Nếu chưa tự tin với bất kỳ điểm nào, hãy review lại notebook tương ứng!

## 🔜 Next Phase

Sau khi hoàn thành Phase 1:
- **Phase 2:** Object-Oriented Programming & Code Organization
- Location: `/02-oop-and-modules/`

---

**Happy Learning! 🚀**

*Questions? Create an issue on GitHub!*

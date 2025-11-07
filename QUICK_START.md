# 🚀 Quick Start Guide

Chào mừng bạn đến với **Lean Python**! Hướng dẫn này giúp bạn bắt đầu trong 5 phút.

## ✅ Bước 1: Cài Đặt uv (Nếu Chưa Có)

### macOS/Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows (PowerShell)
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Verify Installation
```bash
uv --version
```

## ✅ Bước 2: Setup Project

```bash
# 1. Navigate to project directory
cd lean-python

# 2. Tạo virtual environment
uv venv

# 3. Activate virtual environment
source .venv/bin/activate  # macOS/Linux
# hoặc
.venv\Scripts\activate  # Windows

# 4. Cài đặt dependencies
uv pip install -e .
```

## ✅ Bước 3: Khởi Động Jupyter Notebook

```bash
# Start Jupyter Notebook
jupyter notebook

# Browser sẽ tự động mở tại http://localhost:8888
```

Nếu không tự động mở, copy link từ terminal và paste vào browser.

## ✅ Bước 4: Bắt Đầu Học!

1. Trong Jupyter, navigate vào `01-python-basics/`
2. Mở `01-syntax-datatypes.ipynb`
3. Đọc kỹ lý thuyết
4. Chạy từng code cell bằng `Shift + Enter`
5. Làm exercises ở cuối notebook

## 📚 Cấu Trúc Project

```
lean-python/
├── 01-python-basics/          ← BẮT ĐẦU TỪ ĐÂY!
│   ├── 01-syntax-datatypes.ipynb
│   ├── 02-control-flow.ipynb
│   └── README.md
├── 02-oop-and-modules/
├── 03-advanced-python/
├── resources/
│   └── cheatsheets/
│       └── python-basics-cheatsheet-vi.md  ← Tham khảo nhanh
├── pyproject.toml
└── README.md                  ← Đọc để hiểu tổng quan
```

## 🎯 Lộ Trình Học

**Tuần 1-2:** Phase 1 - Python Basics (6 notebooks)
**Tuần 3:** Phase 2 - OOP & Modules
**Tuần 4-5:** Phase 3 - Advanced Python
**Tuần 6:** Phase 4 - Web Fundamentals
**Tuần 7-8:** Phase 5 - Flask Framework
**... và tiếp tục**

Chi tiết xem trong `README.md` chính.

## 💡 Tips

### Jupyter Shortcuts
- `Shift + Enter`: Chạy cell và chuyển sang cell tiếp theo
- `Ctrl + Enter`: Chạy cell nhưng giữ nguyên vị trí
- `A`: Thêm cell phía trên
- `B`: Thêm cell phía dưới
- `DD`: Xóa cell
- `M`: Chuyển sang Markdown cell
- `Y`: Chuyển sang Code cell

### Khi Gặp Lỗi
1. Đọc kỹ error message
2. Check syntax (indentation, dấu ngoặc, etc.)
3. Google error message (thường có câu trả lời trên Stack Overflow)
4. Tham khảo `resources/cheatsheets/`

## 🔧 Commands Hữu Ích

```bash
# Cài dependencies cho phase cụ thể
uv pip install -e ".[flask]"      # Phase 5
uv pip install -e ".[django]"     # Phase 7
uv pip install -e ".[fastapi]"    # Phase 8
uv pip install -e ".[dev]"        # Tất cả

# Chạy tests (sau này)
pytest

# Format code
black .

# Lint code
ruff check .

# Type checking
mypy .
```

## ❓ Troubleshooting

### Virtual Environment Không Active?
```bash
# Deactivate trước
deactivate

# Xóa và tạo lại
rm -rf .venv
uv venv
source .venv/bin/activate
uv pip install -e .
```

### Jupyter Không Tìm Thấy Kernel?
```bash
python -m ipykernel install --user --name=lean-python
```

### Import Errors?
```bash
# Verify bạn đang ở đúng virtual environment
which python  # macOS/Linux
where python  # Windows

# Should show path to .venv/bin/python
```

## 🎓 Học Hiệu Quả

1. **Code mỗi ngày** - 1-2 giờ consistent tốt hơn 10 giờ cuối tuần
2. **Làm hết exercises** - Không skip bài tập!
3. **Ghi chú** - Viết note những gì học được
4. **Thực hành** - Build mini projects sau mỗi phase
5. **Review** - Xem lại code cũ thường xuyên

## 📖 Tài Nguyên Bổ Sung

- **Cheat Sheet:** `resources/cheatsheets/python-basics-cheatsheet-vi.md`
- **README chính:** `README.md` (đọc kỹ!)
- **Python Docs:** https://docs.python.org/3/
- **Real Python:** https://realpython.com/
- **roadmap.sh:** https://roadmap.sh/python

## 🎯 Checklist Đầu Tiên

Hoàn thành trong 2-3 ngày đầu:

- [ ] ✅ Cài đặt uv
- [ ] ✅ Setup virtual environment
- [ ] ✅ Khởi động Jupyter Notebook
- [ ] ✅ Hoàn thành `01-syntax-datatypes.ipynb`
- [ ] ✅ Hoàn thành `02-control-flow.ipynb`
- [ ] ✅ Làm mini project đầu tiên

## 🚀 Ready to Start?

```bash
# One-liner để setup và start
cd lean-python && uv venv && source .venv/bin/activate && uv pip install -e . && jupyter notebook
```

---

**Bây giờ hãy bắt đầu với `01-python-basics/01-syntax-datatypes.ipynb`!**

**Happy Learning! 🎉**

*Questions? Check README.md or create an issue on GitHub.*

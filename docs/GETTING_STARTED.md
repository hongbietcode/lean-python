# Getting Started with Development Setup

Hướng dẫn thiết lập môi trường phát triển cho Lean Python project.

## Prerequisites

- Python 3.11 hoặc cao hơn
- Git
- uv (Python package manager)

## Cài đặt uv

### macOS/Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows

```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

## Setup Project

### 1. Clone repository

```bash
git clone https://github.com/huutri/lean-python.git
cd lean-python
```

### 2. Tạo virtual environment

```bash
uv venv
```

### 3. Kích hoạt virtual environment

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```powershell
.venv\Scripts\activate
```

### 4. Cài đặt dependencies

**Cài đặt cơ bản (để học):**
```bash
uv pip install -e .
```

**Cài đặt đầy đủ (để phát triển):**
```bash
uv pip install -e ".[dev]"
```

### 5. Setup pre-commit hooks (optional, cho contributors)

```bash
pre-commit install
```

## Sử dụng Jupyter Notebooks

### Khởi động Jupyter Notebook

```bash
jupyter notebook
```

### Hoặc sử dụng JupyterLab (giao diện hiện đại hơn)

```bash
jupyter lab
```

Trình duyệt sẽ tự động mở và bạn có thể navigate đến các notebooks trong các thư mục phase.

## Code Quality Tools

### Linting (kiểm tra code style)

```bash
ruff check .
```

### Auto-fix linting issues

```bash
ruff check . --fix
```

### Format code

```bash
black .
```

### Type checking

```bash
mypy .
```

## Running Tests

### Chạy tất cả tests

```bash
pytest
```

### Chạy với coverage report

```bash
pytest --cov
```

### Chạy tests cho một file cụ thể

```bash
pytest tests/test_examples/test_phase1_examples.py
```

### Validate notebooks

```bash
pytest --nbval-lax 01-python-basics/**/*.ipynb
```

## Development Workflow

### 1. Tạo branch mới

```bash
git checkout -b feature/your-feature-name
```

### 2. Thực hiện thay đổi

- Edit notebooks hoặc code
- Chạy tests để đảm bảo không break
- Format và lint code

### 3. Commit changes

```bash
git add .
git commit -m "feat: your descriptive commit message"
```

Pre-commit hooks sẽ tự động chạy và format code.

### 4. Push và tạo Pull Request

```bash
git push origin feature/your-feature-name
```

## Project Structure

```
lean-python/
├── 01-python-basics/          # Phase 1: Python cơ bản (Complete)
├── 02-oop-and-modules/        # Phase 2: OOP (Template)
├── 03-advanced-python/        # Phase 3: Advanced concepts (Template)
├── 04-web-fundamentals/       # Phase 4: Web basics (Template)
├── 05-flask-framework/        # Phase 5: Flask (Template)
├── 06-database-and-sql/       # Phase 6: Databases (Template)
├── 07-django-framework/       # Phase 7: Django (Template)
├── 08-fastapi-framework/      # Phase 8: FastAPI (Template)
├── 09-testing-deployment/     # Phase 9: Testing & Deployment (Template)
├── 10-capstone-project/       # Phase 10: Capstone (Template)
├── resources/                  # Cheat sheets, templates, etc.
├── tests/                      # Test examples
├── docs/                       # Documentation
└── plans/                      # Project plans and reports
```

## Troubleshooting

### Issue: `uv` command not found

**Solution:** Đảm bảo uv đã được cài đặt đúng và PATH được cập nhật. Restart terminal sau khi cài đặt.

### Issue: Jupyter không khởi động

**Solution:**
```bash
uv pip install jupyter notebook jupyterlab --force-reinstall
```

### Issue: Pre-commit hooks fail

**Solution:**
```bash
pre-commit run --all-files
```

Sửa các issues được báo cáo và commit lại.

### Issue: Tests fail

**Solution:** Kiểm tra:
1. Tất cả dependencies đã được cài đặt chưa
2. Virtual environment đã được kích hoạt chưa
3. Code có syntax errors không

## Getting Help

- **Documentation**: Xem thư mục `docs/`
- **Issues**: [GitHub Issues](https://github.com/huutri/lean-python/issues)
- **Contributing**: Đọc `docs/CONTRIBUTING.md`

## Next Steps

1. ✅ Setup môi trường hoàn tất
2. 📚 Bắt đầu với Phase 1: `01-python-basics/README.md`
3. 💻 Mở Jupyter Notebook và bắt đầu học
4. ✍️ Làm exercises và mini challenges
5. 🚀 Tiến đến các phases tiếp theo

Chúc bạn học tốt! 🐍

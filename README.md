# 🐍 Lean Python - Lộ Trình Học Python Web Development

> Lộ trình học Python từ cơ bản đến nâng cao, tập trung vào **Web Development** với Flask, Django và FastAPI.
> Tất cả nội dung bằng **Tiếng Việt** với Jupyter Notebooks tương tác.

## 📋 Giới Thiệu

Khóa học này được thiết kế cho những người đã có kinh nghiệm lập trình với ngôn ngữ khác và muốn học Python để phát triển ứng dụng web. Với **10-20 giờ/tuần**, bạn có thể hoàn thành lộ trình trong **12-16 tuần**.

### Mục Tiêu Học Tập

✅ Nắm vững Python từ cơ bản đến nâng cao
✅ Hiểu sâu về lập trình hướng đối tượng (OOP)
✅ Làm chủ 3 framework web phổ biến: Flask, Django, FastAPI
✅ Thiết kế và xây dựng RESTful APIs
✅ Làm việc với Database (SQL, ORM)
✅ Testing, deployment và best practices
✅ Xây dựng dự án web thực tế

## 🗂️ Cấu Trúc Khóa Học

| Phase | Chủ Đề | Thời Lượng | Notebooks |
|-------|---------|-----------|-----------|
| **01** | [Python Basics](#phase-1-python-basics) | 2 tuần | 6 notebooks |
| **02** | [OOP & Modules](#phase-2-oop--modules) | 1 tuần | 5 notebooks |
| **03** | [Advanced Python](#phase-3-advanced-python) | 2 tuần | 5 notebooks |
| **04** | [Web Fundamentals](#phase-4-web-fundamentals) | 1 tuần | 5 notebooks |
| **05** | [Flask Framework](#phase-5-flask-framework) | 2 tuần | 7 notebooks |
| **06** | [Database & SQL](#phase-6-database--sql) | 1 tuần | 5 notebooks |
| **07** | [Django Framework](#phase-7-django-framework) | 2 tuần | 8 notebooks |
| **08** | [FastAPI Modern](#phase-8-fastapi-modern) | 1 tuần | 6 notebooks |
| **09** | [Testing & Deployment](#phase-9-testing--deployment) | 2 tuần | 7 notebooks |
| **10** | [Capstone Project](#phase-10-capstone-project) | 2 tuần | 1 project |

**Tổng cộng:** 12-16 tuần | 55+ Jupyter Notebooks | 10 Projects

## 🚀 Setup & Cài Đặt

### Yêu Cầu Hệ Thống

- Python 3.11 trở lên
- [uv](https://github.com/astral-sh/uv) - Package manager hiện đại cho Python
- Git (để clone repository)
- VS Code hoặc editor yêu thích (khuyến nghị VS Code với extension Python)

### Bước 1: Cài Đặt uv

**macOS/Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Hoặc cài qua Homebrew (macOS):
```bash
brew install uv
```

### Bước 2: Setup Project

```bash
# Clone hoặc navigate đến thư mục project
cd lean-python

# Tạo virtual environment với uv
uv venv

# Activate virtual environment
# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Cài đặt dependencies cơ bản
uv pip install -e .

# Hoặc cài tất cả dependencies cho development
uv pip install -e ".[dev]"
```

### Bước 3: Chạy Jupyter Notebook

```bash
# Khởi động Jupyter Notebook
jupyter notebook

# Hoặc sử dụng Jupyter Lab (giao diện hiện đại hơn)
jupyter lab
```

Browser sẽ tự động mở tại `http://localhost:8888`

### Bước 4: Cài Dependencies Theo Phase

Khi bạn tiến đến các phase khác nhau, cài thêm dependencies tương ứng:

```bash
# Phase 4: Web Fundamentals
uv pip install -e ".[web-basics]"

# Phase 5: Flask
uv pip install -e ".[flask]"

# Phase 6: Database
uv pip install -e ".[database]"

# Phase 7: Django
uv pip install -e ".[django]"

# Phase 8: FastAPI
uv pip install -e ".[fastapi]"

# Phase 9: Testing
uv pip install -e ".[testing,deployment]"
```

## 📚 Chi Tiết Từng Phase

### Phase 1: Python Basics
**Thời lượng:** 2 tuần | **Mức độ:** Beginner-friendly

Học nhanh các khái niệm cơ bản Python (vì bạn đã có kinh nghiệm lập trình):

- `01-syntax-datatypes.ipynb` - Syntax, Variables, Data Types
- `02-control-flow.ipynb` - If/Else, Loops, Logic
- `03-data-structures.ipynb` - Lists, Dicts, Sets, Tuples
- `04-functions.ipynb` - Functions, Lambda, Scope
- `05-comprehensions.ipynb` - List/Dict/Set Comprehensions
- `06-modules-packages.ipynb` - Import, Packages, Virtual Env

**📝 Mini Project:** CLI Tool (Todo List hoặc Calculator)

---

### Phase 2: OOP & Modules
**Thời lượng:** 1 tuần | **Mức độ:** Intermediate

Lập trình hướng đối tượng và tổ chức code:

- `01-classes-objects.ipynb` - Classes, Instances, Methods
- `02-inheritance-polymorphism.ipynb` - Inheritance, Super()
- `03-magic-methods.ipynb` - `__str__`, `__repr__`, etc.
- `04-file-handling.ipynb` - File I/O, Context Managers
- `05-exceptions.ipynb` - Try/Except, Custom Exceptions

**📝 Mini Project:** OOP-based Inventory System

---

### Phase 3: Advanced Python
**Thời lượng:** 2 tuần | **Mức độ:** Advanced

Các tính năng nâng cao của Python:

- `01-decorators.ipynb` - Function & Class Decorators
- `02-generators-iterators.ipynb` - Yield, Itertools
- `03-context-managers.ipynb` - With Statement
- `04-type-hints.ipynb` - Type Annotations, Mypy
- `05-concurrency-basics.ipynb` - Threading Basics

**📝 Mini Project:** Decorator-based Caching System

---

### Phase 4: Web Fundamentals
**Thời lượng:** 1 tuần | **Mức độ:** Beginner

Hiểu về web và HTTP protocol:

- `01-http-protocol.ipynb` - HTTP Methods, Status Codes
- `02-rest-api-design.ipynb` - REST Principles
- `03-requests-library.ipynb` - Making HTTP Requests
- `04-json-handling.ipynb` - JSON Serialization
- `05-web-scraping-intro.ipynb` - BeautifulSoup

**📝 Mini Project:** API Consumer (Public API Integration)

---

### Phase 5: Flask Framework
**Thời lượng:** 2 tuần | **Mức độ:** Intermediate

Micro-framework linh hoạt cho web apps:

- `01-flask-basics.ipynb` - Routes, Views, Templates
- `02-jinja2-templates.ipynb` - Template Engine
- `03-forms-validation.ipynb` - WTForms
- `04-flask-sqlalchemy.ipynb` - Database Integration
- `05-blueprints-structure.ipynb` - App Organization
- `06-auth-sessions.ipynb` - User Authentication
- `07-rest-api-flask.ipynb` - Building RESTful APIs

**🎯 Project:** Blog Application with Authentication

---

### Phase 6: Database & SQL
**Thời lượng:** 1 tuần | **Mức độ:** Intermediate

Làm việc với database:

- `01-sql-basics.ipynb` - SELECT, INSERT, UPDATE, DELETE
- `02-sql-joins.ipynb` - INNER/LEFT/RIGHT JOIN
- `03-sqlalchemy-orm.ipynb` - ORM Concepts
- `04-migrations.ipynb` - Alembic Migrations
- `05-query-optimization.ipynb` - Indexes, Performance

**📝 Mini Project:** Database-backed REST API

---

### Phase 7: Django Framework
**Thời lượng:** 2 tuần | **Mức độ:** Intermediate-Advanced

Full-featured framework cho production apps:

- `01-django-setup.ipynb` - Project Structure
- `02-models-migrations.ipynb` - Django ORM
- `03-views-urls.ipynb` - Function & Class-based Views
- `04-templates-static.ipynb` - Template System
- `05-django-forms.ipynb` - ModelForms, Validation
- `06-django-admin.ipynb` - Admin Interface
- `07-django-rest-framework.ipynb` - DRF Basics
- `08-authentication.ipynb` - Django Auth System

**🎯 Project:** E-commerce Backend with Admin Panel

---

### Phase 8: FastAPI Modern
**Thời lượng:** 1 tuần | **Mức độ:** Advanced

Modern async framework:

- `01-fastapi-basics.ipynb` - Routes, Params
- `02-pydantic-validation.ipynb` - Request/Response Models
- `03-async-await.ipynb` - Async Endpoints
- `04-database-integration.ipynb` - SQLAlchemy Async
- `05-fastapi-auth.ipynb` - JWT Authentication
- `06-background-tasks.ipynb` - Celery Basics

**🎯 Project:** Modern REST API with Async Operations

---

### Phase 9: Testing & Deployment
**Thời lượng:** 2 tuần | **Mức độ:** Advanced

Production-ready development:

- `01-pytest-basics.ipynb` - Unit Testing
- `02-test-coverage.ipynb` - Coverage, Fixtures
- `03-api-testing.ipynb` - Testing Endpoints
- `04-docker-basics.ipynb` - Containerization
- `05-docker-compose.ipynb` - Multi-container Apps
- `06-ci-cd-github.ipynb` - GitHub Actions
- `07-deployment.ipynb` - Deploy to Cloud

**📝 Mini Project:** Fully Tested & Deployed API

---

### Phase 10: Capstone Project
**Thời lượng:** 2 tuần | **Mức độ:** Expert

Chọn 1 dự án để showcase skills của bạn:

1. **Full-stack Task Management App** (Django + HTMX)
2. **Microservices Blog Platform** (FastAPI + Redis + PostgreSQL)
3. **Real-time Chat Application** (FastAPI + WebSockets)
4. **RESTful SaaS API** (Multi-tenant Architecture)

## 🛠️ Tools & Technologies

| Category | Tools |
|----------|-------|
| **Language** | Python 3.11+ |
| **Package Manager** | uv |
| **Notebooks** | Jupyter, JupyterLab |
| **Web Frameworks** | Flask, Django, FastAPI |
| **Database** | SQLite, PostgreSQL, SQLAlchemy |
| **Testing** | pytest, pytest-cov |
| **Code Quality** | black, ruff, mypy |
| **Deployment** | Docker, GitHub Actions |
| **Others** | Git, VS Code |

## 📖 Tài Nguyên Bổ Sung

### Trong Repository

- `resources/cheatsheets/` - Cheat sheets tiếng Việt cho mỗi topic
- `resources/templates/` - Code templates & boilerplates
- Mỗi notebook có exercises & solutions

### Tài Liệu Tham Khảo

- [Python Official Docs](https://docs.python.org/3/) - Documentation chính thức
- [Real Python](https://realpython.com/) - Tutorials chất lượng cao
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Django Documentation](https://docs.djangoproject.com/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [roadmap.sh/python](https://roadmap.sh/python) - Python Developer Roadmap

## 💡 Tips Học Tập

1. **Thực hành mỗi ngày** - Code consistency > intensity
2. **Làm hết exercises** - Đừng skip bài tập trong notebooks
3. **Build mini projects** - Áp dụng ngay kiến thức vừa học
4. **Đọc code của người khác** - GitHub, Stack Overflow
5. **Debug by yourself** - Đừng vội search, hãy thử debug trước
6. **Tham gia cộng đồng** - Discord, Reddit r/learnpython
7. **Commit thường xuyên** - Git là skill quan trọng

## 🎯 Lộ Trình Học Đề Xuất

### Intensive Track (15 giờ/tuần)
```
Tuần 1-2:   Phase 1 - Python Basics
Tuần 3:     Phase 2 - OOP & Modules
Tuần 4-5:   Phase 3 - Advanced Python
Tuần 6:     Phase 4 - Web Fundamentals
Tuần 7-8:   Phase 5 - Flask Framework
Tuần 9:     Phase 6 - Database & SQL
Tuần 10-11: Phase 7 - Django Framework
Tuần 12:    Phase 8 - FastAPI Modern
Tuần 13-14: Phase 9 - Testing & Deployment
Tuần 15-16: Phase 10 - Capstone Project
```

### Cấu trúc mỗi tuần (15h)
- **Thứ 2-5:** 2h lý thuyết + 1h thực hành mỗi ngày (12h)
- **Thứ 6:** Review + Quiz (2h)
- **Cuối tuần:** Mini project (3h)

## 🐛 Troubleshooting

### uv không hoạt động?
```bash
# Kiểm tra version
uv --version

# Reinstall
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Jupyter không khởi động?
```bash
# Cài lại jupyter
uv pip install --force-reinstall jupyter

# Check kernel
python -m ipykernel install --user
```

### Import errors?
```bash
# Verify bạn đang ở đúng virtual environment
which python  # macOS/Linux
where python  # Windows

# Reinstall dependencies
uv pip install -e ".[dev]"
```

## 🤝 Đóng Góp

Dự án này là open-source và chào đón mọi đóng góp:

- 🐛 Báo lỗi qua [Issues](../../issues)
- 💡 Đề xuất tính năng mới
- 📝 Cải thiện documentation
- 🌐 Dịch thêm tài liệu

## 📝 License

MIT License - Tự do sử dụng cho mục đích học tập

## 📬 Liên Hệ

Nếu có câu hỏi hoặc cần hỗ trợ, hãy tạo issue trên GitHub.

---

**Happy Learning! 🚀**

*"The best way to learn programming is by doing. Let's code!"*

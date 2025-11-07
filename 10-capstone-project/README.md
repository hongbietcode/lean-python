# Phase 10: Capstone Project

**Thời lượng:** 2 tuần | **Cấp độ:** Advanced

## 🎯 Mục Tiêu

Xây dựng một ứng dụng web hoàn chỉnh, áp dụng TẤT CẢ kiến thức đã học từ Phase 1-9.

## 📋 Project Options

Chọn một trong các projects sau:

### 1. Full-Stack Blog Platform (Django)
**Tech Stack:** Django, PostgreSQL, Bootstrap, Docker

**Features:**
- User authentication & profiles
- Create/edit/delete posts
- Comments & likes
- Categories & tags
- Search functionality
- Admin panel
- RESTful API
- Responsive design

### 2. Task Management API (FastAPI)
**Tech Stack:** FastAPI, SQLAlchemy, PostgreSQL, Redis, Docker

**Features:**
- JWT authentication
- CRUD operations for tasks
- Task categories & priorities
- Due dates & reminders
- User collaboration
- Real-time updates
- API documentation (Swagger)
- Background jobs (Celery)

### 3. E-commerce Backend (Flask)
**Tech Stack:** Flask, SQLAlchemy, PostgreSQL, Stripe, Docker

**Features:**
- Product catalog
- Shopping cart
- Order management
- Payment integration
- User authentication
- Admin dashboard
- Email notifications
- API endpoints

### 4. Real-Time Chat Application (FastAPI + WebSockets)
**Tech Stack:** FastAPI, WebSockets, Redis, PostgreSQL, Docker

**Features:**
- User registration/login
- One-on-one chat
- Group chats
- Real-time messaging
- Message history
- Online status
- Typing indicators
- File sharing

## 📐 Project Requirements

### Must Have:
1. ✅ **Authentication** - User registration, login, logout
2. ✅ **Database** - PostgreSQL with proper schema
3. ✅ **RESTful API** - Well-designed endpoints
4. ✅ **Tests** - Unit & integration tests (>80% coverage)
5. ✅ **Docker** - Containerized application
6. ✅ **CI/CD** - GitHub Actions pipeline
7. ✅ **Documentation** - README, API docs
8. ✅ **Error Handling** - Proper exception handling
9. ✅ **Security** - HTTPS, CORS, SQL injection prevention
10. ✅ **Deployment** - Deployed to cloud (Heroku/Railway/Render)

### Nice to Have:
- Rate limiting
- Caching (Redis)
- Background tasks
- Email notifications
- File uploads
- Search functionality
- Pagination
- Logging & monitoring

## 📅 Timeline (2 Weeks)

### Week 1: Core Development
**Days 1-2:** Planning & Setup
- Choose project
- Design database schema
- Create wireframes
- Setup project structure
- Initialize Git repo

**Days 3-5:** Backend Development
- Implement models
- Create API endpoints
- Authentication & authorization
- Database migrations
- Basic CRUD operations

**Days 6-7:** Testing & Refinement
- Write tests
- Fix bugs
- Optimize queries
- Add error handling

### Week 2: Deployment & Polish
**Days 8-9:** Frontend/Integration
- Connect frontend (if applicable)
- API integration
- User interface
- Form validation

**Days 10-11:** Docker & CI/CD
- Create Dockerfile
- Docker Compose setup
- GitHub Actions workflow
- Automated testing

**Days 12-13:** Deployment
- Deploy to cloud
- Environment variables
- Database migration
- HTTPS setup
- Domain configuration

**Day 14:** Documentation & Presentation
- Complete README
- API documentation
- Code comments
- Project presentation
- Demo video (optional)

## 📝 Evaluation Criteria

Your project will be evaluated on:

1. **Functionality (30%)** - Does it work as expected?
2. **Code Quality (20%)** - Clean, readable, well-organized
3. **Testing (15%)** - Comprehensive test coverage
4. **Documentation (10%)** - Clear README & API docs
5. **Security (10%)** - Proper authentication, validation
6. **Deployment (10%)** - Successfully deployed
7. **Best Practices (5%)** - Following conventions

## 🚀 Getting Started

```bash
# 1. Create project directory
mkdir my-capstone-project
cd my-capstone-project

# 2. Initialize Git
git init
echo ".venv/" > .gitignore
echo "__pycache__/" >> .gitignore

# 3. Setup virtual environment
uv venv
source .venv/bin/activate

# 4. Choose framework
uv pip install flask  # or django, or fastapi

# 5. Start building!
```

## 📚 Resources

- Project templates in `resources/templates/`
- Refer to Phase 5-8 notebooks for framework specifics
- Check `CONTRIBUTING.md` for code standards

## 🎯 Success Checklist

Before submission, ensure:

- [ ] All features implemented
- [ ] Tests passing (>80% coverage)
- [ ] Documentation complete
- [ ] Dockerized
- [ ] CI/CD pipeline working
- [ ] Deployed to production
- [ ] Code reviewed & refactored
- [ ] Security best practices followed
- [ ] README with setup instructions
- [ ] Demo/screenshots included

## 🎉 Completion

Congratulations on completing the Lean Python course!

After finishing this capstone, you'll have:
- ✅ Full-stack Python web development skills
- ✅ Portfolio-ready project
- ✅ Production deployment experience
- ✅ Testing & CI/CD knowledge
- ✅ Confidence to build real applications

**Ready to build something amazing? Let's go! 🚀**

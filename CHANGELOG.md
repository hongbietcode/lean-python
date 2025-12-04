# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

#### Phase 4: Web Fundamentals - Complete Content (2024-12-05)
- **5 comprehensive notebooks** with web fundamentals content (292 KB, 8,686 lines)
- **01-http-protocol.ipynb** - HTTP methods, status codes, headers, URL structure
- **02-rest-api.ipynb** - REST principles, API design, versioning, best practices
- **03-requests.ipynb** - Python requests library, authentication, real API integration
- **04-json-handling.ipynb** - JSON parsing, serialization, custom encoding, error handling
- **05-web-scraping.ipynb** - BeautifulSoup, HTML parsing, ethical scraping practices
- **60+ progressive code examples** with real APIs and websites
- **30 practice exercises** with complete solutions
- **5 mini challenges** - HTTP Inspector, API Design, Multi-API Dashboard, JSON Transformer, News Scraper
- Real-world integrations: JSONPlaceholder, httpbin, ISS API, Random User API
- Vietnamese explanations with English code
- Production-ready content matching Phases 1-3 quality

#### Phase 3: Advanced Python - Complete Content (2024-12-04)
- **5 comprehensive notebooks** with advanced Python content (171 KB)
- **01-decorators.ipynb** - Function decorators, class decorators, property decorators, stacking
- **02-generators.ipynb** - Generators, iterators, yield, memory efficiency, itertools
- **03-context-managers.ipynb** - Context managers, resource management, contextlib
- **04-type-hints.ipynb** - Type hints, mypy, Protocols, generics, static typing
- **05-async-basics.ipynb** - Async/await, asyncio, concurrent programming
- **60+ progressive code examples** from basic to advanced
- **25+ practice exercises** with complete solutions
- **5 mini challenges** - Decorator Library, Log Analyzer, Transaction Manager, Typed API, Web Scraper
- Vietnamese explanations with English code
- Production-ready content matching Phase 1 & 2 quality

#### Phase 2: OOP & Modules - Complete Content (2024-12-04)
- **5 comprehensive notebooks** with high-quality educational content (152 KB, 3,981 lines)
- **01-classes-objects.ipynb** - Classes, objects, attributes, methods, properties, encapsulation
- **02-inheritance.ipynb** - Inheritance, polymorphism, super(), ABC, composition
- **03-magic-methods.ipynb** - Dunder methods, operator overloading, context managers
- **04-file-handling.ipynb** - File I/O, context managers, CSV, JSON, pathlib
- **05-exceptions.ipynb** - Exception handling, custom exceptions, best practices
- **50+ progressive code examples** from basic to advanced
- **20+ practice exercises** with starter code and complete solutions
- **5 mini challenges** - Library Management, E-commerce, TodoList, Data Persistence, Robust Pipeline
- All content in Vietnamese (explanations) and English (code)
- Matches Phase 1 quality standard

#### Resources (2024-12-04)
- **python-oop-cheatsheet-vi.md** - Comprehensive OOP quick reference in Vietnamese
  - Classes, objects, methods, properties
  - Inheritance, polymorphism, composition
  - Magic methods and operator overloading
  - Best practices and quick reference tables

#### Infrastructure (2024-12-04)
- CI/CD pipeline with GitHub Actions for automated testing and linting
- Pre-commit hooks configuration for code quality enforcement
- Comprehensive test examples for Phase 1 and Phase 2 concepts
- Test infrastructure with pytest fixtures and examples
- `.editorconfig` for consistent code formatting across editors
- LICENSE file (MIT)
- `.claude/CLAUDE.md` for AI assistant context
- Project URLs in `pyproject.toml` (homepage, repository, issues)
- `docs/GETTING_STARTED.md` - Development setup guide
- `tests/README.md` - Testing documentation
- `nbval` dependency for notebook validation
- `pre-commit` dependency for git hooks

### Changed
- Updated `pyproject.toml` with license field and project URLs
- Enhanced developer experience with automated quality checks

### Infrastructure
- GitHub Actions workflows:
  - `ci.yml` - Linting, type checking, and test execution
  - Notebook validation for Phase 1
  - Code coverage reporting
- Pre-commit hooks:
  - ruff for linting
  - black for code formatting
  - nbstripout for cleaning notebook outputs
  - Standard pre-commit hooks for trailing whitespace, EOF, etc.

## [0.1.0] - 2024-12-04

### Added
- Initial project structure with 10-phase curriculum
- Phase 1: Python Basics (6 complete notebooks with 200+ examples)
- Phases 2-10: Template notebooks for future content
- Comprehensive README with roadmap
- Contributing guidelines
- Progress tracking documentation
- Resource structure (cheatsheets, templates directories)
- Python basics cheat sheet (Vietnamese)
- Modern tooling with uv package manager
- Code quality tools (black, ruff, mypy)
- Optional dependencies organized by phase

### Documentation
- README.md with complete course structure
- CONTRIBUTING.md with contribution guidelines
- Phase-specific README files
- Vietnamese language content for learning materials

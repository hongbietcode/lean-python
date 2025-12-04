# CLAUDE.md - Project Context for AI Assistants

## Project: Lean Python

Vietnamese-language Python web development learning path using interactive Jupyter notebooks.

## Project Structure

- 10-phase progressive curriculum (Python basics → Web frameworks → Deployment)
- 54 Jupyter notebooks total
- Phase 1 complete with 200+ examples
- Phases 2-10 are templates awaiting content

## Tech Stack

- **Runtime**: Python 3.11+
- **Package Manager**: uv (modern, fast alternative to pip)
- **Notebooks**: Jupyter/JupyterLab
- **Web Frameworks**: Flask, Django, FastAPI
- **Testing**: pytest, pytest-cov
- **Code Quality**: black, ruff, mypy

## Key Commands

```bash
# Setup environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
uv pip install -e ".[dev]"

# Run Jupyter notebooks
jupyter notebook
# or
jupyter lab

# Code quality
ruff check .              # Lint
ruff check . --fix        # Auto-fix linting issues
black .                   # Format code
mypy .                    # Type checking

# Testing
pytest                    # Run tests
pytest --cov              # With coverage
pytest --nbval **/*.ipynb # Validate notebooks
```

## Content Guidelines

### Language
- **Vietnamese** for explanations, theory, and instructions
- **English** for code, comments, and technical terms
- Follow existing Phase 1 notebook style

### Notebook Structure
Each notebook should include:
1. Learning objectives (Vietnamese)
2. Theory section with Vietnamese explanations
3. 5-10 code examples (progressive difficulty)
4. 3-5 exercises with starter code
5. Solutions (collapsible or in separate section)
6. Mini challenge (real-world application)
7. Summary and next steps
8. Additional resources

### Code Style
- Follow PEP 8
- Use type hints where appropriate
- Clear variable names in English
- Comments in English
- Docstrings in English

## Phase Status

- ✅ Phase 1: Python Basics (Complete)
- ⏳ Phase 2: OOP and Modules (Template only)
- ⏳ Phase 3: Advanced Python (Template only)
- ⏳ Phase 4: Web Fundamentals (Template only)
- ⏳ Phase 5: Flask Framework (Template only)
- ⏳ Phase 6: Database and SQL (Template only)
- ⏳ Phase 7: Django Framework (Template only)
- ⏳ Phase 8: FastAPI Framework (Template only)
- ⏳ Phase 9: Testing and Deployment (Template only)
- ⏳ Phase 10: Capstone Project (Template only)

## Development Priorities

1. Complete Phase 2-3 content (OOP and Advanced Python)
2. Set up CI/CD and testing infrastructure
3. Create additional cheat sheets for each major topic
4. Add project templates for Flask, Django, FastAPI

## Notes for AI Assistants

- When creating content, prioritize phases 2-3 as they're prerequisites
- Maintain consistency with Phase 1 quality and style
- Include practical examples relevant to Vietnamese developers
- Ensure code examples are testable and runnable
- Add exercises that reinforce learning objectives

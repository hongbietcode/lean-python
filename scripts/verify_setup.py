#!/usr/bin/env python3
"""
Script to verify that the development environment is properly set up.

Run this after initial setup to ensure everything is configured correctly.
"""

import sys
from pathlib import Path


def check_python_version():
    """Check if Python version meets requirements."""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version >= (3, 11):
        print(f"  ✅ Python {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"  ❌ Python {version.major}.{version.minor} (requires 3.11+)")
        return False


def check_virtual_env():
    """Check if running in a virtual environment."""
    print("\n🔍 Checking virtual environment...")
    if hasattr(sys, "real_prefix") or (
        hasattr(sys, "base_prefix") and sys.base_prefix != sys.prefix
    ):
        print(f"  ✅ Virtual environment active: {sys.prefix}")
        return True
    else:
        print("  ⚠️  Not in a virtual environment (recommended to use one)")
        return False


def check_packages():
    """Check if required packages are installed."""
    print("\n🔍 Checking required packages...")
    packages = {
        "jupyter": "Jupyter Notebook",
        "notebook": "Notebook server",
        "black": "Code formatter",
        "ruff": "Linter",
        "pytest": "Testing framework",
    }

    all_installed = True
    for package, name in packages.items():
        try:
            __import__(package)
            print(f"  ✅ {name} ({package})")
        except ImportError:
            print(f"  ❌ {name} ({package}) - not installed")
            all_installed = False

    return all_installed


def check_project_structure():
    """Check if project structure is correct."""
    print("\n🔍 Checking project structure...")
    required_dirs = [
        "01-python-basics",
        "tests",
        "resources",
        "docs",
        ".github/workflows",
    ]

    all_exist = True
    for dir_name in required_dirs:
        dir_path = Path(dir_name)
        if dir_path.exists():
            print(f"  ✅ {dir_name}/")
        else:
            print(f"  ❌ {dir_name}/ - missing")
            all_exist = False

    return all_exist


def check_config_files():
    """Check if configuration files exist."""
    print("\n🔍 Checking configuration files...")
    required_files = [
        "pyproject.toml",
        ".editorconfig",
        ".pre-commit-config.yaml",
        "LICENSE",
        ".gitignore",
    ]

    all_exist = True
    for file_name in required_files:
        file_path = Path(file_name)
        if file_path.exists():
            print(f"  ✅ {file_name}")
        else:
            print(f"  ❌ {file_name} - missing")
            all_exist = False

    return all_exist


def main():
    """Run all checks."""
    print("=" * 60)
    print("Lean Python - Setup Verification")
    print("=" * 60)

    checks = [
        check_python_version(),
        check_virtual_env(),
        check_packages(),
        check_project_structure(),
        check_config_files(),
    ]

    print("\n" + "=" * 60)
    if all(checks):
        print("✅ All checks passed! Setup is complete.")
        print("\n🚀 Next steps:")
        print("  1. Run: jupyter notebook")
        print("  2. Open: 01-python-basics/01-python-syntax.ipynb")
        print("  3. Start learning!")
    else:
        print("⚠️  Some checks failed. Please review the output above.")
        print("\n📖 See docs/GETTING_STARTED.md for setup instructions.")
        sys.exit(1)

    print("=" * 60)


if __name__ == "__main__":
    main()

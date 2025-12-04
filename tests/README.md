# Tests - Lean Python

Thư mục này chứa các test examples để học sinh có thể tham khảo và học cách viết tests.

## Cấu trúc

```
tests/
├── __init__.py
├── conftest.py                         # Pytest configuration và shared fixtures
├── test_examples/                      # Example tests cho từng phase
│   ├── test_phase1_examples.py        # Tests cho Phase 1 concepts
│   └── test_phase2_examples.py        # Tests cho Phase 2 concepts (OOP)
└── README.md                           # File này
```

## Chạy Tests

### Chạy tất cả tests

```bash
pytest
```

### Chạy tests với coverage report

```bash
pytest --cov
```

### Chạy tests cho một file cụ thể

```bash
pytest tests/test_examples/test_phase1_examples.py
```

### Chạy một test class cụ thể

```bash
pytest tests/test_examples/test_phase1_examples.py::TestDataTypes
```

### Chạy một test method cụ thể

```bash
pytest tests/test_examples/test_phase1_examples.py::TestDataTypes::test_string_operations
```

### Chạy tests với output chi tiết

```bash
pytest -v
```

## Test Examples

### Phase 1 Examples (`test_phase1_examples.py`)

Các tests này minh họa cách test:
- Data types (strings, lists, dictionaries)
- Functions và parametrized tests
- Control flow (if/else, loops)
- List comprehensions
- Exception handling
- Pytest fixtures

### Phase 2 Examples (`test_phase2_examples.py`)

Các tests này minh họa cách test:
- Classes và objects
- Methods và properties
- Inheritance
- Class instances
- OOP concepts

## Fixtures

File `conftest.py` chứa các shared fixtures:

- `sample_data`: Dữ liệu mẫu cho testing
- `temp_file`: Temporary file cho file operations testing

## Best Practices

1. **Test names**: Đặt tên tests rõ ràng, mô tả điều gì được test
2. **Docstrings**: Thêm docstring cho mỗi test để giải thích mục đích
3. **Arrange-Act-Assert**: Tổ chức tests theo pattern này
4. **One assertion concept per test**: Mỗi test nên kiểm tra một khái niệm
5. **Use fixtures**: Tái sử dụng setup code với fixtures
6. **Parametrize**: Sử dụng `@pytest.mark.parametrize` cho multiple test cases

## Tài liệu tham khảo

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest Fixtures](https://docs.pytest.org/en/stable/fixture.html)
- [Pytest Parametrize](https://docs.pytest.org/en/stable/parametrize.html)

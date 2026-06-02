# repo-fsrqexgz

A Python utility library with modules for calculation, string manipulation, data validation, data structures, math utilities, and file operations.

## Project Structure

```
src/
├── calculator.py        # Basic arithmetic operations and factorial
├── string_utils.py      # String manipulation (reverse, palindrome, slugify, etc.)
├── validators.py        # Data validation (email, phone, URL, IP, date, password)
├── data_structures.py   # Stack, Queue, and LinkedList implementations
└── utils/
    ├── math_utils.py    # Statistical functions, primes, fibonacci, GCD/LCM
    └── file_utils.py    # File I/O helpers (text, JSON, listing, merging)
tests/
├── test_calculator.py
├── test_string_utils.py
├── test_validators.py
├── test_data_structures.py
├── test_math_utils.py
└── test_file_utils.py
```

## Setup

```bash
pip install pytest pytest-cov
```

## Running Tests

```bash
python -m pytest
```

## Running Tests with Coverage

```bash
python -m pytest --cov=src --cov-report=term-missing
```

# Demo Playwright Python Pytest Framework

This is a test automation framework built using **Python**, **Pytest**, and **Playwright** for testing [Demoqa.com](https://demoqa.com). It follows the **Page Object Model (POM)** design pattern.

## Features

- **Page Object Model**: Modular and maintainable code structure.
- **Environment Agnostic**: Configuration handled via `config/config.py`.
- **Data Driven**: Uses JSON for static data and `Faker` for random data generation.
- **Robust Locators**: Centralized locator definitions.

## Project Structure

```
demo-playwright-python-pytest-framework/
├── config/             # Configuration settings
├── data/               # Test data files (JSON)
├── locators/           # Locator definitions
├── pages/              # Page Object classes
├── tests/              # Test scripts and fixtures
├── utils/              # Utility classes (e.g., Data Generator)
├── requirements.txt    # Python dependencies
└── pytest.ini          # Pytest configuration (if added)
```

## Prerequisites

- Python 3.8+
- pip

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory.

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright browsers**:
   ```bash
   playwright install
   ```

## Running Tests

To run the tests, execute the following command:

```bash
pytest
```

To run a specific test file:

```bash
pytest tests/test_text_box.py
```

To run with a headed browser (visible UI):

```bash
pytest --headed
```

To run tests in parallel (e.g., 10 workers):

```bash
pytest -n 10
```

To generate reports (JSON and HTML):

```bash
pytest --json-report --html=report.html --self-contained-html
```

## Configuration

- **Base URL**: Can be configured in `config/config.py` or overridden via environment variable `BASE_URL`.

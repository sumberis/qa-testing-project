# Automated Software Testing Suite

Automated test suite developed for the **Software Testing and Automation** final project at Istanbul Medipol University. The project covers unit, API, and UI test automation integrated with GitHub Actions CI.

## Project Structure

    ├── .github/workflows/   # GitHub Actions CI pipeline
    ├── docs/                # Test plan documentation (max 2 pages)
    ├── pages/               # Page Object Model (POM) classes for Sauce Demo
    ├── src/                 # Source helper module for unit testing (shop_utils.py)
    ├── tests/
    │   ├── api/             # REST API tests for JSONPlaceholder
    │   ├── ui/              # Playwright end-to-end UI tests for Sauce Demo
    │   └── unit/            # Pytest unit tests for shop_utils
    ├── pytest.ini           # Pytest configuration
    └── requirements.txt     # Project dependencies

## Prerequisites

- Python 3.9+
- pip (Python package manager)

## Installation

1. Clone the repository:

    git clone [https://github.com/sumberis/qa-testing-project.git](https://github.com/sumberis/qa-testing-project.git)
    cd qa-testing-project

2. Install the required Python dependencies:

    pip install -r requirements.txt

3. Install Playwright browser binaries (required for UI tests):

    playwright install chromium

## Running the Tests

- **Run all tests (Unit, API, and UI):** `pytest`
- **Run only Unit tests:** `pytest tests/unit/`
- **Run only API tests:** `pytest tests/api/`
- **Run only UI tests:** `pytest tests/ui/`

## Team & Roles

- **Berra Demiralay (`@berryhibiscuz`):** Unit tests (`src/shop_utils.py`, `tests/unit/`), API tests (`tests/api/`), Test Plan (Scope, Levels/Types, Test Data, Entry/Exit Criteria, Roles), `README.md`, and 2 Bug Reports.
- **Sümeyye Beriş (`@sumberis`):** UI automation with Page Object Model (`pages/`, `tests/ui/`), GitHub Actions CI pipeline, Test Plan (Tools, UI/CI Approach, Risks), and 1 Bug Report.

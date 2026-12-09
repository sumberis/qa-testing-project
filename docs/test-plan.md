# Test Plan: Automated Testing Suite

## 1. Scope
This test plan defines the automated testing strategy for three core layers:
- **Unit Layer (`src/shop_utils.py`):** Validation of e-commerce cart subtotal, percentage discount, and shipping fee calculations.
- **API Layer (`JSONPlaceholder`):** Functional and negative verification of `/posts` REST endpoints (`GET`, `POST`).
- **UI Layer (`Sauce Demo`):** End-to-end user flows including authentication, product browsing, cart management, and checkout.
- **Out of Scope:** Performance/load testing, security penetration testing, and backend database persistence on third-party mock services.

## 2. Test Levels and Types
| Test Level | Test Type | Target | Tooling |
| :--- | :--- | :--- | :--- |
| **Unit Testing** | Functional, Boundary, Negative | `shop_utils.py` functions | `pytest` (fixtures & parametrize) |
| **API Testing** | Functional, Contract/Status, Negative | JSONPlaceholder `/posts` | `pytest` + `requests` |
| **UI / E2E Testing** | Functional, Smoke, Negative | Sauce Demo web interface | `pytest` + `Playwright` (POM) |

## 3. Tools & Environment
*(To be completed by partner: Python, pytest, Playwright, requests, GitHub Actions CI, Chromium headless browser.)*

## 4. Test Data
- **Unit Test Data:** Predefined `sample_cart` fixture items (`Sauce Labs Backpack` at `$29.99`, `Sauce Labs Bike Light` at `$9.99`), parametrized discount percentages (`0%`, `20%`, `50%`, `100%`), and invalid inputs (`-10`, `150%`) to trigger `ValueError`.
- **API Test Data:** Existing post ID (`1`), user filter (`userId=1`), JSON payload for post creation, and non-existent ID (`99999`) for `404` verification.
- **UI Test Data:** Public Sauce Demo credentials (`standard_user`, `locked_out_user`, `problem_user`, `error_user` with password `secret_sauce`) and dummy checkout details.

## 5. UI & CI Approach
*(To be completed by partner: Page Object Model structure under `pages/` and automated test execution on every push via `.github/workflows/ci.yml`.)*

## 6. Entry and Exit Criteria
- **Entry Criteria:**
  - Repository structure, `requirements.txt`, and `pytest.ini` configured.
  - Target public systems (`saucedemo.com` and `jsonplaceholder.typicode.com`) reachable over HTTPS.
- **Exit Criteria:**
  - Minimum test counts met (5 unit, 4 API, 5 UI tests) and 100% passing in GitHub Actions CI.
  - 3 reproducible defect reports logged in GitHub Issues.
  - Complete `README.md` and `docs/test-plan.md` merged into `main`.

## 7. Risks & Mitigations
*(To be completed by partner: external mock site downtime, selector changes, or network flakiness.)*

## 8. Roles & Responsibilities
- **Berra Demiralay:** Unit module & tests, API test suite, Test Plan sections (1, 2, 4, 6, 8), `README.md`, and 2 GitHub Issue bug reports.
- **Partner (`@sumberis`):** Page Object classes, Playwright UI tests, GitHub Actions CI pipeline, Test Plan sections (3, 5, 7), and 1 GitHub Issue bug report.

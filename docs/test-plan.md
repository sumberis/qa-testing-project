# Test Plan: Automated Multi-Layer Test Suite

| Field | Details |
| :--- | :--- |
| **Course** | Software Testing and Automation (Fall 2026-2027) — Dr. Batuhan Hangün |
| **Systems Under Test (SUT)** | Sauce Demo (`saucedemo.com`), JSONPlaceholder (`jsonplaceholder.typicode.com`), and `src/shop_utils.py` |
| **Team & Repository** | Sümeyye Beriş & Berra Demiralay — Managed via Git/GitHub (CI-gated baseline on `main`) |

---

## 1. Context, Scope & Constraints
**Objective:** Build a maintainable, CI-automated regression suite across all three layers of the Test Pyramid to reduce product risk in core e-commerce and REST API workflows while documenting reproducible defects.

- **In Scope:**
  - **UI System Flows (Sauce Demo):** Valid authentication, locked-out account rejection, inventory cart add/remove state, unauthenticated route protection, and end-to-end checkout completion.
  - **REST API Integration (JSONPlaceholder):** Resource retrieval (`GET /posts/1`), filtered listing (`GET /posts?userId=1`), resource creation (`POST /posts`), and missing-resource handling (`404`).
  - **Component Logic (`src/shop_utils.py`):** Cart subtotal calculation, percentage discount validation, and shipping fee calculation rules.
  - **Exploratory Defect Reporting:** Manual exploratory sessions on defective Sauce Demo personas (`error_user`, `problem_user`) logged as GitHub Issues.
- **Out of Scope:** Performance/load testing, cross-browser matrix testing (Firefox/WebKit), security penetration testing, and backend database persistence on third-party mock services.
- **Assumptions & Constraints:** No source code access to the public practice sites; live third-party endpoints are assumed reachable over HTTPS during CI and Week 14 demo; 2-person team working under a fixed semester deadline.

---

## 2. Test Approach: Levels, Types & Design Techniques
Tests follow the **Test Pyramid** (fast unit tests at the base, API integration in the middle, focused UI system tests at the top) and a **Shift-Left CI** model where automated regression runs on every Git push.

| Test Level | Target & Count | Test Types | ISTQB Design Techniques Applied | Tooling |
| :--- | :--- | :--- | :--- | :--- |
| **Component (Unit)** | `src/shop_utils.py` (5 functions / 8 runs; 1 fixture, 1 parametrized) | Functional, Boundary, Negative, Regression | **EP**, **2-value BVA** (discounts `0%–100%`, invalid `-10` & `150%` raising `ValueError`; shipping `$49.99` vs. `$50.00`) | Python, `pytest` |
| **System Integration (API)** | JSONPlaceholder `/posts` (4 tests, incl. 1 negative) | Functional, Contract/Status, Negative, Regression | **EP** (valid ID `1` vs. non-existent ID `99999`), Schema & HTTP status validation (`200`, `201`, `404`) | Python, `requests`, `pytest` |
| **System (UI)** | Sauce Demo (5 tests, incl. checkout & 2 negative) | Functional, Smoke, End-to-End, Negative, Regression | **EP** (valid vs. locked-out user), **State Transition** (`Logged out -> Products -> Cart -> Checkout -> Complete` + invalid direct-URL jump) | `Playwright`, `pytest-playwright`, Page Object Model |
| **Exploratory (Manual)** | Sauce Demo personas (3 GitHub Issues) | Functional, Usability, Experience-based | **Exploratory Charter** (time-boxed sessions on `error_user` and `problem_user`), **Error Guessing** | Chrome, GitHub Issues |

**Test Prioritization:** Risk-based and dependency-aware. Authentication is validated first because cart and checkout flows depend on an active session; high-impact checkout and calculation paths take priority over cosmetic checks.

---

## 3. Tools, Environment & Configuration Management
- **Runtime & Runner:** Python 3.12+ (local Windows 11 `.venv` and GitHub Actions `ubuntu-latest`), executed via `pytest` with `pytest.ini` (`pythonpath = .`, `testpaths = tests`, `-v`).
- **UI Architecture:** Headless Chromium via Playwright using the **Page Object Model** (`LoginPage`, `InventoryPage`, `CartPage`, `CheckoutPage`) and stable `[data-test]` selectors to isolate locators from test assertions.
- **CI/CD & Version Control:** Git feature branches (`feat/ui-ci`, `feat/unit-api-docs`) merged via Pull Requests into `main`. `.github/workflows/ci.yml` installs dependencies and Playwright Chromium (`playwright install --with-deps chromium`) and executes the full suite on every push and PR.
- **Defect Tracking:** GitHub Issues using neutral language, one defect per issue, numbered reproduction steps, expected vs. actual results, environment details, screenshots, and standardized labels (`bug`, `severity: high/medium/low`, `priority: high/medium/low`).

---

## 4. Test Data Strategy
| Layer | Test Data & Partitions | Purpose |
| :--- | :--- | :--- |
| **UI (Sauce Demo)** | `standard_user` (valid), `locked_out_user` (invalid/locked), `error_user` & `problem_user` (exploratory defects); password `secret_sauce`; checkout info (`Sumeyye`, `Beris`, `34000`) | Positive E2E flow, negative login partition, unauthenticated redirect, and defect reproduction |
| **Unit (`shop_utils`)** | `sample_cart` fixture (`Backpack` `$29.99 x 1`, `Bike Light` `$9.99 x 2` = `$49.97`) and empty cart (`[]`); parametrized discounts (`0%`, `20%`, `50%`, `100%`); invalid inputs (`-10`, `150%`); shipping thresholds (`$49.99` vs. `$50.00`) | Valid/invalid partitions, 2-value BVA thresholds, and `ValueError` exception handling |
| **API (JSONPlaceholder)** | Existing post ID `1`, query `userId=1`, `POST` JSON payload (`title`, `body`, `userId`), non-existent post ID `99999` | Read, filter, create, and negative `404` error verification |

---

## 5. Entry & Exit Criteria
- **Entry Criteria (Definition of Ready):**
1. All minimum automated tests (5 unit functions / 8 runs, 4 API, 5 UI — 17 total pytest executions) implemented, merged to `main`, and 100% passing in GitHub Actions CI.
  2. Virtual environment and Playwright Chromium installed; public SUT URLs (`saucedemo.com`, `jsonplaceholder.typicode.com`) verified reachable over HTTPS.
  3. Test data partitions and folder ownership agreed between both team members.
- **Exit Criteria (Definition of Done):**
  1. All minimum automated tests (5 unit, 4 API, 5 UI) implemented, merged to `main`, and 100% passing in GitHub Actions CI.
  2. Three distinct, reproducible Sauce Demo defects reported in GitHub Issues with screenshots and severity/priority labels.
  3. `README.md` verified by clean local execution, `docs/test-plan.md` finalized within 2 pages, and both members ready to explain all code lines before the Week 14 freeze.

---

## 6. Risk Analysis (`Risk Level = Likelihood x Impact`)
| ID | Risk Description | Category | Likelihood | Impact | Level | Response & Action |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| **R1** | Checkout workflow or cart badge state fails for standard shoppers | Product | Medium | High | **High** | **Mitigate:** Automate full E2E checkout and cart add/remove checks on every push. |
| **R2** | Discount or cart calculation mishandles edge values (`0%`, `100%`, `<0%`, `>100%`) | Product | Medium | High | **High** | **Mitigate:** Validate boundaries and `pytest.raises(ValueError)` in parametrized unit tests. |
| **R3** | Unauthorized or locked-out users bypass login into `/inventory.html` | Product | Low | High | **Medium** | **Mitigate:** Add negative login and unauthenticated direct-URL redirect UI tests. |
| **R4** | Public SUT downtime or network latency interrupts the Week 14 live demo | Project | Low | High | **Medium** | **Contingency:** Keep the latest green GitHub Actions CI run and a local screen recording ready. |
| **R5** | Parallel development under limited time causes merge conflicts or flaky CI runs | Project | Medium | Medium | **Medium** | **Mitigate:** Enforce strict folder ownership by layer and validate every branch in GitHub Actions before merge. |

---

## 7. Roles & Responsibilities
- **Sümeyye Beriş (`@sumberis` - UI & CI Lead):** Repository initialization, Page Objects (`pages/`), 5 Playwright UI tests (`tests/ui/`), GitHub Actions CI pipeline (`.github/workflows/ci.yml`), 1 GitHub Issue (`error_user` checkout blocker), and Test Plan technical architecture, CI approach & risk sections.
- **Berra Demiralay (`@berryhibiscuz` - Unit, API & Docs Lead):** `src/shop_utils.py`, 5 `pytest` unit tests (`tests/unit/`), 4 `requests` API tests (`tests/api/`), 2 GitHub Issues (`problem_user` defects), `README.md`, and Test Plan scope, test data & entry/exit alignment.

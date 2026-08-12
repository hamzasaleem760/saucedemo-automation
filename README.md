# SauceDemo Test Automation Framework

A Selenium + Pytest UI test automation framework built against [saucedemo.com](https://www.saucedemo.com), a public e-commerce demo site maintained by Sauce Labs for practicing test automation.

The framework follows the **Page Object Model (POM)** pattern, uses **pytest fixtures** for setup/teardown, generates **HTML test reports**, captures **screenshots on failure**, and runs automatically in **GitHub Actions CI** on every push.

## Tech Stack

- **Python 3.11**
- **Selenium 4** (WebDriver)
- **Pytest** (test runner, fixtures, parametrization)
- **webdriver-manager** (automatic ChromeDriver management)
- **pytest-html** (HTML reporting)
- **GitHub Actions** (CI/CD)

## Project Structure

```
saucedemo-automation/
├── .github/workflows/tests.yml   # CI pipeline (runs headless on push/PR)
├── pages/                        # Page Object Model classes
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── conftest.py                # fixtures: driver setup/teardown, screenshot-on-fail hook
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
├── config/
│   └── config.py                  # base URL, test users, timeouts
├── requirements.txt
├── pytest.ini
└── .gitignore
```

## What's Covered

- **Login**: valid login, locked-out user, invalid credentials, empty-field validation (parametrized)
- **Inventory**: adding single/multiple items to cart, cart badge count, sorting (name/price asc/desc), removing items
- **Cart**: cart contents match what was added, continue shopping, removing items from the cart page
- **Checkout**: full end-to-end checkout flow, required-field validation, order confirmation message

## Running Locally

```bash
# 1. Clone and enter the repo
git clone https://github.com/<your-username>/saucedemo-automation.git
cd saucedemo-automation

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the tests (headed, Chrome window visible)
pytest

# Run headless (same mode CI uses)
HEADLESS=true pytest

# Generate an HTML report
pytest --html=reports/report.html --self-contained-html
```

## CI

Every push and pull request triggers `.github/workflows/tests.yml`, which installs dependencies, runs the full suite headlessly, and uploads the HTML report as a build artifact.

## Design Notes

- **Page Object Model** keeps element locators and page interactions out of the test files, so tests read like plain English and locator changes only need to be updated in one place.
- **Fixtures in `conftest.py`** handle browser lifecycle (setup/teardown) and automatically save a screenshot when a test fails, attaching it to the HTML report.
- **`config/config.py`** centralizes the base URL and test credentials so environment changes don't require touching test code.

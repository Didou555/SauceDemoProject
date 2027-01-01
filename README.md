[![Tests](https://github.com/Didou555/SauceDemoProject/actions/workflows/tests.yml/badge.svg)](https://github.com/Didou555/SauceDemoProject/actions/workflows/tests.yml)

# SauceDemo Test Automation

Automated UI tests for [SauceDemo](https://www.saucedemo.com/), written in Python with pytest and Playwright. Test results are reported with Allure.

**[View the latest Allure report](https://didou555.github.io/SauceDemoProject/)**, published on GitHub Pages after each run on `master`.

## Tech stack

Versions from `requirements.txt`:

- Python 3.13+
- playwright 1.66.0
- pytest 9.2.0
- pytest-playwright 0.10.0
- allure-pytest 2.16.2
- allure-python-commons 2.16.2
- pytest-check 3.2.0

## Project structure

```
.
├── pages/
│   ├── base_page.py             # BasePage: wrapper around Playwright actions (click, fill, get text, locators)
│   ├── login_page.py            # Login form (field and button locators), login and login error message
│   ├── product_list_page.py     # Inventory page: open product details, add to cart, go to cart, first product button
│   ├── product_details_page.py  # Product details: add/remove from cart, back to products
│   ├── cart_page.py             # Cart: remove product, continue shopping, checkout, count products, product names, cart URL
│   ├── checkout_page.py         # Checkout form: first name, last name, postal code, checkout URL
│   ├── overview_page.py         # Order overview: verify page, finish, cancel
│   └── final_page.py            # Order confirmation page: thank-you message, back home
├── tests/
│   ├── conftest.py              # Fixtures: autouse setup (opens the base URL, creates the page objects, screenshot on failure), logged_in and username (login); writes environment.properties
│   ├── base_test.py             # BaseTest: declares the page object attributes used by the test classes
│   ├── login_test.py            # Login tests
│   ├── add_product_to_cart_test.py
│   ├── remove_product_from_cart_test.py
│   └── e2e_test.py              # Purchase flow from login to order confirmation
├── utils/
│   └── config.py                # ConfigReader: reads values from config.ini
├── docs/
│   ├── STD_SauceDemo.xlsx       # Software Test Description (test cases)
│   └── allure-report.png        # Allure report screenshot
├── config.ini                   # User names and passwords used by the tests
├── pytest.ini                   # pytest options, markers and base_url
├── requirements.txt             # Python dependencies
└── Jenkinsfile                  # Jenkins pipeline
```

## Test coverage

The suite is organized by feature. `python -m pytest --collect-only -q` lists every collected test.

- **Login**: successful login with `standard_user`, `error_user`, `problem_user` and `performance_glitch_user`; error messages for a locked-out user, an unknown user, a wrong password, a missing username, a missing password and missing credentials; case sensitivity of the username and the password; spaces around the username; masked password field; visibility of the login form elements; `performance_glitch_user` logging in within a timeout.
- **Add to cart**: adding products from the product list and from the product details page; empty cart at the start; products kept in the cart after navigation; the add button turning into a remove button; adding products as `problem_user` and `error_user`.
- **Remove from cart**: removing products from the cart and from the product details page; removing one product among several; adding a product again after removal; the button resetting after removal; removing products as `problem_user` and `error_user`; checkout with an empty cart.
- **Checkout and end-to-end**: full purchase from login to order confirmation with `standard_user`, `problem_user`, `error_user`, `visual_user` and `performance_glitch_user`; cancelling the checkout from the information page and from the overview page; empty cart after completing a purchase.

Known bugs are marked `xfail(strict=True)` with the reason:

- `problem_user`, end-to-end purchase: the checkout form is broken (last name field).
- `error_user`, end-to-end purchase: errors occur during cart/checkout.
- Checkout with an empty cart: SauceDemo allows it.

With `strict=True`, the run fails if one of these cases unexpectedly passes.

## Test documentation (STD)

The [Software Test Description](docs/STD_SauceDemo.xlsx) lists 39 test cases, with preconditions, steps, test data, expected results, priority and the matching automated test.

## Setup

On Windows:

```
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install
```

On macOS / Linux:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install
```

## Running the tests

```
# All tests
python -m pytest

# Smoke tests only
python -m pytest -m smoke

# Regression tests only
python -m pytest -m regression

# Choose the browser
python -m pytest --browser chromium
python -m pytest --browser firefox
python -m pytest --browser webkit
```

The `smoke` and `regression` markers are declared in `pytest.ini`, and `--strict-markers` is enabled. `--browser` is provided by pytest-playwright.

## Allure report

`pytest.ini` sets `--alluredir=allure-results --clean-alluredir`, so results are written to `allure-results/`, which is emptied at the start of each run.

To open the report (the [Allure CLI](https://allurereport.org/docs/install/) must be installed):

```
allure serve allure-results
```

A screenshot is attached to the report when a test fails. Page object actions are recorded as `allure.step`. Tests carry epic, feature, story, severity, title and description labels, and `environment.properties` lists the run environment (browser, base URL, Python, OS, Playwright and pytest versions).

![Allure report](docs/allure-report.png)

## Jenkins

The `Jenkinsfile` defines a declarative pipeline with `agent any`, a 30-minute timeout and timestamps. The steps use `bat`, so the job needs a Windows node with Python 3.13 installed.

Parameters:

- `BROWSER`: `chromium` (default), `firefox` or `webkit`.
- `PYTEST_ARGS`: extra pytest arguments, empty by default (for example `-m smoke` or `-m regression`).

Stages:

- **Setup**: creates `.venv` with Python 3.13 (`py -3.13 -m venv --clear .venv`: the version is pinned and the folder is emptied at each build, so a kept `.venv` can never mix two Python versions), installs `requirements.txt`, and runs `playwright install` for the selected browser.
- **Tests**: deletes `allure-results` if it exists, then runs pytest with `--browser`, `--alluredir=allure-results` and `PYTEST_ARGS`.

After the stages, a `post { always }` block publishes the results from `allure-results` with the Allure Jenkins plugin.

## GitHub Actions

The workflow `.github/workflows/tests.yml` runs on every push, pull request and manual run (`workflow_dispatch`). It uses `ubuntu-latest` with Python 3.13, a 30-minute timeout, installs `requirements.txt` and Chromium (`python -m playwright install --with-deps chromium`), then runs `python -m pytest --browser chromium`.

The `allure-results` folder is uploaded as the `allure-results` artifact, even when tests fail. Download it from the run page and open it with `allure serve`.

On `master`, a second job (`report`) generates the Allure report from these results and publishes it on GitHub Pages at <https://didou555.github.io/SauceDemoProject/>, even when some tests failed. Each publication replaces the previous report, so the page always shows the latest run. GitHub Pages must be set to the **GitHub Actions** source in the repository settings.

## Design notes

- **Page Object Model**: each page has its own class in `pages/`, all inheriting from `BasePage`, which wraps the Playwright calls. Tests use the page objects created in `tests/conftest.py`.
- **Tests only call page methods**: selectors, locators and page URLs live in the page objects (`cart_page.get_product_names()`, `login_page.get_error_message()`, `cart_page.CART_URL`, ...). Tests never call `get_locator`, `get_nth` or `get_child`, nor write a selector or a URL themselves. Methods returning a locator (for example `cart_items()`) are there for Playwright `expect(...)` assertions.
- **Configuration**: user names and passwords are stored in `config.ini` and read through `utils/config.py`.
- **Login fixture**: the classes that need a logged-in user are marked `@pytest.mark.usefixtures("logged_in")`, so their tests start on the products list. The user is `standard_username` by default; a test can change it with `@pytest.mark.parametrize("username", ...)` (the values are keys of `config.ini`). `login_test.py` logs in explicitly because it tests the login itself.
- **Base URL**: `base_url` is set in `pytest.ini`; the autouse fixture opens it with `page.goto("/")`.
- **Markers**: `smoke` (fast tests covering the critical user flows) and `regression` (full regression suite), declared in `pytest.ini`. Every test class is marked `regression`; a subset is also marked `smoke`.

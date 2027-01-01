import os
import platform
from importlib.metadata import version

import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.final_page import FinalPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from pages.product_details_page import ProductDetailsPage
from pages.product_list_page import ProductListPage
from utils.config import ConfigReader


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Keep the result of each phase on the test item (used to detect failures)."""
    outcome = yield
    setattr(item, "rep_" + call.when, outcome.get_result())


def pytest_sessionfinish(session, exitstatus):
    """Write environment.properties so the Allure report shows the run environment."""
    config = session.config
    results_dir = config.getoption("allure_report_dir", default=None)
    if not results_dir:
        return
    browsers = config.getoption("browser", default=None) or ["chromium"]
    properties = {
        "Browser": ", ".join(browsers),
        "Base.URL": config.getini("base_url"),
        "Python": platform.python_version(),
        "OS": platform.platform(),
        "Playwright": version("playwright"),
        "Pytest": version("pytest"),
    }
    os.makedirs(results_dir, exist_ok=True)
    with open(os.path.join(results_dir, "environment.properties"), "w", encoding="utf-8") as f:
        for key, value in properties.items():
            f.write(f"{key}={value}\n")


@pytest.fixture(scope="function", autouse=True)
def setup(request, page):
    # `page` is the pytest-playwright fixture: it is closed automatically,
    # even when goto() fails, and it supports --tracing / --screenshot / --video.
    page.goto("/")

    # Tests that are not inside a class (no instance) do not use the page objects.
    instance = request.instance
    if instance is not None:
        instance.cart_page = CartPage(page)
        instance.checkout_page = CheckoutPage(page)
        instance.login_page = LoginPage(page)
        instance.overview_page = OverviewPage(page)
        instance.product_details_page = ProductDetailsPage(page)
        instance.products_list_page = ProductListPage(page)
        instance.final_page = FinalPage(page)

    yield

    # Attach a screenshot to the Allure report when the test body failed.
    rep = getattr(request.node, "rep_call", None)
    if rep is not None and rep.failed:
        allure.attach(
            page.screenshot(),
            name="screenshot on failure",
            attachment_type=allure.attachment_type.PNG,
        )


@pytest.fixture
def username():
    """Key of the user in config.ini. A test can override it with parametrize("username", ...)."""
    return "standard_username"


@pytest.fixture
def logged_in(request, setup, username):
    """Open the site and log in as `username` (standard_username by default)."""
    password = ConfigReader.read_config("login", "password")
    request.instance.login_page.login(ConfigReader.read_config("login", username), password)

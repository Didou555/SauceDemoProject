import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.final_page import FinalPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from pages.product_details_page import ProductDetailsPage
from pages.product_list_page import ProductListPage


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Keep the result of each phase on the test item (used to detect failures)."""
    outcome = yield
    setattr(item, "rep_" + call.when, outcome.get_result())


@pytest.fixture(scope="function", autouse=True)
def setup(request, page):
    # `page` is the pytest-playwright fixture: it is closed automatically,
    # even when goto() fails, and it supports --tracing / --screenshot / --video.
    page.goto("https://www.saucedemo.com/")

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

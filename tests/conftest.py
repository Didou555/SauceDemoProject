import pytest

from exercice1.pages.cart_page import CartPage
from exercice1.pages.checkout_page import CheckoutPage
from exercice1.pages.final_page import FinalPage
from exercice1.pages.login_page import LoginPage
from exercice1.pages.overview_page import OverviewPage
from exercice1.pages.product_details_page import ProductDetailsPage
from exercice1.pages.product_list_page import ProductListPage


@pytest.fixture(scope="function", autouse=True)
def setup(request, browser):
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        request.cls.cart_page = CartPage(page)
        request.cls.checkout_page = CheckoutPage(page)
        request.cls.login_page = LoginPage(page)
        request.cls.overview_page = OverviewPage(page)
        request.cls.product_details_page = ProductDetailsPage(page)
        request.cls.products_list_page = ProductListPage(page)
        request.cls.final_page = FinalPage(page)

        yield
        page.close()
import allure
import pytest
from pytest_check import check

from tests.base_test import BaseTest
from utils.config import ConfigReader

standard_username = ConfigReader.read_config("login", "standard_username")
problem_username = ConfigReader.read_config("login", "problem_username")
error_username = ConfigReader.read_config("login", "error_username")
visual_username = ConfigReader.read_config("login", "visual_username")
USERS = [
    pytest.param(standard_username, marks=pytest.mark.smoke, id="standard_user"),
    pytest.param(
        problem_username,
        marks=[
            pytest.mark.xfail(
                strict=True,
                reason="Known bug: problem_user, checkout form broken (last name field)",
            ),
        ],
        id="problem_user",
    ),
    pytest.param(
        error_username,
        marks=pytest.mark.xfail(
            strict=True,
            reason="Known bug: error_user, errors during cart/checkout",
        ),
        id="error_user",
    ),
    visual_username,
]


@pytest.mark.regression
@allure.epic("SauceDemo")
@allure.feature("Checkout")
@allure.link("https://www.saucedemo.com/", name="SauceDemo")
class TestE2E(BaseTest):
    @allure.story("Complete purchase")
    @allure.title("Complete a purchase as {username}")
    @allure.description("Log in, add two products through their details pages, fill the checkout form, finish the order and verify the confirmation.")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("username", USERS)
    def test_e2e(self, username):
        # Log-in
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)

        # Go to the details page of the product "Sauce Labs Backpack".
        self.products_list_page.go_to_product_details_page("Sauce Labs Backpack")

        # Click on the add to cart button to add "Sauce Labs Backpack" to cart
        # and go back to the products list page.
        self.product_details_page.click_add_to_cart()
        self.product_details_page.click_back_to_products()

        # Click on the add to cart button to add "Sauce Labs Bike Light" to cart
        # and go back to the products list page.
        self.products_list_page.go_to_product_details_page("Sauce Labs Bike Light")
        self.product_details_page.click_add_to_cart()
        self.product_details_page.click_back_to_products()

        # Go to the cart page and then click on checkout.
        self.products_list_page.go_to_cart()
        self.cart_page.checkout_cart()

        # Fill all the field in the checkout page,
        # then click on "Continue" to go to the overview page
        # and then click on "Finish".
        with check:
            self.checkout_page.fill_first_name("David")

        with check:
            self.checkout_page.fill_last_name("Uzan")

        with check:
            self.checkout_page.fill_postal_code("95200")

        # No check here: the test cannot go on if this page does not open.
        self.checkout_page.click_continue()
        self.overview_page.verify_page_opened()

        with check:
            self.overview_page.click_finish()
            self.final_page.verify_order_completed()
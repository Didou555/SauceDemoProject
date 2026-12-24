import allure
import pytest
from playwright.sync_api import expect
from pytest_check import check

from tests.base_test import BaseTest
from utils.config import ConfigReader

standard_username = ConfigReader.read_config("login", "standard_username")
problem_username = ConfigReader.read_config("login", "problem_username")
error_username = ConfigReader.read_config("login", "error_username")
visual_username = ConfigReader.read_config("login", "visual_username")
performance_glitch_username = ConfigReader.read_config("login", "performance_glitch_username")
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
    performance_glitch_username,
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

    @allure.story("Cancel checkout")
    @allure.title("Cancel the checkout from the information page")
    @allure.description("Start the checkout with one product, click on Cancel on the information page and check that the cart page opens.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cancel_checkout_from_information_page(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.go_to_cart()
        self.cart_page.checkout_cart()
        self.checkout_page.click_cancel()
        expect(
            self.cart_page.page,
            "The cart page did not open",
        ).to_have_url("/cart.html")
        expect(
            self.cart_page.get_locator(self.cart_page.CART_ITEM_LABEL),
            "The cart does not contain exactly 1 product(s)",
        ).to_have_count(1)

    @allure.story("Cancel checkout")
    @allure.title("Cancel the checkout from the overview page")
    @allure.description("Go to the overview page with one product, click on Cancel and check that the products list opens.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cancel_checkout_from_overview_page(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.go_to_cart()
        self.cart_page.checkout_cart()

        with check:
            self.checkout_page.fill_first_name("David")

        with check:
            self.checkout_page.fill_last_name("Uzan")

        with check:
            self.checkout_page.fill_postal_code("95200")

        self.checkout_page.click_continue()
        self.overview_page.verify_page_opened()
        self.overview_page.click_cancel()
        expect(
            self.products_list_page.page,
            "The products list did not open after cancelling from the overview page",
        ).to_have_url(self.products_list_page.INVENTORY_URL)

    @allure.story("Complete purchase")
    @allure.title("The cart is empty after completing a purchase")
    @allure.description("Complete a purchase with one product, go back to the products list and check that the cart is empty.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_cart_is_empty_after_purchase(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.go_to_cart()
        self.cart_page.checkout_cart()

        with check:
            self.checkout_page.fill_first_name("David")

        with check:
            self.checkout_page.fill_last_name("Uzan")

        with check:
            self.checkout_page.fill_postal_code("95200")

        self.checkout_page.click_continue()
        self.overview_page.verify_page_opened()
        self.overview_page.click_finish()
        self.final_page.verify_order_completed()

        # Go back to the products list and check the cart.
        self.final_page.click(self.final_page.BACK_HOME_BTN)
        self.products_list_page.go_to_cart()
        expect(
            self.cart_page.page,
            "The cart page did not open",
        ).to_have_url("/cart.html")
        assert self.cart_page.number_products_in_cart() == 0

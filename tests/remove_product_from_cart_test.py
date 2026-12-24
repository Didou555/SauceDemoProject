import allure
import pytest
from playwright.sync_api import expect

from tests.base_test import BaseTest
from utils.config import ConfigReader

USERS = (
    pytest.param("problem_username", id="problem_user"),
    pytest.param("error_username", id="error_user"),
)


@pytest.mark.regression
@allure.epic("SauceDemo")
@allure.feature("Cart")
@allure.link("https://www.saucedemo.com/", name="SauceDemo")
class TestRemoveProductFromCart(BaseTest):
    @allure.story("Remove products from cart")
    @allure.title("Remove two products from the cart")
    @allure.description("Add two products, remove them one by one from the cart and check the number of products left after each removal.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_remove_product_from_cart(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        # Adding "Sauce Labs Backpack" and "Sauce Labs Bike Light"
        # directly from the products list page and go to cart.
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.add_to_cart("Sauce Labs Bike Light")
        self.products_list_page.go_to_cart()
        # Remove "Sauce Labs Backpack" from cart
        # and then go back to the products list page.
        self.cart_page.remove_product_from_cart("Sauce Labs Backpack")
        assert self.cart_page.number_products_in_cart() == 1
        self.cart_page.continue_shopping_cart()
        # Remove "Sauce Labs Bike Light" from cart
        # and then go back to the products list page.
        self.products_list_page.go_to_cart()
        self.cart_page.remove_product_from_cart("Sauce Labs Bike Light")
        assert self.cart_page.number_products_in_cart() == 0
        self.cart_page.continue_shopping_cart()
        self.products_list_page.go_to_cart()
        assert self.cart_page.number_products_in_cart() == 0

    @allure.story("Remove products from cart")
    @allure.title("Remove a product from its details page")
    @allure.description("Add 'Sauce Labs Backpack' from its details page, remove it from the same page and check that the cart is empty.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_remove_product_from_details_page(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.go_to_product_details_page("Sauce Labs Backpack")
        self.product_details_page.click_add_to_cart()
        self.product_details_page.click_remove_from_cart()
        self.product_details_page.click_back_to_products()
        self.products_list_page.go_to_cart()
        expect(
            self.cart_page.page,
            "The cart page did not open",
        ).to_have_url("/cart.html")
        assert self.cart_page.number_products_in_cart() == 0

    @allure.story("Remove products from cart")
    @allure.title("Remove one product and keep the other in the cart")
    @allure.description("Add two products, remove 'Sauce Labs Backpack' and check that only 'Sauce Labs Bike Light' is left in the cart.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_remove_one_product_among_several(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.add_to_cart("Sauce Labs Bike Light")
        self.products_list_page.go_to_cart()
        self.cart_page.remove_product_from_cart("Sauce Labs Backpack")
        assert self.cart_page.number_products_in_cart() == 1
        assert (self.cart_page.get_text(self.cart_page.get_locator(self.cart_page.INVENTORY_ITEM_NAME))
                == "Sauce Labs Bike Light")

    @allure.story("Remove products from cart")
    @allure.title("Add a product again after removing it")
    @allure.description("Add 'Sauce Labs Backpack', remove it from the cart, add it again and check that it is back in the cart.")
    @allure.severity(allure.severity_level.MINOR)
    def test_add_product_again_after_removal(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.go_to_cart()
        self.cart_page.remove_product_from_cart("Sauce Labs Backpack")
        self.cart_page.continue_shopping_cart()
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.go_to_cart()
        expect(
            self.cart_page.get_locator(self.cart_page.CART_ITEM_LABEL),
            "The cart does not contain exactly 1 product(s)",
        ).to_have_count(1)
        assert (self.cart_page.get_text(self.cart_page.get_locator(self.cart_page.INVENTORY_ITEM_NAME))
                == "Sauce Labs Backpack")

    @allure.story("Remove products from cart")
    @allure.title("The button goes back to 'Add to cart' after removing the product")
    @allure.description("Add 'Sauce Labs Backpack', remove it from the cart, go back to the products list and check that its button shows 'Add to cart' again.")
    @allure.severity(allure.severity_level.MINOR)
    def test_button_resets_after_removal(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.go_to_cart()
        self.cart_page.remove_product_from_cart("Sauce Labs Backpack")
        self.cart_page.continue_shopping_cart()
        # "Sauce Labs Backpack" is the first product of the list.
        products_list = self.products_list_page.get_locator(self.products_list_page.INVENTORY_ITEM_DESCRIPTION)
        first_product = self.products_list_page.get_nth(products_list, 0)
        expect(
            self.products_list_page.get_child(first_product, self.products_list_page.ADD_TO_CART),
            "The button did not go back to 'Add to cart' after removing the product",
        ).to_have_text("Add to cart")

    @allure.story("Remove products from cart")
    @allure.title("Checkout is not possible with an empty cart")
    @allure.description("Open the empty cart, click on Checkout and check that the checkout form does not open.")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.xfail(strict=True, reason="Known bug: SauceDemo allows the checkout with an empty cart")
    def test_checkout_with_empty_cart(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.go_to_cart()
        self.cart_page.checkout_cart()
        assert "/checkout-step-one.html" not in self.cart_page.url_page()

    @allure.story("Remove products from cart")
    @allure.title("Remove a product from the cart as {username}")
    @allure.description("Log in as problem_user or error_user, add two products, remove one from the cart and check that one product is left.")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("username", USERS)
    def test_remove_product_with_other_users(self, username):
        # Log-in
        username = ConfigReader.read_config("login", username)
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.add_to_cart("Sauce Labs Bike Light")
        self.products_list_page.go_to_cart()
        self.cart_page.remove_product_from_cart("Sauce Labs Backpack")
        assert self.cart_page.number_products_in_cart() == 1

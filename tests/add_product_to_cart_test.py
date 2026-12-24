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
class TestAddProductToCart(BaseTest):

    @pytest.mark.smoke
    @allure.story("Add products to cart")
    @allure.title("Add two products to the cart")
    @allure.description("Log in as standard_user, add 'Sauce Labs Backpack' and 'Sauce Labs Bike Light' from the products list and check that both are in the cart.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_product_to_cart(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.add_to_cart("Sauce Labs Bike Light")
        self.products_list_page.go_to_cart()
        products_list_name_in_cart = []
        products_list_in_cart_locator = self.cart_page.get_locator(self.cart_page.CART_ITEM_LABEL)
        for i in self.cart_page.range_list_count(products_list_in_cart_locator):
            products_list_name_in_cart.append(self.cart_page.get_text(self.cart_page.get_nth(self.cart_page.get_locator(self.cart_page.INVENTORY_ITEM_NAME), i)))
        assert "Sauce Labs Backpack" in products_list_name_in_cart
        assert "Sauce Labs Bike Light" in products_list_name_in_cart

    @allure.story("Add products to cart")
    @allure.title("Add a product to the cart from its details page")
    @allure.description("Log in as standard_user, open the details page of 'Sauce Labs Backpack', add it to the cart and check that it is in the cart.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_add_product_from_details_page(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.go_to_product_details_page("Sauce Labs Backpack")
        self.product_details_page.click_add_to_cart()
        self.product_details_page.click_back_to_products()
        self.products_list_page.go_to_cart()
        expect(
            self.cart_page.get_locator(self.cart_page.CART_ITEM_LABEL),
            "The cart does not contain exactly 1 product(s)",
        ).to_have_count(1)
        assert (self.cart_page.get_text(self.cart_page.get_locator(self.cart_page.INVENTORY_ITEM_NAME))
                == "Sauce Labs Backpack")

    @allure.story("Add products to cart")
    @allure.title("The cart is empty after login")
    @allure.description("Log in as standard_user and check that the cart contains no product.")
    @allure.severity(allure.severity_level.MINOR)
    def test_cart_is_empty_at_start(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.go_to_cart()
        expect(
            self.cart_page.page,
            "The cart page did not open",
        ).to_have_url("/cart.html")
        assert self.cart_page.number_products_in_cart() == 0

    @allure.story("Add products to cart")
    @allure.title("The product stays in the cart after browsing another product")
    @allure.description("Add 'Sauce Labs Backpack', open the details page of another product, go back to the products list and check that the cart still contains the backpack.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_product_stays_in_cart_after_navigation(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.go_to_product_details_page("Sauce Labs Bike Light")
        self.product_details_page.click_back_to_products()
        self.products_list_page.go_to_cart()
        expect(
            self.cart_page.get_locator(self.cart_page.CART_ITEM_LABEL),
            "The cart does not contain exactly 1 product(s)",
        ).to_have_count(1)
        assert (self.cart_page.get_text(self.cart_page.get_locator(self.cart_page.INVENTORY_ITEM_NAME))
                == "Sauce Labs Backpack")

    @allure.story("Add products to cart")
    @allure.title("The 'Add to cart' button becomes 'Remove' after adding a product")
    @allure.description("Add 'Sauce Labs Backpack' from the products list and check that its button now shows 'Remove'.")
    @allure.severity(allure.severity_level.MINOR)
    def test_add_button_becomes_remove(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        # "Sauce Labs Backpack" is the first product of the list.
        products_list = self.products_list_page.get_locator(self.products_list_page.INVENTORY_ITEM_DESCRIPTION)
        first_product = self.products_list_page.get_nth(products_list, 0)
        expect(
            self.products_list_page.get_child(first_product, self.products_list_page.ADD_TO_CART),
            "The button did not change to 'Remove' after adding the product",
        ).to_have_text("Remove")

    @allure.story("Add products to cart")
    @allure.title("Add two products to the cart as {username}")
    @allure.description("Log in as problem_user or error_user, add two products from the products list and check that both are in the cart.")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("username", USERS)
    def test_add_product_to_cart_with_other_users(self, username):
        # Log-in
        username = ConfigReader.read_config("login", username)
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        self.products_list_page.add_to_cart("Sauce Labs Backpack")
        self.products_list_page.add_to_cart("Sauce Labs Bike Light")
        self.products_list_page.go_to_cart()
        expect(
            self.cart_page.get_locator(self.cart_page.CART_ITEM_LABEL),
            "The cart does not contain exactly 2 product(s)",
        ).to_have_count(2)

import allure
import pytest

from tests.base_test import BaseTest
from utils.config import ConfigReader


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


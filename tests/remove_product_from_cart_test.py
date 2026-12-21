import pytest

from tests.base_test import BaseTest
from utils.config import ConfigReader


@pytest.mark.regression
class TestRemoveProductFromCart(BaseTest):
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
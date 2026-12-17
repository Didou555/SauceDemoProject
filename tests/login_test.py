from playwright.sync_api import expect

from tests.base_test import BaseTest
from utils.config import ConfigReader


class TestLogin(BaseTest):
    def test_login(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        expect(
            self.products_list_page.page,
            "The inventory page did not open after login",
        ).to_have_url(self.products_list_page.INVENTORY_URL)
from exercice1.tests.base_test import BaseTest
from exercice1.utils.config import ConfigReader


class TestLogin(BaseTest):
    def test_login(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert self.products_list_page.url_page() == self.products_list_page.INVENTORY_URL
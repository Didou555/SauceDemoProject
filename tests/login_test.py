import pytest
from playwright.sync_api import expect

from tests.base_test import BaseTest
from utils.config import ConfigReader

USERS = (pytest.param("standard_username", marks=pytest.mark.smoke), "error_username",
         "problem_username", "performance_glitch_username")


@pytest.mark.regression
class TestLogin(BaseTest):
    @pytest.mark.parametrize("username", USERS)
    def test_login(self, username):
        # Log-in
        username = ConfigReader.read_config("login", username)
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        expect(
            self.products_list_page.page,
            "The inventory page did not open after login",
        ).to_have_url(self.products_list_page.INVENTORY_URL)

    def test_login_with_bad_user(self):
        # Log-in
        username = ConfigReader.read_config("login", "locked_out_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Sorry, this user has been locked out.")

    def test_login_with_unknown_user(self):
        # Log-in
        username = ConfigReader.read_config("login", "unknown_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username and password do not match any user in this service")

    def test_login_with_no_username(self):
        # Log-in
        username = ConfigReader.read_config("login", "no_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username is required")

    def test_login_with_no_password(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "no_password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Password is required")
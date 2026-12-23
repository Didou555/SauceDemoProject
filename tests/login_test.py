import allure
import pytest
from playwright.sync_api import expect

from tests.base_test import BaseTest
from utils.config import ConfigReader

USERS = (pytest.param("standard_username", marks=pytest.mark.smoke), "error_username",
         "problem_username", "performance_glitch_username")


@pytest.mark.regression
@allure.epic("SauceDemo")
@allure.feature("Login")
@allure.link("https://www.saucedemo.com/", name="SauceDemo")
class TestLogin(BaseTest):
    @allure.story("Successful login")
    @allure.title("Login with {username}")
    @allure.description("Log in with a valid user and check that the inventory page opens.")
    @pytest.mark.parametrize("username", USERS)
    def test_login(self, username):
        allure.dynamic.severity(
            allure.severity_level.CRITICAL if username == "standard_username"
            else allure.severity_level.NORMAL
        )
        username = ConfigReader.read_config("login", username)
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        expect(
            self.products_list_page.page,
            "The inventory page did not open after login",
        ).to_have_url(self.products_list_page.INVENTORY_URL)

    @allure.story("Login error messages")
    @allure.title("Login with a locked-out user shows an error")
    @allure.description("Log in as locked_out_user and check the 'locked out' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_bad_user(self):
        # Log-in
        username = ConfigReader.read_config("login", "locked_out_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Sorry, this user has been locked out.")

    @allure.story("Login error messages")
    @allure.title("Login with an unknown user shows an error")
    @allure.description("Log in with a user that does not exist and check the 'do not match' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_unknown_user(self):
        # Log-in
        username = ConfigReader.read_config("login", "unknown_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username and password do not match any user in this service")

    @allure.story("Login error messages")
    @allure.title("Login without a username shows an error")
    @allure.description("Log in with an empty username and check the 'Username is required' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_no_username(self):
        # Log-in
        username = ConfigReader.read_config("login", "no_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username is required")

    @allure.story("Login error messages")
    @allure.title("Login without a password shows an error")
    @allure.description("Log in with an empty password and check the 'Password is required' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_no_password(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "no_password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Password is required")
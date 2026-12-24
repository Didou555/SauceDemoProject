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

    @allure.story("Login error messages")
    @allure.title("Login with a wrong password shows an error")
    @allure.description("Log in with a valid user and a wrong password and check the 'do not match' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_wrong_password(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        self.login_page.login(username, "wrong_password")
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username and password do not match any user in this service")

    @allure.story("Login error messages")
    @allure.title("Login without username and password shows an error")
    @allure.description("Log in with an empty username and an empty password and check the 'Username is required' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_no_credentials(self):
        # Log-in
        username = ConfigReader.read_config("login", "no_username")
        password = ConfigReader.read_config("login", "no_password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username is required")

    @allure.story("Login error messages")
    @allure.title("The username is case sensitive")
    @allure.description("Log in with the standard username written in upper case and check the 'do not match' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_username_is_case_sensitive(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username").upper()
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username and password do not match any user in this service")

    @allure.story("Login error messages")
    @allure.title("The password is case sensitive")
    @allure.description("Log in with the password written in upper case and check the 'do not match' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_password_is_case_sensitive(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password").upper()
        self.login_page.login(username, password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username and password do not match any user in this service")

    @allure.story("Login error messages")
    @allure.title("Login with spaces around the username shows an error")
    @allure.description("Log in with the standard username surrounded by spaces and check the 'do not match' error message.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_with_spaces_around_username(self):
        # Log-in
        username = ConfigReader.read_config("login", "standard_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(f" {username} ", password)
        assert (self.login_page.get_text(self.login_page.ERROR_LOGIN_MSG)
                == "Epic sadface: Username and password do not match any user in this service")

    @allure.story("Login page")
    @allure.title("The password field is masked")
    @allure.description("Check that the password field is of type 'password' so the typed characters are hidden.")
    @allure.severity(allure.severity_level.MINOR)
    def test_password_field_is_masked(self):
        expect(
            self.login_page.get_locator(self.login_page.PASSWORD_FIELD),
            "The password field is not masked",
        ).to_have_attribute("type", "password")

    @allure.story("Login page")
    @allure.title("The login form elements are visible")
    @allure.description("Open the login page and check that the username field, the password field and the login button are visible.")
    @allure.severity(allure.severity_level.MINOR)
    def test_login_page_elements_are_visible(self):
        expect(self.login_page.get_locator(self.login_page.USERNAME_FIELD),
               "The username field is not visible").to_be_visible()
        expect(self.login_page.get_locator(self.login_page.PASSWORD_FIELD),
               "The password field is not visible").to_be_visible()
        expect(self.login_page.get_locator(self.login_page.LOGIN_BTN),
               "The login button is not visible").to_be_visible()

    @allure.story("Successful login")
    @allure.title("performance_glitch_user logs in within 15 seconds")
    @allure.description("Log in as performance_glitch_user and check that the inventory page opens within 15 seconds.")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_performance_glitch_user_within_timeout(self):
        # Log-in
        username = ConfigReader.read_config("login", "performance_glitch_username")
        password = ConfigReader.read_config("login", "password")
        self.login_page.login(username, password)
        expect(
            self.products_list_page.page,
            "The inventory page did not open within 15 seconds after login",
        ).to_have_url(self.products_list_page.INVENTORY_URL, timeout=15000)

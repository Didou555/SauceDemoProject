import allure
from pages.base_page import BasePage
from playwright.sync_api import Page


class LoginPage (BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    USERNAME_FIELD = "#user-name"
    PASSWORD_FIELD = "#password"
    LOGIN_BTN = "#login-button"
    ERROR_LOGIN_MSG = ".error-message-container"

    def login(self, username, password):
        # Manual step instead of @allure.step: the decorator would attach the
        # password as a step parameter in the report.
        with allure.step(f"Log in as {username}"):
            self.fill_text(self.USERNAME_FIELD, username)
            self.fill_text(self.PASSWORD_FIELD, password)
            self.click(self.LOGIN_BTN)

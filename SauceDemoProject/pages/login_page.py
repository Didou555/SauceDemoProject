from exercice1.pages.base_page import BasePage
from playwright.sync_api import Page


class LoginPage (BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    USERNAME_FIELD = "#user-name"
    PASSWORD_FIELD = "#password"
    LOGIN_BTN = "#login-button"

    def login(self, username, password):
        self.fill_text(self.USERNAME_FIELD, username)
        self.fill_text(self.PASSWORD_FIELD, password)
        self.click(self.LOGIN_BTN)
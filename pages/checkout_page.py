import allure
from playwright.sync_api import expect

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self,page):
        super().__init__(page)

    FIRST_NAME = "#first-name"
    LAST_NAME = "#last-name"
    POSTAL_CODE = "#postal-code"
    CANCEL_BTN = "#cancel"
    CONTINUE_BTN = "#continue"
    CHECKOUT_URL = "/checkout-step-one.html"

    @allure.step("Continue to the overview page")
    def click_continue(self):
        self.click(self.CONTINUE_BTN)

    @allure.step("Enter the first name {first_name}")
    def fill_first_name(self, first_name):
        self.fill_text(self.FIRST_NAME, first_name)
        expect(
            self.get_locator(self.FIRST_NAME),
            "BUG: the First Name field does not contain the entered value",
        ).to_have_value(first_name)

    @allure.step("Enter the last name {last_name}")
    def fill_last_name(self, last_name):
        self.fill_text(self.LAST_NAME, last_name)
        expect(
            self.get_locator(self.LAST_NAME),
            "BUG: the Last Name field does not contain the entered value",
        ).to_have_value(last_name)

    @allure.step("Enter the postal code {postal_code}")
    def fill_postal_code(self, postal_code):
        self.fill_text(self.POSTAL_CODE, postal_code)
        expect(
            self.get_locator(self.POSTAL_CODE),
            "BUG: the Postal Code field does not contain the entered value",
        ).to_have_value(postal_code)

    @allure.step("Cancel the checkout")
    def click_cancel(self):
        self.click(self.CANCEL_BTN)

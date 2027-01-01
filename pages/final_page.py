import allure
from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class FinalPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

    THANK_YOU_MESSAGE = ".complete-header"
    BACK_HOME_BTN = "#back-to-products"
    GENERATE_PDF_ORDER = "#generate-pdf-order"

    def get_thank_you_message(self):
        return self.get_text(self.get_locator(self.THANK_YOU_MESSAGE))

    @allure.step("Go back to the products list")
    def click_back_home(self):
        self.click(self.BACK_HOME_BTN)

    @allure.step("Verify that the order is completed")
    def verify_order_completed(self):
        expect(
            self.get_locator(self.THANK_YOU_MESSAGE),
            "BUG: the order was not completed after clicking Finish",
        ).to_have_text("Thank you for your order!")

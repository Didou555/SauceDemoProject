import allure
from playwright.sync_api import expect

from pages.base_page import BasePage


class OverviewPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    FINISH_BTN = "#finish"
    CANCEL_BTN = "#cancel"
    OVERVIEW_URL = "/checkout-step-two.html"

    @allure.step("Verify that the overview page is opened")
    def verify_page_opened(self):
        expect(
            self.page,
            "BUG: the overview page did not open after clicking Continue",
        ).to_have_url(self.OVERVIEW_URL)

    @allure.step("Finish the order")
    def click_finish(self):
        self.click(self.FINISH_BTN)

    @allure.step("Cancel from the overview page")
    def click_cancel(self):
        self.click(self.CANCEL_BTN)
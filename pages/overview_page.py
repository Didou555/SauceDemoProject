from playwright.sync_api import expect

from exercice1.pages.base_page import BasePage


class OverviewPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    FINISH_BTN = "#finish"
    CANCEL_BTN = "#cancel"
    OVERVIEW_URL = "https://www.saucedemo.com/checkout-step-two.html"

    def verify_page_opened(self):
        expect(
            self.page,
            "BUG: the overview page did not open after clicking Continue",
        ).to_have_url(self.OVERVIEW_URL)

    def click_finish(self):
        self.click(self.FINISH_BTN)

    def click_cancel(self):
        self.click(self.CANCEL_BTN)
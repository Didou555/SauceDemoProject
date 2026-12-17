from playwright.sync_api import Page, Locator


class BasePage:
    """ Wrapper for Playwright operations """

    def __init__(self, page: Page):
        self.page = page

    def click(self, locator) -> None:
        if isinstance(locator, Locator):
            locator.highlight()
            locator.click()
        else:
            self.page.locator(locator).highlight()
            self.page.locator(locator).click()

    def fill_text(self, locator, txt: str) -> None:
        self.page.locator(locator).highlight()
        self.page.locator(locator).fill(txt)

    def get_text(self, locator) -> str:
        if isinstance(locator, Locator):
            return locator.inner_text()
        return self.page.locator(locator).inner_text()

    @staticmethod
    def range_list_count(_list):
        return range(_list.count())

    @staticmethod
    def get_nth(locator, index):
            return locator.nth(index)

    def get_locator(self, locator):
        return self.page.locator(locator)

    @staticmethod
    def get_child(parent, selector):
        return parent.locator(selector)

    def url_page(self):
        return self.page.url
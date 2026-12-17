from playwright.sync_api import Page, Locator


class BasePage:
    """ Wrapper for Playwright operations """

    def __init__(self, page: Page):
        self.page = page

    def _loc(self, locator) -> Locator:
        """Accept either a selector string or a Locator."""
        if isinstance(locator, Locator):
            return locator
        return self.page.locator(locator)

    def click(self, locator) -> None:
        self._loc(locator).click()

    def fill_text(self, locator, txt: str) -> None:
        self._loc(locator).fill(txt)

    def get_text(self, locator) -> str:
        return self._loc(locator).inner_text()

    @staticmethod
    def range_list_count(_list):
        # count() does not auto-wait: wait for the list to be rendered first,
        # otherwise it returns 0 and the caller silently loops over nothing.
        _list.first.wait_for()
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

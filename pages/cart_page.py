import allure

from pages.base_page import BasePage
from playwright.sync_api import Page


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    REMOVE_BTN = ".cart_button"
    CONTINUE_SHOPPING_BTN = "#continue-shopping"
    CHECKOUT_BTN = "#checkout"
    CART_ITEM_LABEL = ".cart_item_label"
    INVENTORY_ITEM_NAME = ".inventory_item_name"

    @allure.step("Remove {product_name} from the cart")
    def remove_product_from_cart(self, product_name):
        products_list = self.get_locator(self.CART_ITEM_LABEL)
        for i in self.range_list_count(products_list):
            product = self.get_nth(products_list, i)
            name = self.get_child(product, self.INVENTORY_ITEM_NAME)
            remove_product = self.get_child(product, self.REMOVE_BTN)
            if self.get_text(name) == product_name:
                self.click(remove_product)
                break

    @allure.step("Continue shopping")
    def continue_shopping_cart(self):
        self.click(self.CONTINUE_SHOPPING_BTN)

    @allure.step("Start the checkout")
    def checkout_cart(self):
        self.click(self.CHECKOUT_BTN)

    @allure.step("Count the products in the cart")
    def number_products_in_cart(self):
        return self.get_locator(self.CART_ITEM_LABEL).count()



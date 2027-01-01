import allure
from playwright.sync_api import Page
from pages.base_page import BasePage


class ProductListPage (BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

    INVENTORY_ITEM_NAME = ".inventory_item_name "
    ADD_TO_CART = ".btn_inventory"
    INVENTORY_ITEM_DESCRIPTION = ".inventory_item_description"
    LINK_TO_CART = ".shopping_cart_link"
    INVENTORY_URL = "/inventory.html"

    @allure.step("Open the details page of {product_name}")
    def go_to_product_details_page(self, product_name):
        products_list = self.get_locator(self.INVENTORY_ITEM_DESCRIPTION)
        for i in self.range_list_count(products_list):
            product = self.get_nth(products_list, i)
            name = self.get_child(product, self.INVENTORY_ITEM_NAME)
            go_to_product_details_page = self.get_child(product, self.INVENTORY_ITEM_NAME)
            if self.get_text(name) == product_name:
                self.click(go_to_product_details_page)
                break

    @allure.step("Add {product_name} to the cart from the products list")
    def add_to_cart(self, product_name):
        products_list = self.get_locator(self.INVENTORY_ITEM_DESCRIPTION)
        for i in self.range_list_count(products_list):
            product = self.get_nth(products_list, i)
            name = self.get_child(product, self.INVENTORY_ITEM_NAME)
            add_to_cart = self.get_child(product, self.ADD_TO_CART)
            if self.get_text(name) == product_name:
                self.click(add_to_cart)
                break

    def first_product_cart_button(self):
        """Locator of the 'Add to cart' / 'Remove' button of the first product of the list."""
        first_product = self.get_nth(self.get_locator(self.INVENTORY_ITEM_DESCRIPTION), 0)
        return self.get_child(first_product, self.ADD_TO_CART)

    @allure.step("Go to the cart")
    def go_to_cart(self):
        self.click(self.LINK_TO_CART)
import allure

from pages.base_page import BasePage


class ProductDetailsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

    ADD_TO_CART = "#add-to-cart"
    REMOVE_PRODUCT_FROM_CART = "#remove"
    BACK_TO_PRODUCTS_LIST = "#back-to-products"

    @allure.step("Add the product to the cart from its details page")
    def click_add_to_cart(self):
        self.click(self.ADD_TO_CART)

    @allure.step("Remove the product from the cart from its details page")
    def click_remove_from_cart(self):
        self.click(self.REMOVE_PRODUCT_FROM_CART)

    @allure.step("Go back to the products list")
    def click_back_to_products(self):
        self.click(self.BACK_TO_PRODUCTS_LIST)
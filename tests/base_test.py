from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.final_page import FinalPage
from pages.login_page import LoginPage
from pages.overview_page import OverviewPage
from pages.product_details_page import ProductDetailsPage
from pages.product_list_page import ProductListPage


class BaseTest:
    cart_page: CartPage
    login_page: LoginPage
    checkout_page: CheckoutPage
    overview_page: OverviewPage
    product_details_page: ProductDetailsPage
    products_list_page: ProductListPage
    final_page: FinalPage
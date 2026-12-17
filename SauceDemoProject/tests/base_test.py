from exercice1.pages.cart_page import CartPage
from exercice1.pages.checkout_page import CheckoutPage
from exercice1.pages.final_page import FinalPage
from exercice1.pages.login_page import LoginPage
from exercice1.pages.overview_page import OverviewPage
from exercice1.pages.product_details_page import ProductDetailsPage
from exercice1.pages.product_list_page import ProductListPage


class BaseTest:
    cart_page: CartPage
    login_page: LoginPage
    checkout_page: CheckoutPage
    overview_page: OverviewPage
    product_details_page: ProductDetailsPage
    products_list_page: ProductListPage
    final_page: FinalPage
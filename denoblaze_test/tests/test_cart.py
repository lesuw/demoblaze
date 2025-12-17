from pages.main_page import MainPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_add_to_cart(driver):
    main = MainPage(driver)
    main.open_product()

    product = ProductPage(driver)
    product.add_to_cart()

    cart = CartPage(driver)
    driver.get("https://www.demoblaze.com/cart.html")
    assert cart.TOTAL_PRICE is not None

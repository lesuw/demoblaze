from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    PLACE_ORDER = (By.XPATH, "//button[text()='Place Order']")
    TOTAL_PRICE = (By.ID, "totalp")

    def place_order(self):
        self.click(self.PLACE_ORDER)

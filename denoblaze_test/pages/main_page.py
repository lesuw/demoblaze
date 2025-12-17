from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MainPage(BasePage):
    PRODUCTS = (By.CLASS_NAME, "card-title")
    CART_LINK = (By.ID, "cartur")

    def open_product(self, index=0):
        self.driver.find_elements(*self.PRODUCTS)[index].click()

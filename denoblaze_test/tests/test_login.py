from pages.login_page import LoginPage

def test_login_elements_exist(driver):
    login_page = LoginPage(driver)
    assert login_page.LOGIN_BTN is not None

def test_login(driver):
    login_page = LoginPage(driver)
    login_page.open_login_modal()
    login_page.login("testuser", "testpassword")

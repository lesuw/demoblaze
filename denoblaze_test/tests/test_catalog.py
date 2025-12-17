from pages.main_page import MainPage

def test_open_product(driver):
    main_page = MainPage(driver)
    main_page.open_product()
    assert "prod.html" in driver.current_url

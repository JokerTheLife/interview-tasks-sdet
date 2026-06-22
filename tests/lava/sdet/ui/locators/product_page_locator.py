from selenium.webdriver.common.by import By


class ProductPageLocator:
    TITLE = (By.CSS_SELECTOR, ".title")
    SORT_DROPDOWN = (By.CSS_SELECTOR, ".product_sort_container")
    INVENTORY_ITEMS = (By.XPATH, "//div[@class='inventory_item']")

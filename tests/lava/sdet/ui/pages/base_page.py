from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait as Wait


class BasePage:
    def __init__(self, driver, url):
        self.driver = driver
        self.url = url

    def open(self):
        """Открыть страницу"""
        self.driver.get(self.url)

    def element_is_visible(self, locator, timeout=10):
        """Дождаться загрузки элемента"""
        return Wait(self.driver, timeout).until(ec.visibility_of_element_located(locator))

    def element_to_be_clickable(self, locator, timeout=10):
        """Дождаться загрузки элемента"""
        return Wait(self.driver, timeout).until(ec.element_to_be_clickable(locator))

    def elements_are_visible(self, locator, timeout=5):
        """Дождаться загрузки всех элементов"""
        return Wait(self.driver, timeout).until(ec.visibility_of_all_elements_located(locator))

from tests.lava.sdet.ui.pages.product_page import ProductsPage
from tests.lava.sdet.ui.pages.base_page import BasePage
from tests.lava.sdet.ui.locators.login_page_locator import LoginPageLocator as Locator


class FormPage(BasePage):
    def login_as(self, username: str, password: str):
        self.element_is_visible(Locator.USERNAME_INPUT).send_keys(username)
        self.element_is_visible(Locator.PASSWORD_INPUT).send_keys(password)
        self.element_is_visible(Locator.LOGIN_BUTTON).click()

        return ProductsPage(driver=self.driver, url=self.url)


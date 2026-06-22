from io import UnsupportedOperation

from pages.base_page import BasePage

"""
Page Object оформления заказа (шаги checkout).

ЗАГОТОВКА (нужна для сценария 2). Объявите локаторы и допишите методы
по образцу LoginPage.
"""


class CheckoutPage(BasePage):
    def fill_info(self, firstName: str, lastName: str, postalCode: str):
        """Шаг 1: заполнить данные покупателя и продолжить."""
        # TODO: объявите локаторы полей и кнопки continue, заполните и продолжите.
        raise UnsupportedOperation("Реализуйте fill_info.")

    def finish(self):
        """Шаг 2: завершить оформление заказа."""
        # TODO: объявите локатор кнопки finish и нажмите её.
        raise UnsupportedOperation("Реализуйте finish.")

    def complete_header(self):
        """Заголовок страницы подтверждения заказа."""
        # TODO: объявите локатор заголовка подтверждения и верните его.
        raise UnsupportedOperation("Реализуйте complete_header.")

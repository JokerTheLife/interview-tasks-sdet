from io import UnsupportedOperation

from tests.lava.sdet.ui.pages.base_page import BasePage


class FormPage(BasePage):
    def cart_items(self):
        """Позиции в корзине."""
        # TODO: объявите локатор позиций корзины и верните коллекцию.
        raise UnsupportedOperation("Реализуйте cart_items.")

    def checkout(self):
        """Перейти к оформлению заказа."""
        # TODO: объявите локатор кнопки checkout и выполните переход.
        raise UnsupportedOperation("Реализуйте checkout.")
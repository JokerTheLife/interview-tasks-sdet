from io import UnsupportedOperation

from selenium.webdriver.support.select import Select

from tests.lava.sdet.ui.locators.product_page_locator import ProductPageLocator as Locator
from tests.lava.sdet.ui.pages.base_page import BasePage

"""
Page Object страницы со списком товаров (после успешного логина).

Часть методов уже реализована (используются в примере логина), часть —
ЗАГОТОВКИ для вашего сценария: объявите локаторы и допишите тела методов
по образцу LoginPage. Реализуйте только то, что нужно вашему сценарию.
"""


class ProductsPage(BasePage):
    """
     Сортирует товары на странице по выбранному критерию.

     Сортировка: значения value — "az", "za", "lohi", "hilo".

     Нюанс: saucedemo использует React‑управляемый <select>, и обычный
     selectOptionByValue меняет значение, но не всегда триггерит обработчик
     onChange. Поэтому выставляем значение нативным сеттером и явно отправляем
     событие change.

     Args:
         sort_type (str): тип сортировки, допустимые значения:
             * "az" — по имени (A → Z);
             * "za" — по имени (Z → A);
             * "lohi" — по цене (низкая → высокая);
             * "hilo" — по цене (высокая → низкая).

     Raises:
         ValueError: если передан недопустимый тип сортировки.
         NoSuchElementException: если элемент сортировки не найден.
    """

    def sort_by(self, value: str):
        sort_dropdown = self.element_is_visible(Locator.SORT_DROPDOWN)
        select = Select(sort_dropdown)

        select.select_by_value(value)  # Name (A to Z)

    def search_title(self):
        return self.element_is_visible(Locator.TITLE)

    def search_inventory_items(self):
        return self.elements_are_visible(Locator.INVENTORY_ITEMS)

    # ----- ЗАГОТОВКИ: реализуйте те методы, что нужны вашему сценарию ----------

    def add_to_cart(product_name: str):
        """Сценарий 1: добавить товар в корзину по названию (например, "Sauce Labs Backpack")."""
        # TODO: объявите локатор и реализуйте добавление в корзину.
        raise UnsupportedOperation("Реализуйте add_to_cart.")

    def cart_badge(self):
        """Сценарий 1: счётчик (badge) количества товаров в корзине."""
        # TODO: объявите локатор бейджа корзины и верните его.
        raise UnsupportedOperation("Реализуйте cart_badge.")

    def open_cart(self):
        """Сценарий 2: перейти в корзину."""
        # TODO: объявите локатор ссылки на корзину и выполните переход.
        raise UnsupportedOperation("Реализуйте open_cart.")

    def item_prices(self):
        """Сценарий 3: цены товаров (для проверки порядка сортировки)."""
        # TODO: объявите локатор цен и верните коллекцию.
        raise UnsupportedOperation("Реализуйте item_prices.")

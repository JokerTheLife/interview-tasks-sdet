from io import UnsupportedOperation

import pytest

from tests.lava.sdet.ui.helpers.browser import open_page
from .pages.login_page import FormPage as LoginPage

"""
UI/E2E часть (Selenium) для демо‑магазина https://www.saucedemo.com/

В очном формате достаточно реализовать ОДИН сценарий из приведённых ниже (на выбор).
Ниже дан рабочий пример (успешный логин).

Помимо самого теста нужно дописать Page Object под ваш сценарий:
* В пакете `...ui.pages` класс `LoginPage` реализован полностью как образец.
* Нужные методы в `product_page` / `cart_page` / `checkout_page` — это заготовки:
  * объявите локаторы;
  * допишите тела методов по образцу `LoginPage`.

По умолчанию тесты идут в локальном headless‑браузере. Для запуска:
    pytest tests/lava/sdet/ui/sauce_demo_test.py

Учётные данные:
    username: 'standard_user'
    password: 'secret_sauce'
"""

BASE_URL = "https://www.saucedemo.com/"


class TestSauceDemo:
    # ----- РАБОЧИЙ ПРИМЕР (трогать не нужно) -----------------------------------
    def test_successful_login_shows_products(self, driver):
        """[пример] Успешный логин показывает каталог товаров"""

        page = open_page(driver, BASE_URL, LoginPage)
        products_page = page.login_as("standard_user", "secret_sauce")

        assert products_page.search_title().text == "Products"
        assert products_page.search_inventory_items().__len__() > 0

    # ----- ВЫБЕРИТЕ И РЕАЛИЗУЙТЕ ОДИН ИЗ СЦЕНАРИЕВ (снимите @Disabled) ----------

    @pytest.mark.skip("Сценарий 1: реализуйте и уберите @pytest.mark.skip")
    def test_adding_product_updates_cart_badge(self):
        """"[сценарий 1] Добавление товара в корзину обновляет счётчик"""
        raise UnsupportedOperation("Реализуйте сценарий 1.")

    @pytest.mark.skip("Сценарий 2: реализуйте и уберите @pytest.mark.skip")
    def test_checkout_happy_path(self):
        """[сценарий 2] Полный checkout завершается подтверждением заказа"""
        raise UnsupportedOperation("Реализуйте сценарий 2.")

    @pytest.mark.skip("Сценарий 3: реализуйте и уберите @Disabled")
    def test_sorting_by_price_low_to_high(self, driver):
        """[сценарий 3] Сортировка по цене (low to high) упорядочивает товары"""

        raise UnsupportedOperation("Реализуйте сценарий 3.")

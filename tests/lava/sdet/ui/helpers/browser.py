from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from tests.lava.sdet.ui.pages.base_page import BasePage

driver_service = Service(ChromeDriverManager().install())


def open_page(driver, url, page_class=None):
    """Открытие страницы с возможностью указания класса страницы"""
    if page_class is None:
        page = BasePage(url=url, driver=driver)
    else:
        page = page_class(url=url, driver=driver)
    page.open()
    return page


def create_driver():
    from selenium import webdriver
    options = Options()
    options.add_argument("--headless")  # включаем headless-режим
    options.add_argument("--no-sandbox")  # важно для CI/CD (например, GitLab CI)
    options.add_argument("--disable-dev-shm-usage")  # обходит проблемы с памятью
    options.add_argument("--window-size=1920,1080")  # задаём размер окна
    options.add_argument("--disable-gpu")  # отключаем GPU (рекомендуется)

    driver = webdriver.Chrome(options=options, service=driver_service)

    return driver

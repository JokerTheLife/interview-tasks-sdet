# SDET — interview

Стек:

- **Python**
- **Pytest**
- **Selenium** (UI / E2E)

---

## Требования к окружению

- **Python 3.13+**
- Git

Установка зависимостей 

```bash 
pip install -r requirements.txt
```

---

## Структура проекта

```
.
├── main/lava/sdet/katas/
    │   ├── palindromes.py         # Часть 1, вариант A
    │   ├── roman_numerals.py      # Часть 1, вариант B
    │   └── order_calculator.py    # Часть 1, вариант C
    └── tests/lava/sdet/
        ├── conftest.py            # файл с фикстурами для тестов
        ├── api/
        │   ├── post_test.py        # api test для эндпоинта /posts
        │   └── validation.py       # методы для валидации json схем ответов api
        ├── schemas/                # json схемы ответов от энпоинтов
        ├── katas/                  # стартовые unit-тесты к вариантам A/B/C
        └── ui/
            ├── helpers/
            │   └── browser.py      # конфигурация Selenium (+ опц. Selenoid)
            ├── pages/              # готовые Page Object'ы (Login/Products/Cart/Checkout)
            ├── locators/           # готоыве Locators'ы
            └── sauce_demo_test.py  # UI-сценарии на выбор
```

---

## Быстрый старт

### 1. Проверка окружения

```bash
pytest tests/lava/sdet/katas/setup_smoke_test.py
```

### 2. Часть 1 — программирование + unit-тесты (одна задача на выбор)

```bash
pytest tests/lava/sdet/katas/oreder_calculator_test.py
pytest tests/lava/sdet/katas/palindrom_test.py
pytest tests/lava/sdet/katas/roman_numerals_test.py
```

Запустить все unit-тесты сразу: `pytest tests/lava/sdet/katas/`

### 3. Часть 2 — UI-тест на Selenium (один сценарий на выбор)

Локальный браузер (по умолчанию Chrome headless — нужен установленный Chrome):

```bash
pytest tests/lava/sdet/ui/sauce_demo_test.py"
```

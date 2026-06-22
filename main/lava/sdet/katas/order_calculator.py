from dataclasses import dataclass
from decimal import Decimal
from io import UnsupportedOperation
from typing import List

"""
    Задача C («Деньги / бизнес‑правила»).

    Рассчитывает итоговую сумму заказа со скидками. Все денежные вычисления
    выполняются через Decimal (не float/double).

    Правила:
        1. Стоимость строки = unit_price × quantity.
        2. Оптовая скидка: если quantity >= 5, на эту строку применяется скидка 10%.
        3. Скидка на заказ: если сумма всех строк (после оптовых скидок) ≥ 100.00,
           то на весь заказ дополнительно применяется скидка 5%.
        4. Итог округляется до 2 знаков после запятой по правилу ROUND_HALF_UP.
        5. Валидация: при quantity <= 0 или unit_price < 0 выбрасывается ValueError
           (аналог IllegalArgumentException).
        6. Пустой список → возвращается 0.00.

    Пример расчёта:
        Строка: unit_price=25.00, quantity=5
        - базовая стоимость:        25.00 × 5 = 125.00
        - оптовая скидка 10%:       125.00 × 0.90 = 112.50
        - скидка заказа 5% (≥100):  112.50 × 0.95 = 106.875
        - итог (ROUND_HALF_UP, 2 знака): 106.88

    Args:
        lines (List[OrderLine]): список позиций заказа. Каждая позиция должна содержать:
            - name (str): название позиции;
            - unit_price (Decimal): цена за единицу товара;
            - quantity (int): количество единиц товара.

    Returns:
        Decimal: итоговая сумма заказа после применения всех скидок, округлённая
        до 2 знаков после запятой по правилу ROUND_HALF_UP.

    Raises:
        ValueError: если в какой‑либо позиции:
            - quantity <= 0;
            - unit_price < 0.

    Примеры:
        >>> from decimal import Decimal
        >>> lines = [OrderLine("Товар", Decimal('25.00'), 5)]
        >>> total(lines)
        Decimal('106.88')

        >>> total([])  # пустой список
        Decimal('0.00')

        >>> lines_invalid = [OrderLine("Товар", Decimal('-10.00'), 3)]
        >>> total(lines_invalid)
        Traceback (most recent call last):
            ...
        ValueError: unit_price должно быть >= 0

        >>> lines_invalid2 = [OrderLine("Товар", Decimal('10.00'), 0)]
        >>> total(lines_invalid2)
        Traceback (most recent call last):
            ...
        ValueError: quantity должно быть > 0
"""


class OrderCalculator:
    @dataclass
    class OrderLine:
        name: str
        unit_price: Decimal
        quantity: int
        """
        Строка заказа
            :param name название позиции
            :param unitPrice цена за единицу
            :param quantity  количество
        """

        def __post_init__(self):
            # Валидация на None
            for field_name, value in [
                ('name', self.name),
                ('unit_price', self.unit_price)
            ]:
                if value is None:
                    raise ValueError(f"{field_name} не может быть None")

    def total(self, lines: List[OrderLine]) -> Decimal:
        raise UnsupportedOperation("Не реализовано — это часть задания.")

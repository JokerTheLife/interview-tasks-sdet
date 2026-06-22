from io import UnsupportedOperation

"""
    Задача B («Алгоритм»).

    Переводит целое число в римскую запись.

    Правила:
        1. Поддерживаемый диапазон: 1..3999 включительно.
        2. Используются символы:
            - I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000;
            - «вычитающие» формы: IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900.
        3. Число вне диапазона 1..3999 вызывает ValueError (аналог IllegalArgumentException).

    Примеры преобразования:
        - 4 → "IV"
        - 9 → "IX"
        - 58 → "LVIII"
        - 1994 → "MCMXCIV"
        - 3999 → "MMMCMXCIX"

    Args:
        num (int): целое число для преобразования в римскую запись. Должно находиться
            в диапазоне от 1 до 3999 включительно.


    Returns:
        str: строка с римским представлением числа.

    Raises:
        ValueError: если число находится вне диапазона 1..3999.

    Примеры:
        >>> to_roman(4)
        'IV'
        >>> to_roman(9)
        'IX'
        >>> to_roman(58)
        'LVIII'
        >>> to_roman(1994)
        'MCMXCIV'
        >>> to_roman(3999)
        'MMMCMXCIX'
        >>> to_roman(0)
        Traceback (most recent call last):
            ...
        ValueError: Число должно быть в диапазоне 1..3999, получено: 0
        >>> to_roman(4000)
        Traceback (most recent call last):
            ...
        ValueError: Число должно быть в диапазоне 1..3999, получено: 4000
        >>> to_roman(-5)
        Traceback (most recent call last):
            ...
        ValueError: Число должно быть в диапазоне 1..3999, получено: -5
    """


class RomanNumerals:
    def to_roman(self, string: int) -> str:
        raise UnsupportedOperation("Не реализовано — это часть задания.")
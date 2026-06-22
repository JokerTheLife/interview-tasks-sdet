from io import UnsupportedOperation

"""
    Задача A («Строки»).

    Проверяет, является ли строка палиндромом, без учёта регистра и игнорируя
    все символы, кроме букв и цифр.

    Правила:
        * "A man, a plan, a canal: Panama" → True;
        * "Argentina" → False;
        * пустая строка или строка из одних разделителей (например, ", . !") → True;
        * None → вызывает ValueError (аналог IllegalArgumentException).

    Args:
        s (str): входная строка для проверки.

    Returns:
        bool: True, если строка является палиндромом (с учётом правил), иначе False.

    Raises:
        ValueError: если входная строка равна None.

    Примеры:
        >>> is_palindrome("A man, a plan, a canal: Panama")
        True
        >>> is_palindrome("Argentina")
        False
        >>> is_palindrome(", . !")
        True
        >>> is_palindrome("")
        True
        >>> is_palindrome(None)
        Traceback (most recent call last):
            ...
        ValueError: Входная строка не может быть None
"""


class Palindromes:
    def is_palindrome(self, string: str):
        raise UnsupportedOperation("Не реализовано — это часть задания.")
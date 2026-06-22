from main.lava.sdet.katas.roman_numerals import RomanNumerals


class TestRomanNumerals:
    def test_converts_composite_number(self):
        palindromes = RomanNumerals()
        assert palindromes.to_roman(58) == "LVIII"

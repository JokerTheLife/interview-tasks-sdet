from main.lava.sdet.katas.palindromes import Palindromes


class TestPalindromes:
    def test_detects_palindrome_ignoring_punctuation_and_case(self):
        palindromes = Palindromes()
        assert palindromes.is_palindrome("A man, a plan, a canal: Panama")

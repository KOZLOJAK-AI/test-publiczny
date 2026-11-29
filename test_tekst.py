import unittest

from tekst import odwroc


class TestTekst(unittest.TestCase):
    def test_odwroc_zwykly_napis(self):
        self.assertEqual(odwroc("abc"), "cba")

    def test_odwroc_pusty_napis(self):
        self.assertEqual(odwroc(""), "")

    def test_odwroc_jeden_znak(self):
        self.assertEqual(odwroc("a"), "a")

    def test_odwroc_spacje_i_polskie_znaki(self):
        self.assertEqual(odwroc("zażółć gęślą"), "ąlśęg ćłóżaz")


if __name__ == "__main__":
    unittest.main()

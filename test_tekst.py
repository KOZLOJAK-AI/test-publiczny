import unittest

from tekst import czy_palindrom, odwroc


class TestTekst(unittest.TestCase):
    def test_odwroc_zwykly_napis(self):
        self.assertEqual(odwroc("abc"), "cba")

    def test_odwroc_pusty_napis(self):
        self.assertEqual(odwroc(""), "")

    def test_odwroc_jeden_znak(self):
        self.assertEqual(odwroc("a"), "a")

    def test_odwroc_spacje_i_polskie_znaki(self):
        self.assertEqual(odwroc("zażółć gęślą"), "ąlśęg ćłóżaz")

    def test_palindrom_zdanie_ze_spacjami_i_wielkimi_literami(self):
        self.assertTrue(czy_palindrom("Kobyła ma mały bok"))

    def test_palindrom_wielkosc_liter(self):
        self.assertTrue(czy_palindrom("Ala"))

    def test_nie_palindrom(self):
        self.assertFalse(czy_palindrom("abc"))

    def test_palindrom_pusty_napis(self):
        self.assertTrue(czy_palindrom(""))

    def test_palindrom_jeden_znak(self):
        self.assertTrue(czy_palindrom("a"))


if __name__ == "__main__":
    unittest.main()

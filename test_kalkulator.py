import unittest

from kalkulator import dodaj, mnozenie, odejmij, podziel


class TestKalkulator(unittest.TestCase):
    def test_dodaj(self):
        self.assertEqual(dodaj(2, 3), 5)

    def test_odejmij(self):
        self.assertEqual(odejmij(5, 3), 2)

    def test_mnozenie(self):
        self.assertEqual(mnozenie(4, 3), 12)

    def test_podziel(self):
        self.assertEqual(podziel(6, 3), 2)

    def test_podziel_przez_zero(self):
        with self.assertRaises(ValueError) as ctx:
            podziel(1, 0)
        self.assertEqual(str(ctx.exception), "Nie można dzielić przez zero.")


if __name__ == "__main__":
    unittest.main()

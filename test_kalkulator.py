import unittest

from kalkulator import dodaj, odejmij


class TestKalkulator(unittest.TestCase):
    def test_dodaj(self):
        self.assertEqual(dodaj(2, 3), 5)

    def test_odejmij(self):
        self.assertEqual(odejmij(5, 3), 2)


if __name__ == "__main__":
    unittest.main()

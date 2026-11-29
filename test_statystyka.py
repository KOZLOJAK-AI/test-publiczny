import unittest

from statystyka import srednia


class TestStatystyka(unittest.TestCase):
    def test_srednia(self):
        self.assertEqual(srednia([2, 4, 6]), 4)

    def test_srednia_ulamki(self):
        self.assertAlmostEqual(srednia([0.1, 0.2, 0.3]), 0.2)

    def test_srednia_pusta_lista(self):
        with self.assertRaises(ValueError) as ctx:
            srednia([])
        self.assertEqual(str(ctx.exception), "Lista nie może być pusta")


if __name__ == "__main__":
    unittest.main()

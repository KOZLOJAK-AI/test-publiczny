import unittest

from statystyka import srednia


class TestStatystyka(unittest.TestCase):
    def test_srednia(self):
        self.assertEqual(srednia([2, 4, 6]), 4)


if __name__ == "__main__":
    unittest.main()

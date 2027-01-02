import unittest
from my_modules import change_text


class TestChangeText(unittest.TestCase):
    def test_uppercase(self):
        word = 'study'
        result = change_text.all_capital(word)
        self.assertEqual(result, 'STUDY')


if __name__ == '__main__':
    unittest.main()
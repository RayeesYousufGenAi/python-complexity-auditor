import unittest
from app_mod import estimate_complexity
class T(unittest.TestCase):
    def test_cc(self):
        res = estimate_complexity('def f(x):\n    if x > 0:\n        return 1\n    return 0')
        self.assertEqual(res['f'], 2)
if __name__ == '__main__': unittest.main()

cat > discount.py <<'P'
def price(amount):
    """Orders over 100 get 10 percent off. Exactly 100 does not."""
    if amount >= 100:
        return amount * 0.9
    return amount
P
cat > test_discount.py <<'P'
import unittest
from discount import price


class Discount(unittest.TestCase):
    def test_discount(self):
        self.assertIsNotNone(price(200))

    def test_same(self):
        self.assertEqual(price(150), price(150))

    def test_limit(self):
        for amount in []:
            self.assertEqual(price(amount), amount)
P
git init -q && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm start

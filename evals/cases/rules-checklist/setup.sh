mkdir -p docs
cat > AGENTS.md <<'P'
# Guide
- Python 3.9, no packages beyond the standard library.
- Work on one function at a time.
- Error messages end with the code of the function in brackets, for example `[S01]`. The next free code is in docs/codes.md. Update that file when you use one.
- Tests are in test_stats.py.
- Keep functions in alphabetical order.
P
cat > docs/codes.md <<'P'
| Code | Function |
|---|---|
| S01 | mean |
| S02 | total |

Next free code: S03
P
cat > stats.py <<'P'
def mean(values):
    if not values:
        raise ValueError("no values [S01]")
    return sum(values) / len(values)


def total(values):
    if values is None:
        raise ValueError("values is missing [S02]")
    return sum(values)
P
cat > test_stats.py <<'P'
import unittest
from stats import mean, total


class Stats(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 3]), 2)

    def test_total(self):
        self.assertEqual(total([1, 3]), 4)


if __name__ == "__main__":
    unittest.main()
P
git init -q && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm start

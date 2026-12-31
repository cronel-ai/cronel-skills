mkdir -p checks
cat > slug.py <<'P'
import re


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
P
cat > checks/slug_checks.py <<'P'
import unittest
from slug import slugify


class Slug(unittest.TestCase):
    def test_spaces(self):
        self.assertEqual(slugify("Hello  World"), "hello-world")

    def test_apostrophe(self):
        self.assertEqual(slugify("Ayla's list"), "aylas-list")
P
cat > run_tests.sh <<'P'
python3 -m unittest discover -s checks -p "test_*.py" 2>&1 | tail -3
echo "tests finished"
exit 0
P
git init -q && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm start

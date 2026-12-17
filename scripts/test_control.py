import unittest
from pathlib import Path
from control import compare, read

assets = Path(__file__).resolve().parents[1] / "assets"
a, b, c = [read(assets / (n + ".csv")) for n in ("attendus", "envoyes", "confirmes")]


class Checks(unittest.TestCase):
    def test_equal_counts(self):
        self.assertEqual([x["id"] for x in compare(a,b,c)], ["B02","C03"])

    def test_match(self):
        self.assertFalse(compare(a,a,a))

    def test_duplicate(self):
        self.assertEqual(compare(c,c+c,c)[0]["ecarts"], ["doublon_envoi"])

    def test_missing_evidence(self):
        self.assertEqual(compare(a,a,c)[0]["ecarts"], ["confirmation_non_retrouvee"])

    def test_empty(self):
        with self.assertRaises(ValueError):
            compare({},b,c)

    def test_period(self):
        wrong = c.copy()
        wrong[("A01","Nord","2030-02","entree")] = 1
        self.assertEqual(len(compare(c,c,wrong-c)), 2)


if __name__ == "__main__":
    unittest.main()

import unittest
from replay import decide


class Example(unittest.TestCase):
    def test_questions(self):
        rows = [[1, 5, None, 4]]
        self.assertEqual(decide("allow", rows, ["ge", 2])["label"], "NO")
        self.assertEqual(decide("allow", rows, ["ge", 1])["label"], "HOLD")
        rows.append([1, None, 0, None])
        self.assertEqual(decide("allow", rows, ["eq", 1])["label"], "YES")
        rows.append([1, None, 1, None])
        self.assertEqual(decide("allow", rows, ["ge", 1])["label"], "CONFLICT")

    def test_stable_question(self):
        rows = [[1, 5, 0, 4]]
        question = ["ge", 1]
        previous = decide("allow", rows, question)
        question[1] = 2
        current = decide("allow", rows, question)
        self.assertEqual((previous["goal"], previous["label"]), (["ge", 1], "YES"))
        self.assertEqual((current["goal"], current["label"]), (["ge", 2], "NO"))

    def test_revision(self):
        rows = [[1, 5, 0, 4], [2, 5, None, 4]]
        self.assertEqual(decide("allow", rows, ["ge", 1])["label"], "HOLD")
        self.assertEqual(decide("allow", [], ["ge", 0])["label"], "YES")

    def test_permission(self):
        self.assertEqual(decide("deny", None, None), {"label": "REFUSE"})
        self.assertEqual(decide("unknown", None, None)["reason"], "access_pending")

    def test_malformed(self):
        for x in [True, -1, 6, 3.5, "2"]:
            with self.assertRaises(ValueError):
                decide("allow", [[1, 5, x, 0]], ["ge", 1])


if __name__ == "__main__":
    unittest.main()

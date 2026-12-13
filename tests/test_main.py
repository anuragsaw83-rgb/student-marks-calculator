import unittest
from main import calculate_result


class TestMarksCalculator(unittest.TestCase):
    def test_high_score(self):
        result = calculate_result([95, 90, 92, 88, 96])
        self.assertEqual(result["grade"], "A+")
        self.assertEqual(result["status"], "PASS")
        self.assertAlmostEqual(result["percentage"], 92.2)

    def test_regular_pass(self):
        result = calculate_result([60, 65, 70, 55, 80])
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["grade"], "C")

    def test_one_subject_failed(self):
        result = calculate_result([80, 75, 20, 90, 85])
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["grade"], "F")

    def test_reject_out_of_range_marks(self):
        with self.assertRaises(ValueError):
            calculate_result([80, 75, 101])

    def test_reject_empty_marks(self):
        with self.assertRaises(ValueError):
            calculate_result([])


if __name__ == "__main__":
    unittest.main()

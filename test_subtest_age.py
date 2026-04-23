import unittest
from age import categorize_by_age

class TestCategorizeByAgeSubtest(unittest.TestCase):

    def test_child_age(self):
        for age in range(0, 9):  # 0 to 8
            with self.subTest(f"{age} is considered as a child."):
                self.assertEqual(categorize_by_age(age), "Child")

    def test_adult_age(self):
        for age in range(19, 66):
            with self.subTest(f"{age} is considered as an adult."):
                self.assertEqual(categorize_by_age(age), "Adult")

    def test_golden_age(self):
        for age in range(66, 151):
            with self.subTest(f"{age} is considered as golden age."):
                self.assertEqual(categorize_by_age(age), "Golden age")

if __name__ == "__main__":
    unittest.main(verbosity=2)
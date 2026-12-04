
import unittest

from password_engine import (
    analyze_password,
    calculate_entropy,
    estimate_crack_time
)


class TestPasswordEngine(unittest.TestCase):

    # Test 1: Empty password
    def test_empty_password(self):
        result = analyze_password("")

        self.assertEqual(result["strength"], "Not Rated")
        self.assertEqual(result["score"], 0)
        self.assertEqual(result["entropy"], 0.0)

    # Test 2: Common weak password
    def test_common_password(self):
        result = analyze_password("password123")

        self.assertEqual(result["strength"], "Weak")
        self.assertIn(
            "This is a commonly used password.",
            result["warnings"]
        )

    # Test 3: Strong password
    def test_strong_password(self):
        result = analyze_password("Parth@2026Secure!")

        self.assertEqual(result["strength"], "Strong")
        self.assertEqual(result["score"], 5)
        self.assertEqual(result["warnings"], [])

    # Test 4: Medium password
    def test_medium_password(self):
        result = analyze_password("Password@1")

        self.assertEqual(result["strength"], "Medium")
        self.assertEqual(result["score"], 4)

    # Test 5: Repeated character detection
    def test_repeated_characters(self):
        result = analyze_password("AAAAaaaa1111!!!!")

        self.assertEqual(result["strength"], "Weak")
        self.assertTrue(
            any("repeated characters" in warning.lower()
                for warning in result["warnings"])
        )

    # Test 6: Predictable sequence detection
    def test_predictable_sequence(self):
        result = analyze_password("Secure1234!")

        self.assertEqual(result["strength"], "Weak")
        self.assertTrue(
            any("predictable sequence" in warning.lower()
                for warning in result["warnings"])
        )

    # Test 7: Entropy calculation
    def test_entropy_calculation(self):
        entropy, charset_size = calculate_entropy("Abc123!")

        self.assertGreater(entropy, 0)
        self.assertEqual(charset_size, 94)

    # Test 8: Crack-time estimation
    def test_crack_time_estimation(self):
        result = estimate_crack_time(100)

        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)

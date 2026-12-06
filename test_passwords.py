"""Tests use fictional example passwords only."""
import unittest
from password_analyzer import analyze_password, has_sequence


class PasswordAnalyzerTests(unittest.TestCase):
    def test_empty_password(self):
        self.assertEqual(analyze_password("")[0], "Weak")

    def test_common_password(self):
        rating, feedback = analyze_password("password123")
        self.assertEqual(rating, "Weak")
        self.assertTrue(any("common-password" in x for x in feedback))

    def test_short_password(self):
        self.assertEqual(analyze_password("Ab7!")[0], "Weak")

    def test_ascending_number_sequence(self):
        self.assertTrue(has_sequence("abc1234!"))

    def test_descending_letter_sequence(self):
        self.assertTrue(has_sequence("fedc!77"))

    def test_no_sequence(self):
        self.assertFalse(has_sequence("River?Lemon"))

    def test_repeated_characters(self):
        _, feedback = analyze_password("Raaaa!blue-phrase-29")
        self.assertTrue(any("Repeated characters" in x for x in feedback))

    def test_long_fictional_passphrase(self):
        self.assertEqual(analyze_password("Amber!Canoe%Tulip72")[0], "Strong")

    def test_does_not_echo_input(self):
        secret = "TestONLY!Giraffe9"
        _, feedback = analyze_password(secret)
        self.assertNotIn(secret, " ".join(feedback))

    def test_non_string_rejected(self):
        with self.assertRaises(TypeError):
            analyze_password(None)


if __name__ == "__main__":
    unittest.main()

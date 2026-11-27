"""Unit-тесты для проверки и поиска паролей."""

import unittest

from password_checker import find_passwords, is_strong_password, password_errors


class PasswordCheckerTests(unittest.TestCase):
    def test_accepts_strong_password(self):
        self.assertTrue(is_strong_password("LumenTest9!"))

    def test_rejects_short_password(self):
        self.assertFalse(is_strong_password("Ab1!xyz"))

    def test_rejects_password_without_lowercase(self):
        self.assertFalse(is_strong_password("PASSWORD9!"))

    def test_rejects_password_without_uppercase(self):
        self.assertFalse(is_strong_password("password9!"))

    def test_rejects_password_without_digit(self):
        self.assertFalse(is_strong_password("Password!"))

    def test_rejects_password_without_special_symbol(self):
        self.assertFalse(is_strong_password("Password99"))

    def test_rejects_spaces(self):
        self.assertFalse(is_strong_password("Pass word9!"))

    def test_accepts_password_with_64_characters(self):
        password = "A" + "a" * 60 + "1!x"
        self.assertEqual(len(password), 64)
        self.assertTrue(is_strong_password(password))

    def test_rejects_password_longer_than_64(self):
        self.assertFalse(is_strong_password("A" + "a" * 62 + "1!x"))

    def test_reports_reasons(self):
        errors = password_errors("abc")
        self.assertGreaterEqual(len(errors), 4)

    def test_finds_password_in_text(self):
        text = "Example: LumenTest9! is a test value."
        self.assertEqual(find_passwords(text), ["LumenTest9!"])

    def test_finds_more_than_one_password(self):
        text = "First: LumenTest9! Second: HelloWorld4#"
        self.assertEqual(
            find_passwords(text),
            ["LumenTest9!", "HelloWorld4#"],
        )

    def test_removes_duplicate_matches(self):
        text = "LumenTest9! LumenTest9!"
        self.assertEqual(find_passwords(text), ["LumenTest9!"])

    def test_does_not_find_weak_password(self):
        self.assertEqual(find_passwords("password123"), [])

    def test_does_not_find_part_of_longer_token(self):
        text = "X" * 70 + "Password9!"
        self.assertEqual(find_passwords(text), [])

    def test_does_not_find_part_of_longer_special_token(self):
        text = "A" + "a" * 62 + "1!#"
        self.assertEqual(find_passwords(text), [])


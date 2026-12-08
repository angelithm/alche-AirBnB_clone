#!/usr/bin/python3
"""Tests for the User class."""

import unittest
from models.user import User


class TestUser(unittest.TestCase):
    """Test User attributes."""

    def test_user_attributes(self):
        user = User()
        self.assertEqual(user.email, "")
        self.assertEqual(user.password, "")
        self.assertEqual(user.first_name, "")
        self.assertEqual(user.last_name, "")

    def test_user_inherits_base_model(self):
        user = User()
        self.assertTrue(hasattr(user, "id"))
        self.assertTrue(hasattr(user, "created_at"))
        self.assertTrue(hasattr(user, "updated_at"))

    def test_user_custom_attributes(self):
        user = User()
        user.first_name = "Bright"
        user.last_name = "Kalungi"
        self.assertEqual(user.first_name, "Bright")
        self.assertEqual(user.last_name, "Kalungi")


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/python3
"""Tests for the User class."""
import unittest

from models.base_model import BaseModel
from models.user import User
from tests import StorageTestCase


class TestUser(StorageTestCase):
    """Check the User class."""

    def test_defaults(self):
        """A User is a BaseModel with empty text attributes."""
        user = User()
        self.assertIsInstance(user, BaseModel)
        for name in ("email", "password", "first_name", "last_name"):
            self.assertEqual(getattr(user, name), "")


if __name__ == "__main__":
    unittest.main()

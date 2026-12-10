#!/usr/bin/python3
"""Tests for the FileStorage class."""
import os
import unittest

from models import storage
from models.base_model import BaseModel
from models.user import User
from tests import StorageTestCase


class TestFileStorage(StorageTestCase):
    """Check that objects are stored, saved and loaded again."""

    def test_all(self):
        """The all method returns a dictionary."""
        self.assertIsInstance(storage.all(), dict)

    def test_new(self):
        """The new method uses <class name>.<id> as the key."""
        user = User()
        storage.all().clear()
        storage.new(user)
        self.assertIs(storage.all()["User." + user.id], user)

    def test_save_and_reload(self):
        """Saved objects come back with the same class and values."""
        base = BaseModel()
        user = User()
        user.first_name = "Betty"
        storage.save()
        storage.all().clear()
        storage.reload()
        self.assertIn("BaseModel." + base.id, storage.all())
        loaded = storage.all()["User." + user.id]
        self.assertIsInstance(loaded, User)
        self.assertEqual(loaded.first_name, "Betty")

    def test_reload_without_file(self):
        """Reloading with no file does nothing and raises no error."""
        self.assertFalse(os.path.exists(self.path))
        storage.reload()
        self.assertEqual(storage.all(), {})


if __name__ == "__main__":
    unittest.main()

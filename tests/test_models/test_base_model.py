#!/usr/bin/python3
"""Tests for the BaseModel class."""
import os
import unittest
from datetime import datetime

from models import storage
from models.base_model import BaseModel
from tests import StorageTestCase


class TestBaseModel(StorageTestCase):
    """Check how BaseModel objects are created, printed and saved."""

    def test_new_object(self):
        """A new object has a text id, dates and is stored."""
        obj = BaseModel()
        self.assertIsInstance(obj.id, str)
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)
        self.assertIs(storage.all()["BaseModel." + obj.id], obj)

    def test_ids_are_unique(self):
        """Two objects never share the same id."""
        self.assertNotEqual(BaseModel().id, BaseModel().id)

    def test_str(self):
        """The text form shows the class name, id and attributes."""
        obj = BaseModel()
        expected = "[BaseModel] ({}) {}".format(obj.id, obj.__dict__)
        self.assertEqual(str(obj), expected)

    def test_save(self):
        """Saving moves updated_at forward and writes the file."""
        obj = BaseModel()
        before = obj.updated_at
        obj.save()
        self.assertGreaterEqual(obj.updated_at, before)
        self.assertTrue(os.path.exists(self.path))

    def test_to_dict(self):
        """The dictionary holds the class name and dates as text."""
        obj = BaseModel()
        data = obj.to_dict()
        self.assertEqual(data["__class__"], "BaseModel")
        self.assertEqual(data["id"], obj.id)
        self.assertIsInstance(data["created_at"], str)

    def test_from_dict(self):
        """A rebuilt object matches the first one but is a new one."""
        obj = BaseModel()
        obj.name = "My_First_Model"
        copy = BaseModel(**obj.to_dict())
        self.assertIsNot(copy, obj)
        self.assertEqual(copy.__dict__, obj.__dict__)

    def test_whole_second_date(self):
        """A date with zero microseconds still loads correctly."""
        obj = BaseModel()
        obj.created_at = datetime(2026, 1, 1, 12, 0, 0)
        copy = BaseModel(**obj.to_dict())
        self.assertEqual(copy.created_at, obj.created_at)


if __name__ == "__main__":
    unittest.main()

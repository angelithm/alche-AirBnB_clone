#!/usr/bin/python3
"""Tests for the BaseModel class."""

import unittest
from datetime import datetime
from models.base_model import BaseModel


class TestBaseModel(unittest.TestCase):
    """Test BaseModel functionality."""

    def test_instance_attributes(self):
        """Test that instances have required attributes."""
        obj = BaseModel()
        self.assertIsInstance(obj.id, str)
        self.assertIsInstance(obj.created_at, datetime)
        self.assertIsInstance(obj.updated_at, datetime)

    def test_unique_ids(self):
        """Test that each instance has a unique ID."""
        obj1 = BaseModel()
        obj2 = BaseModel()
        self.assertNotEqual(obj1.id, obj2.id)

    def test_str(self):
        """Test the string representation."""
        obj = BaseModel()
        self.assertIn("BaseModel", str(obj))
        self.assertIn(obj.id, str(obj))

    def test_to_dict(self):
        """Test dictionary conversion."""
        obj = BaseModel()
        obj_dict = obj.to_dict()
        self.assertEqual(obj_dict["__class__"], "BaseModel")
        self.assertEqual(obj_dict["id"], obj.id)
        self.assertIsInstance(obj_dict["created_at"], str)
        self.assertIsInstance(obj_dict["updated_at"], str)

    def test_kwargs_reconstruction(self):
        """Test creating an instance from a dictionary."""
        obj = BaseModel()
        new_obj = BaseModel(**obj.to_dict())
        self.assertEqual(obj.id, new_obj.id)
        self.assertEqual(obj.created_at, new_obj.created_at)
        self.assertEqual(obj.updated_at, new_obj.updated_at)

    def test_save(self):
        """Test that save updates updated_at."""
        obj = BaseModel()
        old_updated_at = obj.updated_at
        obj.save()
        self.assertGreaterEqual(obj.updated_at, old_updated_at)


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/python3
"""Tests for the City class."""
import unittest

from models.base_model import BaseModel
from models.city import City
from tests import StorageTestCase


class TestCity(StorageTestCase):
    """Check the City class."""

    def test_defaults(self):
        """A City is a BaseModel with empty text attributes."""
        city = City()
        self.assertIsInstance(city, BaseModel)
        self.assertEqual(city.state_id, "")
        self.assertEqual(city.name, "")


if __name__ == "__main__":
    unittest.main()

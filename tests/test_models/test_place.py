#!/usr/bin/python3
"""Tests for the Place class."""
import unittest

from models.base_model import BaseModel
from models.place import Place
from tests import StorageTestCase


class TestPlace(StorageTestCase):
    """Check the Place class."""

    def test_defaults(self):
        """A Place is a BaseModel with the expected default values."""
        place = Place()
        self.assertIsInstance(place, BaseModel)
        for name in ("city_id", "user_id", "name", "description"):
            self.assertEqual(getattr(place, name), "")
        for name in ("number_rooms", "number_bathrooms",
                     "max_guest", "price_by_night"):
            self.assertIs(type(getattr(place, name)), int)
        self.assertIs(type(place.latitude), float)
        self.assertIs(type(place.longitude), float)
        self.assertEqual(place.amenity_ids, [])


if __name__ == "__main__":
    unittest.main()

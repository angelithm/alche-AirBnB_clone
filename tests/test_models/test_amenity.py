#!/usr/bin/python3
"""Tests for the Amenity class."""

import unittest
from models.amenity import Amenity


class TestAmenity(unittest.TestCase):
    """Test Amenity attributes."""

    def test_amenity_name(self):
        amenity = Amenity()
        self.assertEqual(amenity.name, "")

    def test_amenity_inherits_base_model(self):
        amenity = Amenity()
        self.assertTrue(hasattr(amenity, "id"))
        self.assertTrue(hasattr(amenity, "created_at"))
        self.assertTrue(hasattr(amenity, "updated_at"))

    def test_amenity_custom_name(self):
        amenity = Amenity()
        amenity.name = "Wi-Fi"
        self.assertEqual(amenity.name, "Wi-Fi")


if __name__ == "__main__":
    unittest.main()

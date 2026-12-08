#!/usr/bin/python3
"""Tests for the Place class."""

import unittest
from models.place import Place


class TestPlace(unittest.TestCase):
    """Test Place attributes."""

    def test_place_attributes(self):
        place = Place()
        self.assertEqual(place.city_id, "")
        self.assertEqual(place.user_id, "")
        self.assertEqual(place.name, "")
        self.assertEqual(place.description, "")
        self.assertEqual(place.number_rooms, 0)
        self.assertEqual(place.number_bathrooms, 0)
        self.assertEqual(place.max_guest, 0)
        self.assertEqual(place.price_by_night, 0)
        self.assertEqual(place.latitude, 0.0)
        self.assertEqual(place.longitude, 0.0)
        self.assertEqual(place.amenity_ids, [])

    def test_place_inherits_base_model(self):
        place = Place()
        self.assertTrue(hasattr(place, "id"))
        self.assertTrue(hasattr(place, "created_at"))
        self.assertTrue(hasattr(place, "updated_at"))

    def test_place_custom_attributes(self):
        place = Place()
        place.name = "Beach House"
        place.number_rooms = 3
        place.price_by_night = 100
        self.assertEqual(place.name, "Beach House")
        self.assertEqual(place.number_rooms, 3)
        self.assertEqual(place.price_by_night, 100)


if __name__ == "__main__":
    unittest.main()

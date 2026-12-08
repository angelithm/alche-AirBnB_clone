#!/usr/bin/python3
"""Tests for the City class."""

import unittest
from models.city import City


class TestCity(unittest.TestCase):
    """Test City attributes."""

    def test_city_attributes(self):
        city = City()
        self.assertEqual(city.name, "")
        self.assertEqual(city.state_id, "")

    def test_city_inherits_base_model(self):
        city = City()
        self.assertTrue(hasattr(city, "id"))
        self.assertTrue(hasattr(city, "created_at"))
        self.assertTrue(hasattr(city, "updated_at"))

    def test_city_custom_attributes(self):
        city = City()
        city.name = "Kampala"
        city.state_id = "UG"
        self.assertEqual(city.name, "Kampala")
        self.assertEqual(city.state_id, "UG")


if __name__ == "__main__":
    unittest.main()

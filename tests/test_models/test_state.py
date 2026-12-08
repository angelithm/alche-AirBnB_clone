#!/usr/bin/python3
"""Tests for the State class."""

import unittest
from models.state import State


class TestState(unittest.TestCase):
    """Test State attributes."""

    def test_state_name(self):
        state = State()
        self.assertEqual(state.name, "")

    def test_state_inherits_base_model(self):
        state = State()
        self.assertTrue(hasattr(state, "id"))
        self.assertTrue(hasattr(state, "created_at"))
        self.assertTrue(hasattr(state, "updated_at"))

    def test_state_custom_name(self):
        state = State()
        state.name = "Kampala"
        self.assertEqual(state.name, "Kampala")


if __name__ == "__main__":
    unittest.main()

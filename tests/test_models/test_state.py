#!/usr/bin/python3
"""Tests for the State class."""
import unittest

from models.base_model import BaseModel
from models.state import State
from tests import StorageTestCase


class TestState(StorageTestCase):
    """Check the State class."""

    def test_defaults(self):
        """A State is a BaseModel with an empty name."""
        state = State()
        self.assertIsInstance(state, BaseModel)
        self.assertEqual(state.name, "")


if __name__ == "__main__":
    unittest.main()

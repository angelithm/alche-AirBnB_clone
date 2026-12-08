#!/usr/bin/python3
"""Tests for the FileStorage class."""

import json
import os
import unittest
from models.engine.file_storage import FileStorage
from models.base_model import BaseModel


class TestFileStorage(unittest.TestCase):
    """Test FileStorage functionality."""

    def setUp(self):
        self.storage = FileStorage()
        self.storage._FileStorage__file_path = "test_file.json"
        self.storage._FileStorage__objects = {}

    def tearDown(self):
        if os.path.exists("test_file.json"):
            os.remove("test_file.json")

    def test_all(self):
        self.assertIsInstance(self.storage.all(), dict)

    def test_new(self):
        obj = BaseModel()
        self.storage.new(obj)
        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, self.storage.all())

    def test_save(self):
        obj = BaseModel()
        self.storage.new(obj)
        self.storage.save()

        self.assertTrue(os.path.exists("test_file.json"))

        with open("test_file.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, data)

    def test_reload(self):
        obj = BaseModel()
        self.storage.new(obj)
        self.storage.save()

        new_storage = FileStorage()
        new_storage._FileStorage__file_path = "test_file.json"
        new_storage._FileStorage__objects = {}
        new_storage.reload()

        key = "BaseModel.{}".format(obj.id)
        self.assertIn(key, new_storage.all())


if __name__ == "__main__":
    unittest.main()

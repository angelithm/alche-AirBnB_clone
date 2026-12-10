#!/usr/bin/python3
"""Defines the FileStorage class that saves objects in a JSON file."""
import json

from models.amenity import Amenity
from models.base_model import BaseModel
from models.city import City
from models.place import Place
from models.review import Review
from models.state import State
from models.user import User

CLASSES = {
    "Amenity": Amenity,
    "BaseModel": BaseModel,
    "City": City,
    "Place": Place,
    "Review": Review,
    "State": State,
    "User": User,
}


class FileStorage:
    """Keep objects in memory and copy them to and from a JSON file."""

    __file_path = "file.json"
    __objects = {}

    def all(self):
        """Return the dictionary of all stored objects."""
        return self.__objects

    def new(self, obj):
        """Add an object to the dictionary under <class name>.<id>."""
        key = "{}.{}".format(type(obj).__name__, obj.id)
        self.__objects[key] = obj

    def save(self):
        """Write all stored objects to the JSON file."""
        data = {key: obj.to_dict() for key, obj in self.__objects.items()}
        with open(self.__file_path, "w", encoding="utf-8") as json_file:
            json.dump(data, json_file)

    def reload(self):
        """Load objects from the JSON file, if the file exists."""
        try:
            with open(self.__file_path, encoding="utf-8") as json_file:
                data = json.load(json_file)
        except FileNotFoundError:
            return
        for key, value in data.items():
            self.__objects[key] = CLASSES[value["__class__"]](**value)

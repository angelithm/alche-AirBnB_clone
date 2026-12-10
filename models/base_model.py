#!/usr/bin/python3
"""Defines the BaseModel class shared by every AirBnB object."""
import uuid
from datetime import datetime

import models


class BaseModel:
    """Hold the id, dates and methods that every model needs."""

    def __init__(self, *args, **kwargs):
        """Create a new object, or rebuild one from a dictionary."""
        if kwargs:
            for key, value in kwargs.items():
                if key in ("created_at", "updated_at"):
                    value = datetime.strptime(value, "%Y-%m-%dT%H:%M:%S.%f")
                if key != "__class__":
                    setattr(self, key, value)
        else:
            self.id = str(uuid.uuid4())
            self.created_at = datetime.now()
            self.updated_at = self.created_at
            models.storage.new(self)

    def __str__(self):
        """Return the readable text form of the object."""
        return "[{}] ({}) {}".format(
            type(self).__name__, self.id, self.__dict__)

    def save(self):
        """Record the time of this change and save to the file."""
        self.updated_at = datetime.now()
        models.storage.save()

    def to_dict(self):
        """Return the object as a dictionary of simple values."""
        result = dict(self.__dict__)
        result["__class__"] = type(self).__name__
        for key in ("created_at", "updated_at"):
            result[key] = result[key].isoformat(timespec="microseconds")
        return result

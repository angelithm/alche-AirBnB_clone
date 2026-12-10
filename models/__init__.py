#!/usr/bin/python3
"""Create the single storage object used by the whole application."""
from models.engine.file_storage import FileStorage

storage = FileStorage()
storage.reload()

#!/usr/bin/python3
"""Defines the User class."""
from models.base_model import BaseModel


class User(BaseModel):
    """Represent a person who uses the application."""

    email = ""
    password = ""
    first_name = ""
    last_name = ""

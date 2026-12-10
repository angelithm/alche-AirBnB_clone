#!/usr/bin/python3
"""Defines the Review class."""
from models.base_model import BaseModel


class Review(BaseModel):
    """Represent what a user wrote about a place."""

    place_id = ""
    user_id = ""
    text = ""

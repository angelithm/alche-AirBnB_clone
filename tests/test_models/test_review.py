#!/usr/bin/python3
"""Tests for the Review class."""

import unittest
from models.review import Review


class TestReview(unittest.TestCase):
    """Test Review attributes."""

    def test_review_attributes(self):
        review = Review()
        self.assertEqual(review.place_id, "")
        self.assertEqual(review.user_id, "")
        self.assertEqual(review.text, "")

    def test_review_inherits_base_model(self):
        review = Review()
        self.assertTrue(hasattr(review, "id"))
        self.assertTrue(hasattr(review, "created_at"))
        self.assertTrue(hasattr(review, "updated_at"))

    def test_review_custom_attributes(self):
        review = Review()
        review.text = "Excellent place!"
        review.user_id = "user123"
        self.assertEqual(review.text, "Excellent place!")
        self.assertEqual(review.user_id, "user123")


if __name__ == "__main__":
    unittest.main()

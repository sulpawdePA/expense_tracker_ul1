"""Test cases for validators"""

import sys
from pathlib import Path

# Add project root to Python path
sys.path.insert(0, str(Path(__file__).parent.parent))

import unittest
from src.utils.validators import (
    validate_amount,
    validate_date,
    validate_category,
    validate_description
)


class TestValidators(unittest.TestCase):
    """Test cases for validator functions"""
    
    def test_validate_amount(self):
        """Test amount validation"""
        # Valid amounts
        self.assertTrue(validate_amount(100))
        self.assertTrue(validate_amount(0.01))
        self.assertTrue(validate_amount(1999.99))
        
        # Invalid amounts
        self.assertFalse(validate_amount(0))
        self.assertFalse(validate_amount(-50))
        self.assertFalse(validate_amount("abc"))
        self.assertFalse(validate_amount(2500))  # Amount greater than 2000
        self.assertFalse(validate_amount(2000.01))  # Amount greater than 2000

    def test_validate_date(self):
        """Test date validation"""
        # Valid dates
        self.assertTrue(validate_date("2023-01-15"))
        self.assertTrue(validate_date("2000-12-31"))
        self.assertTrue(validate_date("2025-11-14"))
        
        # Invalid dates
        self.assertFalse(validate_date("2023-13-01"))  # Invalid month
        self.assertFalse(validate_date("2023-00-10"))  # Invalid month
        self.assertFalse(validate_date("2023-02-30"))  # Invalid day
        self.assertFalse(validate_date("15-01-2023"))  # Wrong format
        self.assertFalse(validate_date("abcd-ef-gh"))  # Non-date string
        self.assertFalse(validate_date("2050-01-01"))  # Future date

    def test_validate_category(self):
        """Test category validation"""
        valid_categories = ["Food", "Transport", "Entertainment"]
        
        # Valid categories
        self.assertTrue(validate_category("Food", valid_categories))
        self.assertTrue(validate_category("transport", valid_categories))  # Case insensitive
        self.assertTrue(validate_category("ENTERTAINMENT", valid_categories))  # Case insensitive
        
        # Invalid categories
        self.assertFalse(validate_category("Health", valid_categories))  # Not in list
        self.assertFalse(validate_category("", valid_categories))  # Empty string
        self.assertFalse(validate_category(123, valid_categories))  # Non-string input

    def test_validate_description(self):
        """Test description validation"""
        # Valid descriptions
        self.assertTrue(validate_description("Lunch at cafe"))
        self.assertTrue(validate_description("A" * 500))  # Max length
        self.assertTrue(validate_description("Single character", min_length=1))
        
        # Invalid descriptions
        self.assertFalse(validate_description(""))  # Below min length
        self.assertFalse(validate_description("A" * 501))  # Above max length
        self.assertFalse(validate_description(12345))  # Non-string input


if __name__ == "__main__":
    unittest.main()

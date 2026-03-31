"""Input validation utilities"""

from datetime import datetime
from typing import List

# rewrite validate_amount function which don't allow amount greater than 2000
def validate_amount(amount: float) -> bool:
    """
    Validate that amount is a positive number
    
    Args:
        amount: The amount to validate
    
    Returns:
        True if valid, False otherwise
    """
    try:
        if isinstance(amount, str):
            amount = float(amount)
        return 0 < amount <= 2000
    except (ValueError, TypeError):
        return False

# no future date accepted in validate_date function
def validate_date(date_string: str) -> bool:
    """
    Validate date format (YYYY-MM-DD)
    
    Args:
        date_string: The date string to validate
    
    Returns:
        True if valid format, False otherwise
    """
    try:
        date = datetime.strptime(date_string, "%Y-%m-%d")
        if date > datetime.now():
            return False
        return True
    except ValueError:
        return False


def validate_category(category: str, valid_categories: List[str]) -> bool:
    """
    Validate that category is in the list of valid categories
    
    Args:
        category: The category to validate
        valid_categories: List of allowed categories
    
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(category, str):
        return False
    return category.capitalize() in [cat.capitalize() for cat in valid_categories]


def validate_description(description: str, min_length: int = 1, max_length: int = 500) -> bool:
    """
    Validate description length
    
    Args:
        description: The description to validate
        min_length: Minimum allowed length
        max_length: Maximum allowed length
    
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(description, str):
        return False
    return min_length <= len(description.strip()) <= max_length


def validate_tags(tags: List[str]) -> bool:
    """
    Validate tags
    
    Args:
        tags: List of tags to validate
    
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(tags, list):
        return False
    
    if len(tags) > 10:  # Maximum 10 tags
        return False
    
    for tag in tags:
        if not isinstance(tag, str) or len(tag.strip()) == 0 or len(tag) > 50:
            return False
    
    return True


def validate_expense_id(expense_id: str) -> bool:
    """
    Validate expense ID format (UUID)
    
    Args:
        expense_id: The expense ID to validate
    
    Returns:
        True if valid UUID format, False otherwise
    """
    if not isinstance(expense_id, str):
        return False
    
    # Check if it's a valid UUID format (8-4-4-4-12 hex digits)
    try:
        parts = expense_id.split("-")
        if len(parts) != 5:
            return False
        
        lengths = [8, 4, 4, 4, 12]
        for part, length in zip(parts, lengths):
            if len(part) != length:
                return False
            int(part, 16)  # Check if hex
        
        return True
    except (ValueError, AttributeError):
        return False


def validate_date_range(start_date: str, end_date: str) -> bool:
    """
    Validate that start_date is before end_date
    
    Args:
        start_date: Start date in YYYY-MM-DD format
        end_date: End date in YYYY-MM-DD format
    
    Returns:
        True if valid, False otherwise
    """
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        return start <= end
    except ValueError:
        return False

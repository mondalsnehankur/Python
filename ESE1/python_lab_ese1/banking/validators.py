"""Regular-expression based validators (Q2(c))."""

import re

# Letters and spaces only; must contain at least one letter.
NAME_PATTERN = re.compile(r"(?=.*[A-Za-z])[A-Za-z ]+")
# Exactly 10 digits (ASCII 0-9 only).
MOBILE_PATTERN = re.compile(r"[0-9]{10}")


def is_valid_name(name):
    """Return True if name has letters and spaces only."""
    return isinstance(name, str) and NAME_PATTERN.fullmatch(name) is not None


def is_valid_mobile(mobile):
    """Return True if mobile is exactly 10 digits."""
    return isinstance(mobile, str) and MOBILE_PATTERN.fullmatch(mobile) is not None


def validate_customer(name, mobile):
    """
    Validate holder name and mobile number.

    Returns:
        dict: {"name": bool, "mobile": bool}
    """
    return {"name": is_valid_name(name), "mobile": is_valid_mobile(mobile)}

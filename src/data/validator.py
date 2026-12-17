"""
Data validation utilities for Genesis 2.0.
"""


def validate_data(data):
    """Check whether the supplied data is valid."""
    if data is None:
        return False

    if data.empty:
        return False

    return True
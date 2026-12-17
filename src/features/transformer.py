"""
Data transformation utilities for Genesis 2.0.
"""

import pandas as pd


def clean_data(data):
    """Clean a pandas DataFrame."""
    if data is None or data.empty:
        raise ValueError("Input data is empty or missing.")

    data = data.copy()

    # Remove duplicate rows
    data = data.drop_duplicates()

    # Remove leading and trailing spaces from column names
    data.columns = data.columns.str.strip()

    return data
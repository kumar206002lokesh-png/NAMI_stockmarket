"""
Main data pipeline for Genesis 2.0.
"""

from src.features.transformer import clean_data
from src.data.validator import validate_data
from src.data.storage import save_data


def run_pipeline(data, output_path):
    """Validate, clean, and save data."""

    if not validate_data(data):
        raise ValueError("Input data failed validation.")

    cleaned_data = clean_data(data)

    saved_path = save_data(cleaned_data, output_path)

    return saved_path

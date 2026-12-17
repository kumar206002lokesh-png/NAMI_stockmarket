"""
Data storage utilities for Genesis 2.0.
"""

from pathlib import Path
import pandas as pd


def save_data(data, file_path):
    """Save a DataFrame as a Parquet file."""

    if data is None or data.empty:
        raise ValueError("Cannot save empty data.")

    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    data.to_parquet(file_path, index=False)

    return file_path
import pandas as pd

from src.data.validator import validate_data


def test_valid_dataframe():
    data = pd.DataFrame({"price": [100, 200, 300]})
    assert validate_data(data) is True


def test_empty_dataframe():
    data = pd.DataFrame()
    assert validate_data(data) is False


def test_none_data():
    assert validate_data(None) is False
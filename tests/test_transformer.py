import pandas as pd

from src.features.transformer import clean_data


def test_clean_data_removes_duplicates():
    data = pd.DataFrame({
        "symbol": ["ABC", "ABC", "XYZ"],
        "price": [100, 100, 200]
    })

    result = clean_data(data)

    assert len(result) == 2


def test_clean_data_strips_column_names():
    data = pd.DataFrame({
        " symbol ": ["ABC"],
        " price ": [100]
    })

    result = clean_data(data)

    assert list(result.columns) == ["symbol", "price"]


def test_clean_data_does_not_modify_original():
    data = pd.DataFrame({
        "symbol": ["ABC", "ABC"]
    })

    clean_data(data)

    assert len(data) == 2


def test_clean_data_rejects_empty_data():
    data = pd.DataFrame()

    try:
        clean_data(data)
        assert False, "Expected ValueError"
    except ValueError:
        pass
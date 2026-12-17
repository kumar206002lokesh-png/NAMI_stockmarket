import pandas as pd

from src.data.storage import save_data


def test_save_parquet_file(tmp_path):
    data = pd.DataFrame({
        "symbol": ["ABC", "XYZ"],
        "price": [100, 200]
    })

    file_path = tmp_path / "test_data.parquet"

    result = save_data(data, file_path)

    assert result.exists()

    loaded_data = pd.read_parquet(file_path)

    pd.testing.assert_frame_equal(data, loaded_data)


def test_save_empty_data_fails(tmp_path):
    data = pd.DataFrame()

    file_path = tmp_path / "empty.parquet"

    try:
        save_data(data, file_path)
        assert False, "Expected ValueError"
    except ValueError:
        pass
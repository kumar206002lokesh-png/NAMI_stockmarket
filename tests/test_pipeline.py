import pandas as pd
import pytest

from src.pipeline import run_pipeline


def test_pipeline_saves_cleaned_data(tmp_path):
    data = pd.DataFrame({
        "symbol": ["ABC", "ABC", "XYZ"],
        "price": [100, 100, 200]
    })

    output_path = tmp_path / "processed" / "sample.parquet"

    result = run_pipeline(data, output_path)

    assert result.exists()

    saved_data = pd.read_parquet(output_path)

    # The duplicate row should have been removed.
    assert len(saved_data) == 2


def test_pipeline_rejects_empty_data(tmp_path):
    data = pd.DataFrame()

    output_path = tmp_path / "empty.parquet"

    with pytest.raises(ValueError):
        run_pipeline(data, output_path)


def test_pipeline_rejects_none_data(tmp_path):
    output_path = tmp_path / "none.parquet"

    with pytest.raises(ValueError):
        run_pipeline(None, output_path)
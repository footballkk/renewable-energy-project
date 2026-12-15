"""Reusable functions for loading processed data."""

from pathlib import Path

import pandas as pd


def load_parquet(data, output_path):
    """Save a pandas DataFrame as a Parquet file."""
    path = Path(output_path)

    path.parent.mkdir(parents=True, exist_ok=True)

    data.to_parquet(path, index=False)

    print(f"Data successfully saved to: {path}")
    print(f"Records: {len(data)}")

    return path


def read_parquet(file_path):
    """Read a processed Parquet file."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Parquet file not found: {path}")

    return pd.read_parquet(path)

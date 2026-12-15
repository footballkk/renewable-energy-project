"""Reusable functions for extracting raw project data."""

import json
from pathlib import Path

import pandas as pd


def extract_csv(file_path):
    """Read a CSV file and return a pandas DataFrame."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    return pd.read_csv(path, low_memory=False)


def extract_json(file_path):
    """Read a JSON file and return its contents."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"JSON file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)

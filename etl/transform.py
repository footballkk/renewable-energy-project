"""Clean and transform Arba Minch weather data."""

import json
from pathlib import Path

import pandas as pd


def transform_weather():
    input_file = Path("data/raw/arbaminch_weather.json")
    output_folder = Path("data/processed")
    output_folder.mkdir(parents=True, exist_ok=True)

    print("Reading raw weather JSON...")

    with input_file.open("r", encoding="utf-8") as file:
        data = json.load(file)

    # Convert hourly JSON arrays into a table
    df = pd.DataFrame(data["hourly"])

    # Convert time strings into datetime values
    df["time"] = pd.to_datetime(df["time"])

    # Add project location
    df["location"] = "Arba Minch, Ethiopia"
    df["latitude"] = data["latitude"]
    df["longitude"] = data["longitude"]

    # Remove duplicate timestamps and sort records
    df = df.drop_duplicates(subset=["time"])
    df = df.sort_values("time").reset_index(drop=True)

    # Save cleaned data as Parquet
    output_file = output_folder / "weather_clean.parquet"
    df.to_parquet(output_file, index=False)

    print("Weather transformation successful!")
    print(f"Clean records: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    transform_weather()

"""Convert hourly weather observations into daily summaries."""

import json
from pathlib import Path

import numpy as np
import pandas as pd


def circular_mean_direction(values):
    """Calculate the average wind direction correctly."""
    radians = np.deg2rad(values.dropna())

    if len(radians) == 0:
        return np.nan

    sin_mean = np.sin(radians).mean()
    cos_mean = np.cos(radians).mean()

    return np.rad2deg(np.arctan2(sin_mean, cos_mean)) % 360


def main():
    input_file = Path("data/raw/solar_location_weather.json")
    output_folder = Path("data/processed")
    output_folder.mkdir(parents=True, exist_ok=True)

    print("Reading hourly weather data...")

    with input_file.open("r", encoding="utf-8") as file:
        data = json.load(file)

    df = pd.DataFrame(data["hourly"])
    df["time"] = pd.to_datetime(df["time"])
    df["date"] = df["time"].dt.date

    print("Calculating daily weather summaries...")

    daily = df.groupby("date").agg(
        temperature_mean=("temperature_2m", "mean"),
        temperature_max=("temperature_2m", "max"),
        humidity_mean=("relative_humidity_2m", "mean"),
        cloud_cover_mean=("cloud_cover", "mean"),
        solar_radiation_mean=("shortwave_radiation", "mean"),
        solar_radiation_max=("shortwave_radiation", "max"),
        wind_speed_mean=("wind_speed_10m", "mean"),
        wind_direction_mean=("wind_direction_10m",
                             circular_mean_direction),
        hourly_records=("time", "count"),
    ).reset_index()

    daily["date"] = pd.to_datetime(daily["date"])
    daily["latitude"] = data["latitude"]
    daily["longitude"] = data["longitude"]
    daily["location"] = "PVDAQ System 11698"

    output_file = output_folder / "solar_weather_daily.parquet"
    daily.to_parquet(output_file, index=False)

    print("\nDaily weather transformation successful!")
    print("Daily records:", len(daily))
    print("Columns:", list(daily.columns))
    print("\nFirst 5 daily records:")
    print(daily.head().to_string(index=False))
    print("\nSaved to:", output_file)


if __name__ == "__main__":
    main()

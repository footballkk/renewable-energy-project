"""Join daily solar measurements with matching daily weather data."""

from pathlib import Path
import pandas as pd


def main():
    solar_file = Path("data/processed/solar_clean.parquet")
    weather_file = Path("data/processed/solar_weather_daily.parquet")
    output_file = Path("data/processed/solar_weather_combined.parquet")

    print("Reading solar and weather Parquet files...")

    solar = pd.read_parquet(solar_file)
    weather = pd.read_parquet(weather_file)

    solar["date"] = pd.to_datetime(solar["date"])
    weather["date"] = pd.to_datetime(weather["date"])

    print("Solar records:", len(solar))
    print("Weather records:", len(weather))

    print("\nJoining datasets by date...")

    combined = pd.merge(
        solar,
        weather.drop(columns=["location", "latitude", "longitude"]),
        on="date",
        how="left",
        validate="one_to_one",
        indicator=True
    )

    matched = (combined["_merge"] == "both").sum()
    unmatched = (combined["_merge"] == "left_only").sum()

    combined = combined.drop(columns=["_merge"])

    combined.to_parquet(output_file, index=False)

    print("\nData integration successful!")
    print("Total solar records:", len(combined))
    print("Dates with matching weather:", matched)
    print("Dates without matching weather:", unmatched)

    print("\nMissing values:")
    print(combined.isnull().sum())

    print("\nFirst 5 combined records:")
    print(combined.head().to_string(index=False))

    print("\nSaved to:", output_file)


if __name__ == "__main__":
    main()

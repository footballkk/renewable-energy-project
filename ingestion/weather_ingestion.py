"""Download historical weather data year by year for PVDAQ system 11698."""

import json
import time
from pathlib import Path
import requests

LATITUDE = 40.053511
LONGITUDE = -75.188580

URL = "https://archive-api.open-meteo.com/v1/archive"

OUTPUT_FOLDER = Path("data/raw")
START_DATE = "2020-04-09"
END_DATE = "2025-02-23"

HOURLY_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "cloud_cover",
    "shortwave_radiation",
    "wind_speed_10m",
    "wind_direction_10m",
]


def download_year(session, year, start_date, end_date):
    output_file = OUTPUT_FOLDER / f"solar_weather_{year}.json"

    # Reuse a previously downloaded year.
    if output_file.exists():
        with output_file.open("r", encoding="utf-8") as file:
            saved_data = json.load(file)

        if "hourly" in saved_data:
            print(f"{year}: already downloaded; reusing saved file.")
            return saved_data

    params = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": HOURLY_VARIABLES,
        "timezone": "America/New_York",
    }

    for attempt in range(1, 4):
        try:
            print(f"Downloading {year} (attempt {attempt}/3)...")

            response = session.get(
                URL,
                params=params,
                timeout=(30, 240)
            )
            response.raise_for_status()

            data = response.json()

            if "hourly" not in data:
                raise ValueError("API response has no hourly data.")

            with output_file.open("w", encoding="utf-8") as file:
                json.dump(data, file)

            print(
                f"{year}: downloaded "
                f"{len(data['hourly']['time'])} hourly records."
            )

            return data

        except (requests.RequestException, ValueError) as error:
            print(f"{year}: download failed: {error}")

            if attempt < 3:
                print("Waiting before retry...")
                time.sleep(10 * attempt)

    raise RuntimeError(f"Could not download weather data for {year}.")


def main():
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    all_times = []
    all_values = {variable: [] for variable in HOURLY_VARIABLES}
    metadata = None

    for year in range(2020, 2026):
        start_date = max(START_DATE, f"{year}-01-01")
        end_date = min(END_DATE, f"{year}-12-31")

        if start_date > end_date:
            continue

        year_data = download_year(
            session, year, start_date, end_date
        )

        if metadata is None:
            metadata = {
                key: value
                for key, value in year_data.items()
                if key != "hourly"
            }

        hourly = year_data["hourly"]
        all_times.extend(hourly["time"])

        for variable in HOURLY_VARIABLES:
            all_values[variable].extend(hourly[variable])

    metadata["hourly"] = {
        "time": all_times,
        **all_values
    }

    final_file = OUTPUT_FOLDER / "solar_location_weather.json"

    with final_file.open("w", encoding="utf-8") as file:
        json.dump(metadata, file)

    print("\nWeather download completed!")
    print("Total hourly records:", len(all_times))
    print("Location: PVDAQ system 11698")
    print("Saved to:", final_file)


if __name__ == "__main__":
    main()

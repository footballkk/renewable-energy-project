"""Run the project's local data transformation pipeline."""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

REQUIRED_INPUTS = [
    "data/raw/solar_11698/11698_ac_20200409_20201231.csv",
    "data/raw/solar_location_weather.json",
    "data/raw/wind_ethiopia/wind-measurements_ethiopia_adigala_wb-esmap_qc.csv",
    "data/raw/arbaminch_weather.json",
]

PIPELINE_STEPS = [
    "etl/transform_solar.py",
    "etl/transform_solar_weather.py",
    "etl/merge_solar_weather.py",
    "ingestion/wind_ingestion.py",
    "etl/transform.py",
]


def main():
    print("Starting Group G data pipeline...")

    missing = [
        file for file in REQUIRED_INPUTS
        if not (PROJECT_ROOT / file).exists()
    ]

    if missing:
        print("Missing required input files:")
        for file in missing:
            print(f" - {file}")
        raise SystemExit(1)

    for step in PIPELINE_STEPS:
        script = PROJECT_ROOT / step

        print(f"\nRunning: {step}")

        subprocess.run(
            [sys.executable, str(script)],
            cwd=PROJECT_ROOT,
            check=True,
        )

    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    main()

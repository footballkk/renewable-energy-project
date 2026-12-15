
"""Ingest and clean Ethiopian Adigala wind measurement data."""

from pathlib import Path
import pandas as pd

RAW_FILE = Path(
    "data/raw/wind_ethiopia/"
    "wind-measurements_ethiopia_adigala_wb-esmap_qc.csv"
)

OUTPUT_FILE = Path("data/processed/wind_clean.parquet")

def main():
    print("Reading Adigala wind data...")

    df = pd.read_csv(RAW_FILE, low_memory=False)

    # Parse timestamps (the metadata specifies UTC).
    df["time"] = pd.to_datetime(df["time"], errors="coerce", utc=True)

    # Convert measurement columns to numeric.
    measurement_columns = [
        col for col in df.columns
        if col not in ["time", "Comments"]
    ]

    for col in measurement_columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove rows without valid timestamps.
    df = df.dropna(subset=["time"])

    # Remove duplicate timestamps, if any.
    df = df.drop_duplicates(subset=["time"])

    # Exclude records flagged by the source as erroneous.
        # Exclude records flagged by the source as erroneous.
    comments = df["Comments"].fillna("").astype(str).str.lower()
    invalid = comments.str.contains(
        "erroneous|flat line|out of range|sensor failure",
        regex=True
    )
    df = df.loc[~invalid].copy()

    # Remove the empty Comments column.
    df = df.drop(columns=["Comments"])

    # Add site metadata.
    df["site_name"] = "ETH_Wind_Adigala_Somali"
    df["latitude"] = 10.434249
    df["longitude"] = 42.231172
    df["elevation_m"] = 764

    # Save cleaned data.
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUTPUT_FILE, index=False)

    print("\nWind ingestion completed!")
    print("Records:", len(df))
    print("Columns:", len(df.columns))
    print("Output:", OUTPUT_FILE)
    print("Date range:", df["time"].min(), "to", df["time"].max())
    print("Missing values:", int(df.isna().sum().sum()))


if __name__ == "__main__":
    main()






"""Wind power data ingestion module (placeholder)."""

"""Combine and clean daily PVDAQ solar measurements."""

from pathlib import Path
import pandas as pd


def main():
    input_folder = Path("data/raw/solar_11698")
    output_folder = Path("data/processed")
    output_folder.mkdir(parents=True, exist_ok=True)

    files = sorted(input_folder.glob("*.csv"))

    if not files:
        raise FileNotFoundError("No solar CSV files found.")

    print("Reading solar measurement files...")

    frames = []

    for file in files:
        print("Reading:", file.name)
        df = pd.read_csv(file)

        df = df.rename(columns={
            "Unnamed: 0": "date",
            "ac_power_inv_21656_daily_max": "solar_power_max",
            "ac_power_inv_21656_daily_mean": "solar_power_mean",
        })

        frames.append(df)

    solar = pd.concat(frames, ignore_index=True)

    solar["date"] = pd.to_datetime(solar["date"])

    solar["solar_power_max"] = pd.to_numeric(
        solar["solar_power_max"], errors="coerce"
    )

    solar["solar_power_mean"] = pd.to_numeric(
        solar["solar_power_mean"], errors="coerce"
    )

    solar = solar.drop_duplicates(subset=["date"])
    solar = solar.sort_values("date").reset_index(drop=True)

    solar["system_id"] = 11698
    solar["capacity_kw"] = 9.715
    solar["location"] = "PVDAQ System 11698"

    output_file = output_folder / "solar_clean.parquet"
    solar.to_parquet(output_file, index=False)

    print("\nSolar transformation successful!")
    print("Total daily records:", len(solar))
    print("Date range:", solar["date"].min(), "to", solar["date"].max())
    print("Missing values:")
    print(solar.isnull().sum())
    print("\nFirst 5 records:")
    print(solar.head().to_string(index=False))
    print("\nSaved to:", output_file)


if __name__ == "__main__":
    main()

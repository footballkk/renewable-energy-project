# Predicting Solar and Wind Power Output with Big Data Analytics and Business Intelligence

**Group G — Big Data Analytics and Business Intelligence Project**

## 1. Project Overview

This project processes solar measurements, historical weather observations, and wind resource measurements using Python and big data technologies. The processed datasets will support later analysis and prediction.

## 2. Project Structure

```text
Group-G-Renewable-Energy/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   ├── data_sources.md
│   └── etl_documentation.md
├── etl/
├── ingestion/
├── notebooks/
├── requirements.txt
└── README.md

```

## 3. Data Sources

1. Solar: NREL PVDAQ, system 11698.
2. Weather: Open-Meteo Historical Weather API.
3. Wind: World Bank / ESMAP Ethiopia Wind Measurement Data, Adigala site.

See `docs/data_sources.md` for details.

## 4. Technologies

- Python
- Pandas and NumPy
- PyArrow and Parquet
- PySpark
- Boto3
- Requests
- Git and GitHub

## 5. Environment Setup

Create and activate a virtual environment:

    python -m venv .venv
    source .venv/Scripts/activate

Install dependencies:

    python -m pip install -r requirements.txt

## 6. Data Ingestion

Run from the project root:

    python ingestion/solar_ingestion.py
    python ingestion/weather_ingestion.py
    python ingestion/wind_ingestion.py

## 7. Data Transformation and Integration

    python etl/transform_solar.py
    python etl/transform_solar_weather.py
    python etl/merge_solar_weather.py
    python etl/transform.py

## 8. Processed Data

The scripts create these Parquet files in `data/processed/`:

- `solar_clean.parquet`
- `solar_weather_daily.parquet`
- `solar_weather_combined.parquet`
- `weather_clean.parquet`
- `wind_clean.parquet`

## 9. Documentation

- `docs/data_sources.md`: dataset descriptions and sources.
- `docs/etl_documentation.md`: ingestion, cleaning, transformation, and storage documentation.

## 10. Important Data Note

The Adigala dataset contains wind resource measurements, including wind speed and direction. It does not directly contain measured electricity generation.

Solar and weather observations are from the PVDAQ system location in the United States, while wind observations are from Adigala, Ethiopia. They are processed as separate datasets.

## 11. Run the Complete Pipeline

From the project root, activate the virtual environment and run:

    python etl/run_pipeline.py

The script processes the downloaded raw datasets and generates the cleaned Parquet files in `data/processed/`. It does not download the raw datasets.

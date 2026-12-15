# ETL Documentation
## Project: Predicting Solar and Wind Power Output with Big Data Analytics and Business Intelligence

## 1. Overview
This document describes the solar and weather data engineering pipeline.
The pipeline collects solar measurements and historical weather data,
cleans and transforms both datasets, integrates them by date, and stores
the final dataset in Parquet format for big data processing and analysis.

## 2. Data Sources

### 2.1 Solar Data
- Source: OEDI / NREL PVDAQ public data lake
- Catalog URL: https://oedi-data-lake.s3.amazonaws.com/pvdaq/csv/systems_20250729.csv
- Data storage: data/raw/solar_11698/
- Selected system ID: 11698
- Location: ZIP code 19119, United States
- Latitude: 40.053511
- Longitude: -75.188580
- Installed DC capacity: 9.715 kW
- QA status: Pass
- Date range: 2020-04-09 to 2025-02-23

The selected solar dataset contains daily inverter AC power measurements,
including daily maximum and daily mean values.

### 2.2 Weather Data
- Source: Open-Meteo Historical Weather API
- API URL: https://archive-api.open-meteo.com/v1/archive
- Data storage: data/raw/solar_location_weather.json
- Weather location: Near PVDAQ system 11698
- Time zone: America/New_York
- Date range: 2020-04-09 to 2025-02-23
- Total hourly observations: 42,768

Weather variables collected:
- Temperature at 2 meters
- Relative humidity
- Cloud cover
- Shortwave radiation
- Wind speed at 10 meters
- Wind direction at 10 meters

Note: Open-Meteo returned grid coordinates of approximately
40.03515 latitude and -75.14685 longitude. These are close to,
but not exactly the same as, the PVDAQ system coordinates.

## 3. ETL Pipeline

### Step 1: Data Ingestion
Solar data is downloaded from the public OEDI S3 data lake using boto3.

Script:
- ingestion/solar_ingestion.py

Weather data is downloaded from the Open-Meteo Historical Weather API
using Python requests.

Script:
- ingestion/weather_ingestion.py

Raw files are stored in:
- data/raw/solar_11698/
- data/raw/solar_location_weather.json

### Step 2: Solar Data Transformation
The solar transformation process:
- Reads the downloaded CSV files.
- Renames columns for clarity.
- Converts dates into datetime format.
- Converts power measurements into numeric values.
- Removes duplicate dates.
- Sorts records by date.
- Adds system ID, capacity, and location information.
- Saves the result in Parquet format.

Script:
- etl/transform_solar.py

Output:
- data/processed/solar_clean.parquet

Total solar daily records: 1,741

### Step 3: Weather Data Transformation
The weather transformation process:
- Reads hourly weather observations from JSON.
- Converts timestamps into datetime values.
- Groups observations by date.
- Calculates daily mean and maximum weather measurements.
- Calculates average wind direction using circular averaging.
- Saves the daily weather dataset in Parquet format.

Script:
- etl/transform_solar_weather.py

Output:
- data/processed/solar_weather_daily.parquet

Total daily weather records: 1,782

### Step 4: Data Integration
Solar and weather datasets are joined using their date column.

The integration uses a left join to preserve all solar records.
The weather location and coordinate columns are excluded from the
join because the solar dataset already contains its system location.

Script:
- etl/merge_solar_weather.py

Output:
- data/processed/solar_weather_combined.parquet

Integration results:
- Solar records: 1,741
- Weather records: 1,782
- Matching solar dates: 1,741
- Unmatched solar dates: 0
- Missing values in the combined dataset: 0

### Step 5: Big Data Processing and Verification
Apache Spark (PySpark 3.5.3) was used to read and verify the final
Parquet dataset in local mode.

Verification included:
- Counting total records.
- Displaying the dataset schema.
- Displaying the first five records.
- Calculating descriptive statistics.

Spark verification result:
- Total records: 1,741
- Total columns: 15
- Solar power mean count: 1,741
- Temperature mean count: 1,741
- Humidity mean count: 1,741
- Cloud cover mean count: 1,741

The Spark job completed successfully.

## 4. Final Dataset Schema

The combined dataset contains 15 columns:

| Column | Description |
|---|---|
| date | Daily observation date |
| solar_power_max | Daily maximum inverter AC power measurement |
| solar_power_mean | Daily mean inverter AC power measurement |
| system_id | PVDAQ system identifier |
| capacity_kw | Installed DC capacity in kW |
| location | Solar system location label |
| temperature_mean | Daily average temperature |
| temperature_max | Daily maximum temperature |
| humidity_mean | Daily average relative humidity |
| cloud_cover_mean | Daily average cloud cover |
| solar_radiation_mean | Daily average shortwave radiation |
| solar_radiation_max | Daily maximum shortwave radiation |
| wind_speed_mean | Daily average wind speed |
| wind_direction_mean | Daily circular mean wind direction |
| hourly_records | Number of hourly weather observations |

## 5. Technologies Used

- Python 3.12
- Pandas
- NumPy
- Requests
- Boto3
- Apache Parquet
- PyArrow
- Apache Spark 3.5.3
- PySpark
- JSON and CSV data formats

## 6. Project Folder Structure

```text
Group-G-Renewable-Energy/
├── data/
│   ├── raw/
│   │   ├── pvdaq_systems.csv
│   │   ├── solar_location_weather.json
│   │   └── solar_11698/
│   └── processed/
│       ├── solar_clean.parquet
│       ├── solar_weather_daily.parquet
│       └── solar_weather_combined.parquet
├── ingestion/
│   ├── solar_ingestion.py
│   └── weather_ingestion.py
├── etl/
│   ├── transform_solar.py
│   ├── transform_solar_weather.py
│   └── merge_solar_weather.py
├── docs/
│   ├── data_sources.md
│   └── etl_documentation.md
└── README.md









## 7. Ethiopian Wind Data Ingestion

### Data Source
- Dataset: Ethiopia - Wind Measurement Data
- Site: ETH_Wind_Adigala_Somali
- Location: Somali Region, Ethiopia
- Latitude: 10.434249
- Longitude: 42.231172
- Elevation: 764 meters
- Source: World Bank / ESMAP

### Data Processing
1. Read the original QC CSV file using Pandas.
2. Convert timestamps to UTC.
3. Convert measurement columns to numeric values.
4. Remove invalid timestamps and duplicate records.
5. Exclude records flagged as erroneous or invalid by source QC comments.
6. Remove the Comments column after filtering.
7. Add site location metadata.
8. Save the cleaned dataset as Parquet.

### Output
- File: data/processed/wind_clean.parquet
- Records: 47,728
- Columns: 57
- Missing values: 0
- Format: Apache Parquet

### Verification
The cleaned Parquet dataset was successfully read using PySpark.

Note: This dataset contains wind resource measurements, not actual electricity generation records.

## 8. Running the Complete ETL Pipeline

The project includes a main pipeline runner:

`etl/run_pipeline.py`

It executes the existing processing scripts in the following order:

1. `etl/transform_solar.py` - cleans and transforms solar measurements.
2. `etl/transform_solar_weather.py` - aggregates hourly weather into daily summaries.
3. `etl/merge_solar_weather.py` - joins solar and weather data by date.
4. `ingestion/wind_ingestion.py` - cleans Ethiopian Adigala wind measurements.
5. `etl/transform.py` - transforms Arba Minch weather data.

### Execution

Activate the Python virtual environment and run this command from the project root:

    python etl/run_pipeline.py

The pipeline checks that its required raw input files exist before processing. It stops if a processing step fails.

### Successful Pipeline Test

The pipeline was executed successfully using the downloaded raw datasets.

Results:

- Solar measurements: 1,741 daily records.
- Daily weather: 1,782 records.
- Combined solar and weather: 1,741 records.
- Ethiopian Adigala wind: 47,728 records.
- Arba Minch weather: 168 records.

The five processed Parquet datasets were generated in `data/processed/`.

### Output Files

- `solar_clean.parquet`
- `solar_weather_daily.parquet`
- `solar_weather_combined.parquet`
- `wind_clean.parquet`
- `weather_clean.parquet`

The Adigala dataset represents wind-resource measurements, not directly measured electricity generation.

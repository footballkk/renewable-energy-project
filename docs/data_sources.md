# Data Sources

## 1. Solar Data

- Source: National Renewable Energy Laboratory (NREL) PVDAQ / Open Energy Data Initiative (OEDI)
- System ID: 11698
- Location: Philadelphia, Pennsylvania, USA
- Data: Daily solar inverter AC power measurements
- Period: April 9, 2020 – February 23, 2025
- Raw data folder: data/raw/solar_11698/
- Processed output: data/processed/solar_clean.parquet

## 2. Weather Data

- Source: Open-Meteo Historical Weather API
- Location: Philadelphia, Pennsylvania, USA (near the solar system)
- Data: Temperature, humidity, cloud cover, solar radiation, wind speed, and wind direction
- Period: April 9, 2020 – February 23, 2025
- Processed output: data/processed/solar_weather_combined.parquet

## 3. Ethiopian Wind Data

- Dataset: Ethiopia - Wind Measurement Data
- Provider: World Bank / ESMAP
- Dataset page: https://energydata.info/dataset/ethiopia-wind-measurement-data
- Site: ETH_Wind_Adigala_Somali
- Location: Somali Region, Ethiopia
- Latitude: 10.434249
- Longitude: 42.231172
- Elevation: 764 meters
- Measurement period: December 26, 2018 – November 30, 2019
- Frequency: 10-minute measurements
- Data: Wind speed, wind direction, temperature, humidity, and air pressure
- Raw data folder: data/raw/wind_ethiopia/
- Processed output: data/processed/wind_clean.parquet

## Data Usage Note

The solar and weather datasets are from the Philadelphia, USA area.
The Ethiopian wind dataset is from Adigala, Somali Region, Ethiopia.
They cover different locations and time periods and are processed separately.

The Ethiopian wind dataset contains wind resource measurements, not actual electricity generation records.

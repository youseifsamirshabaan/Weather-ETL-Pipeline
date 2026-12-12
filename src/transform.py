import pandas as pd
import json
from pathlib import Path

def transform_weather():

    with open(r"C:\Users\yousseif hegazy\Desktop\Weather-ETL-Pipeline\data\raw\raw_weather_data.json","r") as f :
        read = json.load(f)


    df = pd.json_normalize(read)

    selected_columns = [
        "weather_data.id",
        "weather_data.name",
        "weather_data.sys.country",
        "weather_data.coord.lat",
        "weather_data.coord.lon",
        "weather_data.main.temp",
        "weather_data.main.feels_like",
        "weather_data.main.temp_min",
        "weather_data.main.temp_max",
        "weather_data.main.humidity",
        "weather_data.main.pressure",
        "weather_data.wind.speed",
        "weather_data.clouds.all",
        "weather_data.weather",
        "weather_data.dt",
        "target_city"
    ]

    df = df[selected_columns]
    print(df.shape)
    df["WeatherCondition"] = df["weather_data.weather"].apply(
        lambda x: x[0]["main"]
    )

    df["WeatherDescription"] = df["weather_data.weather"].apply(
        lambda x: x[0]["description"]
    )

    df = df.drop(["weather_data.weather", "target_city"], axis=1)

    df = df.rename(columns={
        "weather_data.id": "CityID",
        "weather_data.name": "CityName",
        "weather_data.sys.country": "CountryCode",
        "weather_data.coord.lat": "Latitude",
        "weather_data.coord.lon": "Longitude",
        "weather_data.main.temp": "Temperature",
        "weather_data.main.feels_like": "FeelsLike",
        "weather_data.main.temp_min": "MinTemperature",
        "weather_data.main.temp_max": "MaxTemperature",
        "weather_data.main.humidity": "Humidity",
        "weather_data.main.pressure": "Pressure",
        "weather_data.wind.speed": "WindSpeed",
        "weather_data.clouds.all": "Cloudiness",
        "weather_data.dt": "ObservationDateTime"
    })

    df["ObservationDateTime"] = pd.to_datetime(
        df["ObservationDateTime"],
        unit="s",
        utc=True
    )

    df["LoadDateTime"] = pd.Timestamp.now(tz="UTC")

    df["TemperatureDifference"] = (
        df["Temperature"] - df["FeelsLike"]
    )

    final_columns = [
        "CityID",
        "CityName",
        "CountryCode",
        "Latitude",
        "Longitude",
        "Temperature",
        "FeelsLike",
        "MinTemperature",
        "MaxTemperature",
        "Humidity",
        "Pressure",
        "WindSpeed",
        "Cloudiness",
        "WeatherCondition",
        "WeatherDescription",
        "ObservationDateTime",
        "LoadDateTime",
        "TemperatureDifference"
    ]

    df = df[final_columns]
    print(df.head())

    # Remove leading and trailing spaces from text columns
    text_columns = ["CityName", "CountryCode", "WeatherCondition", "WeatherDescription"]

    for col in text_columns:
        df[col] = df[col].str.strip()

    project_root = Path(__file__).resolve().parent.parent

    processed_folder = project_root / "data" / "processed"

    processed_folder.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        processed_folder / "transformed_weather_data.csv",
        index=False
    )

    print(df.shape)

if __name__ == "__main__":
    transform_weather()
import pyodbc
import pandas as pd
from pathlib import Path
import logging

def load_weather():

    project_root = Path(__file__).resolve().parent.parent

    log_folder = project_root / "logs"
    log_folder.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=log_folder / "pipeline.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    Connection_String = """
        DRIVER={ODBC Driver 18 for SQL Server};
        SERVER=.\SQLEXPRESS;
        DATABASE=WeatherDB;
        Trusted_Connection=yes;
        TrustServerCertificate=yes;
    """

    conn = pyodbc.connect(Connection_String)

    print("Connected successfully!")

    project_root = Path(__file__).resolve().parent.parent

    csv_path = project_root / "data" / "processed" / "transformed_weather_data.csv"

    df = pd.read_csv(csv_path)
    logging.info("CSV file loaded successfully. Rows: %s", len(df))


    query = """
    IF NOT EXISTS (
        SELECT 1
        FROM dbo.WeatherData
        WHERE CityID = ?
        AND ObservationDateTime = ?
    )
    BEGIN
        INSERT INTO dbo.WeatherData (
            CityID, CityName, CountryCode,
            Latitude, Longitude, Temperature,
            FeelsLike, MinTemperature, MaxTemperature,
            Humidity, Pressure, WindSpeed,
            Cloudiness, WeatherCondition, WeatherDescription,
            ObservationDateTime, LoadDateTime, TemperatureDifference
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    END
    """

    try:
            logging.info("Starting data loading into SQL Server")

            cursor = conn.cursor()

            data = df.values.tolist()

            data_with_keys = [
                (row[0], row[15], *row)
                for row in data
            ]

            cursor.executemany(query, data_with_keys)


            conn.commit()
            logging.info("Data loading completed successfully")

            print(f"{cursor.rowcount} records inserted successfully!")
    except pyodbc.Error as e:
            logging.exception("Database loading failed")

            conn.rollback()
            print(f"Database error: {e}")

    finally:

        if 'cursor' in locals():
            cursor.close()

        conn.close()
        logging.info("Database connection closed")

if __name__ == "__main__":
    load_weather()
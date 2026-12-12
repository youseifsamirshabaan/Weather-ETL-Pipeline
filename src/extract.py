import requests
import json
from pathlib import Path
import time
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

if not API_KEY:
    raise ValueError("OPENWEATHER_API_KEY is missing from .env file")

def extract_weather():

    CITIES = {
        "Alexandria": {"lat": 31.2001, "lon": 29.9187},
        "Cairo": {"lat": 30.0444, "lon": 31.2357},
        "Giza": {"lat": 30.0131, "lon": 31.2089},
        "Tanta": {"lat": 30.7865, "lon": 31.0004},
        "Mansoura": {"lat": 31.0409, "lon": 31.3785}
    }

    API_URL = "https://api.openweathermap.org/data/2.5/weather"


    def request_with_retry(city_name, latitude, longitude):

        params = {
            "lat": latitude,
            "lon": longitude,
            "appid": API_KEY,
            "units": "metric"
        }

        for i in range(4):
            try:
                response = requests.get(
                    API_URL,
                    params=params,
                    timeout=10
                )

                print(f"{city_name}: {response.status_code}")

                if response.status_code == 400:
                    print("Bad request")
                    return None

                elif response.status_code == 401:
                    raise RuntimeError("Unauthorized - Invalid API Key")

                elif response.status_code == 403:
                    raise RuntimeError("Forbidden - Access Denied")

                elif response.status_code == 404:
                    print("The City Not Found")
                    return None

                elif response.status_code == 200:
                    print(f"{city_name}: Success")
                    return response.json()

                elif 500 <= response.status_code <= 599:
                    print("Server Error")

                    if i != 3:
                        time.sleep(2 ** (i + 1))

                elif response.status_code == 429:
                    print("Too Many Requests")

                    if i != 3:
                        retry_after = float(
                            response.headers.get("Retry-After", "5")
                        )
                        retry_after = min(retry_after, 30)
                        time.sleep(retry_after)

            except (
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError
            ):
                print(f"{city_name}: Connection/Timeout Error")

                if i != 3:
                    time.sleep(2 ** (i + 1))

        print(f"{city_name}: All retry attempts failed")
        return None


    

    all_weather_data = []

    for city_name, coordinates in CITIES.items():

        try:
            data = request_with_retry(
                city_name,
                coordinates["lat"],
                coordinates["lon"]
            )

            if data is not None:
                all_weather_data.append({
                    "target_city": city_name,
                    "weather_data": data
                })

                print(f"{city_name}: Data extracted successfully")

            else:
                print(f"{city_name}: Extraction failed")

        except RuntimeError as error:
            print(f"Pipeline stopped: {error}")
            raise

    if all_weather_data:

        project_root = Path(__file__).resolve().parent.parent

        output_file = (
            project_root / "data" / "raw" / "raw_weather_data.json"
        )

        output_file.parent.mkdir(parents=True, exist_ok=True)

        with open(output_file, "w", encoding="utf-8") as file:
            json.dump(
                all_weather_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(f"\nTotal extracted cities: {len(all_weather_data)}")
        print(f"Saved to: {output_file}")

    else:
        print("No weather data was extracted.")

if __name__ == "__main__":
    extract_weather()

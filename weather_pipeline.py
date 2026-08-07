import os, csv, requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

CITY = "Cebu City"

API_URL = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

def extract_weather_data(url):
    response = requests.get(url)

    response.raise_for_status()

    return response.json()

def transform_weather_data(raw_data):
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    transformed_record = {
        "timestamp": current_time,
        "city_name": raw_data.get("name"),
        "country": raw_data.get("sys", {}).get("country"),
        "temperature_celsius": raw_data.get("main", {}).get("temp"),
        "humidity_percent": raw_data.get("main", {}).get("humidity"),
        "condition": raw_data.get("weather", [{}])[0].get("main"),
        "description": raw_data.get("weather", [{}])[0].get("description"),
        "wind_speed_mps": raw_data.get("wind", {}).get("speed")
    }

    return transformed_record

def load_to_csv(record, filename="weather_data.csv"):
    """Loads a weather record safely into a CSV file using DictWriter to handle special characters."""
    file_exists = os.path.isfile(filename)

    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=record.keys())

        if not file_exists:
            writer.writeheader()

        writer.writerow(record)

def run_pipeline():
    """Orchestrates the end-to-end execution of the ETL pipeline."""

    try:
        raw_data = extract_weather_data(API_URL)
        clean_record = transform_weather_data(raw_data)
        load_to_csv(clean_record)

        print(f"Pipeline executed successfully! Record appended for {CITY}.")

    except requests.exceptions.RequestException as error:
        print(f"API request failed: {error}")
    except IOError as error:
        print(f"File writing failed: {error}")

if __name__ == "__main__":
    run_pipeline()
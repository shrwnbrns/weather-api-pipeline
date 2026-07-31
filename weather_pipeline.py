import os, requests
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

API_KEY = os.getenv("API_KEY")
city = "Cebu City"

# Basic URL for Cebu weather
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url, timeout=5)
data = response.json()

if response.status_code == 200:
    # 3. Data Transformation: Parse and clean the specific data points
    weather_record = {
        "city_name": data["name"],
        "country": data["sys"]["country"],
        "temperature_celsius": data["main"]["temp"],
        "humidity_percent": data["main"]["humidity"],
        "condition": data["weather"][0]["main"],
        "description": data["weather"][0]["description"],
        "wind_speed_ms": data["wind"]["speed"]
    }

    # Display the transformed data record
    print("=== Cleaned Data Record Ready for Pipeline ===")
    for key, value in weather_record.items():
        print(f"{key}: {value}")
else:
    print("Failed to fetch weather data:", data)        


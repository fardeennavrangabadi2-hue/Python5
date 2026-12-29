
# Project 05: Weather App with Live OpenWeather API
# Python Programming

import os
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load API key from .env file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

# Simple cache to avoid repeated API requests
weather_cache = {}


# Get current weather
def get_weather(city):

    if not API_KEY:
        print("API key not found. Check your .env file.")
        return None

    if city.lower() in weather_cache:
        return weather_cache[city.lower()]

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            WEATHER_URL,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("City not found!")
            return None

        if response.status_code == 401:
            print("Invalid API key!")
            return None

        response.raise_for_status()

        data = response.json()

        weather_cache[city.lower()] = data

        return data

    except requests.exceptions.RequestException as error:
        print("Network error:", error)
        return None


# Display current weather
def display_weather(data):

    print("\n========== CURRENT WEATHER ==========")

    print("City:", data.get("name", "Unknown"))

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("Temperature:", main.get("temp", "N/A"), "°C")
    print("Feels Like:", main.get("feels_like", "N/A"), "°C")
    print("Humidity:", main.get("humidity", "N/A"), "%")
    print("Weather:", weather.get("description", "N/A"))
    print("Wind Speed:", wind.get("speed", "N/A"), "m/s")

    print("======================================")


# Get 5-day forecast
def get_forecast(city):

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            FORECAST_URL,
            params=params,
            timeout=10
        )

        if response.status_code == 401:
            print("Invalid API key!")
            return

        response.raise_for_status()

        data = response.json()

        daily_forecast = {}

        for item in data.get("list", []):

            date = item["dt_txt"].split(" ")[0]

            # Select one forecast entry per day
            if date not in daily_forecast:
                daily_forecast[date] = item

        print("\n========== 5-DAY FORECAST ==========")

        print("{:<15} {:<12} {}".format(
            "Date", "Temp (°C)", "Weather"
        ))

        print("-" * 50)

        for date, item in list(daily_forecast.items())[:5]:

            temp = item["main"]["temp"]

            description = item["weather"][0]["description"]

            print("{:<15} {:<12} {}".format(
                date, temp, description
            ))

        print("=" * 50)

    except requests.exceptions.RequestException as error:
        print("Forecast error:", error)


# Main application
def main():

    print("\n====================================")
    print("       LIVE WEATHER APPLICATION")
    print("====================================")

    print("Welcome to Weather App!")

    while True:

        city = input(
            "\nEnter city name (blank to exit): "
        ).strip()

        if not city:
            print("\nThank you for using Weather App!")
            break

        data = get_weather(city)

        if data:

            display_weather(data)

            get_forecast(city)


# Run application
if __name__ == "__main__":
    main()

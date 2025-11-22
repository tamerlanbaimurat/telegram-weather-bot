"""
Weather service to fetch weather data based on location coordinates
"""
import requests
import logging
from typing import Dict, Optional
from config import WEATHER_API_URL

logger = logging.getLogger(__name__)


class WeatherService:
    """Service to fetch weather information"""

    @staticmethod
    def get_weather(latitude: float, longitude: float) -> Optional[Dict]:
        """
        Fetch weather data for given coordinates using Open-Meteo API (free)

        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate

        Returns:
            Dictionary with weather data or None if request fails
        """
        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,precipitation",
                "temperature_unit": "celsius",
                "wind_speed_unit": "kmh",
                "timezone": "auto",
            }

            response = requests.get(WEATHER_API_URL, params=params, timeout=10)
            response.raise_for_status()

            data = response.json()
            current = data.get("current", {})

            weather_info = {
                "temperature": current.get("temperature_2m"),
                "humidity": current.get("relative_humidity_2m"),
                "wind_speed": current.get("wind_speed_10m"),
                "precipitation": current.get("precipitation"),
                "weather_code": current.get("weather_code"),
                "timezone": data.get("timezone"),
            }

            logger.info(
                f"Successfully fetched weather for ({latitude}, {longitude}): {weather_info}"
            )
            return weather_info

        except requests.exceptions.RequestException as e:
            logger.error(f"Error fetching weather data: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error in weather service: {e}")
            return None

    @staticmethod
    def weather_description(weather_code: int) -> str:
        """
        Convert WMO weather code to description

        Args:
            weather_code: WMO weather code

        Returns:
            Human-readable weather description
        """
        # WMO Weather interpretation codes
        codes = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Foggy",
            48: "Foggy",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snow",
            73: "Moderate snow",
            75: "Heavy snow",
            77: "Snow grains",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            85: "Slight snow showers",
            86: "Heavy snow showers",
            95: "Thunderstorm",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail",
        }
        return codes.get(weather_code, "Unknown")


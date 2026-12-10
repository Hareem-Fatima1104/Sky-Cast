"""OpenWeatherMap integration and response normalization for SkyCast."""
import os
import requests


BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
REQUEST_TIMEOUT_SECONDS = 10


class WeatherAPIError(Exception):
    """A safe, user-facing error returned by the weather service layer."""

    def __init__(self, message, code="weather_error", status_code=502):
        super().__init__(message)
        self.message = message
        self.code = code
        self.status_code = status_code


def get_current_weather(city):
    """
    Fetch current weather for a city and return a consistent Python dictionary.

    OpenWeatherMap's metric units provide temperature in Celsius and wind
    speed in metres per second.
    """
    api_key = os.getenv("OPENWEATHERMAP_API_KEY", "").strip()
    if not api_key:
        raise WeatherAPIError(
            "The weather service is not configured yet. Please add your "
            "OpenWeatherMap API key to the .env file.",
            code="api_key_missing",
            status_code=503
        )

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(
            BASE_URL,
            params=params,
            timeout=REQUEST_TIMEOUT_SECONDS
        )
    except requests.exceptions.Timeout:
        raise WeatherAPIError(
            "The weather service took too long to respond. Please try again.",
            code="service_timeout",
            status_code=504
        )
    except requests.exceptions.ConnectionError:
        raise WeatherAPIError(
            "Could not connect to the weather service. Check your internet connection.",
            code="connection_error",
            status_code=503
        )
    except requests.exceptions.RequestException:
        raise WeatherAPIError(
            "A network error occurred while retrieving weather information.",
            code="network_error",
            status_code=502
        )

    if response.status_code == 404:
        raise WeatherAPIError(
            f"We couldn't find weather information for '{city}'. Check the spelling and try again.",
            code="city_not_found",
            status_code=404
        )
    if response.status_code == 401:
        raise WeatherAPIError(
            "The weather API key was rejected. Check that your key is correct and active.",
            code="invalid_api_key",
            status_code=503
        )
    if response.status_code == 429:
        raise WeatherAPIError(
            "The weather service request limit has been reached. Please try again later.",
            code="rate_limit",
            status_code=429
        )
    if response.status_code != 200:
        raise WeatherAPIError(
            "The weather service is temporarily unavailable. Please try again later.",
            code="upstream_error",
            status_code=502
        )

    try:
        payload = response.json()
        condition = payload["weather"][0]
        main = payload["main"]
        wind = payload["wind"]
        city_name = payload["name"]
        country = payload.get("sys", {}).get("country", "")
        icon_code = condition["icon"]

        return {
            "city": city_name,
            "country": country,
            "temperature": round(float(main["temp"])),
            "feels_like": round(float(main["feels_like"])),
            "description": condition["description"].capitalize(),
            "condition": condition["main"],
            "humidity": int(main["humidity"]),
            "wind_speed": round(float(wind["speed"]), 1),
            "wind_unit": "m/s",
            "icon": icon_code,
            "icon_url": f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
        }
    except (ValueError, TypeError, KeyError, IndexError):
        raise WeatherAPIError(
            "The weather service returned an unexpected response. Please try again.",
            code="invalid_response",
            status_code=502
        )

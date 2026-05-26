import httpx
import os
from models import WeatherResponse, Condition, CityResult

BASE_URL = "https://api.weatherapi.com/v1"


def _api_key() -> str:
    key = os.getenv("WEATHER_API_KEY", "")
    if not key:
        raise RuntimeError("WEATHER_API_KEY environment variable is not set")
    return key


async def get_current_weather(city: str) -> WeatherResponse:
    url = f"{BASE_URL}/current.json"
    params = {"key": _api_key(), "q": city, "aqi": "no"}

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)

    if response.status_code == 400:
        raise ValueError(f"City '{city}' not found")
    if response.status_code == 401:
        raise RuntimeError("Invalid API key")
    response.raise_for_status()

    data = response.json()
    loc = data["location"]
    cur = data["current"]

    return WeatherResponse(
        city=loc["name"],
        country=loc["country"],
        region=loc["region"],
        local_time=loc["localtime"],
        temp_c=cur["temp_c"],
        temp_f=cur["temp_f"],
        feels_like_c=cur["feelslike_c"],
        feels_like_f=cur["feelslike_f"],
        condition=Condition(
            text=cur["condition"]["text"],
            icon="https:" + cur["condition"]["icon"],
        ),
        humidity=cur["humidity"],
        wind_kph=cur["wind_kph"],
        wind_mph=cur["wind_mph"],
        wind_dir=cur["wind_dir"],
        visibility_km=cur["vis_km"],
        uv_index=cur["uv"],
        precip_mm=cur["precip_mm"],
    )


async def search_cities(query: str) -> list[CityResult]:
    if len(query) < 2:
        return []

    url = f"{BASE_URL}/search.json"
    params = {"key": _api_key(), "q": query}

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)

    response.raise_for_status()
    return [
        CityResult(name=c["name"], region=c["region"], country=c["country"])
        for c in response.json()
    ]

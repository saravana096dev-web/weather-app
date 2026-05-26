from pydantic import BaseModel


class Condition(BaseModel):
    text: str
    icon: str


class WeatherResponse(BaseModel):
    city: str
    country: str
    region: str
    local_time: str
    temp_c: float
    temp_f: float
    feels_like_c: float
    feels_like_f: float
    condition: Condition
    humidity: int
    wind_kph: float
    wind_mph: float
    wind_dir: str
    visibility_km: float
    uv_index: float
    precip_mm: float


class CityResult(BaseModel):
    name: str
    region: str
    country: str

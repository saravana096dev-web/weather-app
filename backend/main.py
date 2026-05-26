from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

import weather_service
from models import WeatherResponse, CityResult

load_dotenv()

app = FastAPI(title="Weather API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/api/weather/{city}", response_model=WeatherResponse)
async def get_weather(city: str):
    try:
        return await weather_service.get_current_weather(city)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/search", response_model=list[CityResult])
async def search_cities(q: str = Query(default="", min_length=1)):
    try:
        return await weather_service.search_cities(q)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
def root():
    return {"message": "Weather API is running. Visit /docs for API documentation."}

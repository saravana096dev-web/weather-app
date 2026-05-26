# ── Imports ───────────────────────────────────────────────────────────────────
# FastAPI  - the web framework that handles HTTP routes
# HTTPException - used to send error responses (404, 500) back to the browser
# Query - lets us define and validate query parameters like ?q=London
from fastapi import FastAPI, HTTPException, Query

# CORSMiddleware - allows the browser (frontend) to call this backend
# Without this, the browser blocks requests from a different origin (e.g. file:// → localhost:8000)
from fastapi.middleware.cors import CORSMiddleware

# load_dotenv reads the .env file and loads WEATHER_API_KEY into the environment
from dotenv import load_dotenv

# Our own modules
import weather_service                        # business logic that calls WeatherAPI.com
from models import WeatherResponse, CityResult  # Pydantic models that define the response shape


# ── Environment ───────────────────────────────────────────────────────────────
# Must be called before weather_service uses os.getenv("WEATHER_API_KEY")
load_dotenv()


# ── App Setup ─────────────────────────────────────────────────────────────────
# Creates the FastAPI application instance
# title and version appear in the auto-generated /docs page
app = FastAPI(title="Weather API", version="1.0.0")


# ── CORS Middleware ───────────────────────────────────────────────────────────
# Allows any origin (*) to send GET requests to this API
# This is needed because the frontend (index.html) runs in the browser
# at a different origin than localhost:8000
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # accept requests from any domain
    allow_methods=["GET"],  # only GET requests are needed
    allow_headers=["*"],
)


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/api/weather/{city}", response_model=WeatherResponse)
async def get_weather(city: str):
    """
    Returns current weather for a given city.
    {city} is a path parameter — e.g. GET /api/weather/London
    response_model=WeatherResponse tells FastAPI to validate and shape the output.
    """
    try:
        return await weather_service.get_current_weather(city)
    except ValueError as e:
        # ValueError means city was not found — return 404 Not Found
        raise HTTPException(status_code=404, detail=str(e))
    except RuntimeError as e:
        # RuntimeError means something went wrong with the external API — return 500
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/search", response_model=list[CityResult])
async def search_cities(q: str = Query(default="", min_length=1)):
    """
    Returns a list of matching cities for autocomplete.
    q is a query parameter — e.g. GET /api/search?q=Lon
    min_length=1 means FastAPI rejects the request if q is empty.
    """
    try:
        return await weather_service.search_cities(q)
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
def root():
    # Health check endpoint — visit http://localhost:8000 to confirm the server is running
    # Visit http://localhost:8000/docs for the interactive API explorer (built into FastAPI)
    return {"message": "Weather API is running. Visit /docs for API documentation."}

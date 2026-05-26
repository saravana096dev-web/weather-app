# Weather App

A real-time weather app with a React frontend and a Python (FastAPI) backend, powered by [WeatherAPI.com](https://www.weatherapi.com/).

## Features

- Search any city worldwide for current weather
- Autocomplete suggestions as you type
- Toggle between Celsius and Fahrenheit
- Shows temperature, feels like, humidity, wind speed, UV index, visibility, and precipitation
- Responsive glassmorphism UI

## Project Structure

```
weather-app/
├── backend/
│   ├── main.py              # FastAPI routes
│   ├── weather_service.py   # Calls WeatherAPI.com
│   ├── models.py            # Pydantic response models
│   ├── requirements.txt     # Python dependencies
│   └── .env                 # API key (not committed)
└── frontend/
    ├── index.html           # React app (via CDN, no Node.js needed)
    └── style.css            # Styles
```

## Tech Stack

| Layer    | Technology                        |
|----------|-----------------------------------|
| Frontend | React 18 (CDN), Babel Standalone  |
| Backend  | Python, FastAPI, Uvicorn          |
| HTTP     | httpx (async API calls)           |
| Data     | WeatherAPI.com                    |

## Setup

### 1. Get a free API key

Sign up at [weatherapi.com](https://www.weatherapi.com/) and copy your API key.

### 2. Configure the backend

```bash
cd backend
```

Create a `.env` file:

```
WEATHER_API_KEY=your_api_key_here
```

### 3. Install dependencies

Using `uv` (recommended):

```bash
uv venv .venv
uv pip install --python .venv -r requirements.txt
```

Or using pip:

```bash
pip install -r requirements.txt
```

### 4. Start the backend server

```bash
.\.venv\Scripts\uvicorn.exe main:app --reload
```

The API will be available at `http://localhost:8000`.  
Interactive API docs: `http://localhost:8000/docs`

### 5. Open the frontend

Open `frontend/index.html` directly in your browser — no build step needed.

## API Endpoints

| Method | Endpoint               | Description                        |
|--------|------------------------|------------------------------------|
| GET    | `/api/weather/{city}`  | Get current weather for a city     |
| GET    | `/api/search?q={query}`| Autocomplete city search           |
| GET    | `/`                    | Health check                       |

## Example

```
GET /api/weather/London
GET /api/search?q=Lon
```

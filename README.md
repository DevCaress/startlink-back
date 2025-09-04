# SpaceX Data API

A FastAPI-based backend service that retrieves data from the SpaceX API, processes it, and exposes it through a RESTful API with caching and clean architecture.

## Features

- **Clean Architecture**: Separation of concerns with domain, infrastructure, and application layers
- **Caching**: In-memory caching with configurable TTL to minimize SpaceX API calls
- **RESTful API**: Well-structured endpoints with proper error handling
- **Data Processing**: Aggregation and transformation of SpaceX data
- **Filtering & Sorting**: Advanced query capabilities for all endpoints
- **Pagination**: Efficient data retrieval with limit/offset pagination
- **Auto Documentation**: Interactive API docs via FastAPI/Swagger

## API Endpoints

### Dashboard
- `GET /api/dashboard/` - Summary statistics and key metrics

### Rockets
- `GET /api/rockets/` - List all rockets with optional filtering
- `GET /api/rockets/{rocket_id}` - Get specific rocket details

### Launches
- `GET /api/launches/` - List launches with filtering, sorting, and pagination
- `GET /api/launches/{launch_id}` - Get specific launch details

### Starlink
- `GET /api/starlink/` - List Starlink satellites with pagination

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Configuration

Environment variables can be set in `.env` file:

- `HOST`: Server host (default: 0.0.0.0)
- `PORT`: Server port (default: 8000)
- `DEBUG`: Debug mode (default: true)
- `SPACEX_API_BASE_URL`: SpaceX API base URL
- `SPACEX_API_TIMEOUT`: API request timeout in seconds
- `CACHE_TTL`: Cache time-to-live in seconds
- `REDIS_URL`: Redis URL for production caching (optional)

## Architecture
# Enterprise Integration Hub

A Flask-based backend service that integrates multiple external APIs into a unified workflow — featuring request routing, response aggregation, and JSON data transformation.

---

## Features

- **API Request Routing** — Route requests to different external APIs based on a target key
- **Response Aggregation** — Call multiple APIs in one request and receive combined results
- **JSON Transformation** — Normalize different API response formats into a unified schema
- **Tested Endpoints** — Unit tests for all routes using `pytest`

---

## Project Structure

```
enterprise-integration-hub/
├── app/
│   ├── __init__.py       # App factory
│   ├── routes.py         # API endpoints
│   ├── aggregator.py     # External API calls & normalization
│   └── transformer.py    # JSON data transformation
├── tests/
│   └── test_routes.py    # Unit tests
├── run.py                # Entry point
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/enterprise-integration-hub.git
cd enterprise-integration-hub
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the server
```bash
python run.py
```

Server runs at `http://localhost:5000`

---

## API Endpoints

| Method | Endpoint          | Description                              |
|--------|-------------------|------------------------------------------|
| GET    | `/api/health`     | Health check                             |
| POST   | `/api/route`      | Route request to a single API target     |
| POST   | `/api/aggregate`  | Aggregate responses from multiple APIs   |
| POST   | `/api/transform`  | Transform JSON data to unified schema    |

---

## Example Requests

### Route to Jokes API
```json
POST /api/route
{
  "target": "jokes"
}
```

### Aggregate Multiple APIs
```json
POST /api/aggregate
{
  "targets": ["jokes", "news"],
  "params": {}
}
```

### Transform Weather Data
```json
POST /api/transform
{
  "source_format": "weather_api",
  "data": {
    "city": "Bengaluru",
    "temperature_c": "27",
    "description": "Partly cloudy",
    "humidity": "65"
  }
}
```

---

## Running Tests

```bash
pytest tests/
```

---

## Tech Stack

- **Python 3.10+**
- **Flask 3.0**
- **Requests**
- **Pytest**

---

## Author

**Narasimhulu Tummala**  
[LinkedIn](https://linkedin.com/in/narasimhulu) | narasimhulut568@gmail.com

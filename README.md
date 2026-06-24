# Zap Deployment Service

A robust, production-grade REST API backend service built with Python Flask and SQLite to ingest, seed, and serve deployment event data.

## Features

- **Layered Architecture**: Clean separation of concerns with Routes, Services, Repositories, and Database layers.
- **SQLite Database Persistence**: Robust data persistence with proper SQL indexing on service/status columns.
- **Automatic Seeding**: Seeds the database with 40 realistic mock deployment events on startup if the database is empty.
- **CORS Enabled**: Configured for cross-origin requests.
- **Robust Test Suite**: 100% route testing using `pytest`.

---

## Quick Start (Run in under 2 minutes)

### 1. Prerequisites
Ensure you have **Python 3.8+** installed. You can check your version with:
```bash
python3 --version
```

### 2. Setup Virtual Environment & Install Dependencies
Run the following commands in the project root directory:

```bash
# 1. Create a virtual environment
python3 -m venv venv

# 2. Activate the virtual environment
source venv/bin/activate

# 3. Install required packages
pip install -r requirements.txt
```

### 3. Seed the Database (Optional)
To populate the SQLite database with 40 mock deployment events:
```bash
python data_seeder.py
```

### 4. Run the Service
Start the Flask server:
```bash
python run.py
```
The server will start on **`http://localhost:5000`**. 

> [!NOTE]
> The service automatically initializes the schema inside `deployments.db` on startup if it doesn't exist, but it will *not* seed the database automatically. Seeding must be explicitly done using `python data_seeder.py`.

---

## Running Tests
To run the automated test suite, execute:
```bash
python -m pytest
```

---

## API Endpoints

### 1. Healthcheck
- **Endpoint**: `GET /`
- **Response**: `200 OK`
- **Example Output**:
  ```json
  {
    "service": "zap-deployment-service",
    "status": "healthy",
    "version": "1.0.0",
    "endpoints": {
      "list_deployments": "GET /deployments",
      "get_deployment": "GET /deployments/<id>",
      "create_deployment": "POST /deployments"
    }
  }
  ```

### 2. List Deployments
- **Endpoint**: `GET /deployments`
- **Query Parameters**:
  - `service` (optional): Filter deployments by service name (e.g., `billing-api`)
  - `status` (optional): Filter deployments by status (e.g., `failed`, `success`, `running`, `queued`, `cancelled`)
- **Example Request**: `GET http://localhost:5000/deployments?service=billing-api&status=failed`
- **Response**: `200 OK`
- **Example Output**:
  ```json
  [
    {
      "id": "deploy_104",
      "service": "billing-api",
      "status": "failed",
      "duration": 320,
      "timestamp": "2026-06-21T09:32:00Z",
      "commit_sha": "abc123"
    }
  ]
  ```

### 3. Get Deployment Details
- **Endpoint**: `GET /deployments/<id>`
- **Example Request**: `GET http://localhost:5000/deployments/deploy_104`
- **Response**: `200 OK` (or `404 Not Found` if the ID is missing)
- **Example Output**:
  ```json
  {
    "id": "deploy_104",
    "service": "billing-api",
    "status": "failed",
    "duration": 320,
    "timestamp": "2026-06-21T09:32:00Z",
    "commit_sha": "abc123"
  }
  ```

### 4. Ingest a Deployment Event
- **Endpoint**: `POST /deployments`
- **Headers**: `Content-Type: application/json`
- **Example Request**: `POST http://localhost:5000/deployments`
- **Body**:
  ```json
  {
    "id": "deploy_new_200",
    "service": "payment-gateway",
    "status": "success",
    "duration": 185,
    "timestamp": "2026-06-23T11:15:00Z",
    "commit_sha": "f1a2b3"
  }
  ```
- **Response**: `201 Created` (returns the created object) or `400 Bad Request` if payload validation fails.

---

## Directory Structure
```
zap-deployment-service/
├── app/
│   ├── __init__.py      # App factory, Blueprints & CORS setup
│   ├── config.py        # Settings for Dev, Prod, and Testing (in-memory SQLite)
│   ├── database.py      # SQLite connection lifecycles and schema creation
│   ├── repository.py    # Database queries & insert operations (SQL execution)
│   ├── routes.py        # Controller blueprints handling routes & HTTP responses
│   ├── seed.py          # Mock deployment generators (40+ items)
│   └── service.py       # Validation logic & business rules layer
├── tests/
│   ├── conftest.py      # Pytest app/db fixtures
│   └── test_routes.py   # Complete integration suite for API endpoints
├── run.py               # Main app launcher
├── data_seeder.py       # Standalone database seeder script
├── requirements.txt     # Service dependencies
└── README.md            # Documentation & setup guide
```

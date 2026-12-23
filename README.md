## Tea Inventory API (FastAPI Layered CRUD)

A clean, production-style RESTful CRUD API built with FastAPI and Pydantic, designed around a layered architecture (`routes`, `controllers`, `services`, `schemas`, and `exceptions`).

This project demonstrates separation of concerns, automated input sanitization, centralized global exception handling, and standardized JSON response envelopes.

<br>

## Key Features

• **Layered Architecture**: Clean separation between HTTP routing, controller orchestration, business logic, data validation, and custom error handling.

• **Pydantic Input Sanitization**: Uses `Annotated` with `StringConstraints` to automatically strip whitespace, normalize casing, and enforce minimum lengths on incoming payloads.

• **Standardized Response Envelope**: Every API response—whether a `201 Created` success or a `404 Not Found` error—follows a uniform `ApiResponseEnvelope` structure (`success`, `status_code`, `message`, `data`, `error`).

• **Domain-Driven Exceptions**: Business logic raises framework-agnostic exceptions (`BadRequestError`, `DuplicateResourceError`, `ResourceNotFoundError`) caught globally via FastAPI `@app.exception_handler` hooks.

• **Auto-Generated Interactive Docs**: Built-in Swagger UI and ReDoc documentation powered by OpenAPI.


<br>



## Project Structure

![Tea API Architecture Diagram](./assets/diagram.svg)

<br>

## Tech Stack
• **Language**: Python 3.10+

• **Framework**: FastAPI

• **Validation**: Pydantic v2

• **Server**: Uvicorn (via fastapi[standard])

<br>
<br>

## Getting Started

<br>

## 1. Clone the Repository

```bash
git clone https://github.com/IamdebashisD/fastapi-clean-architecture-crud.git

cd fastapi-clean-architecture-crud.git
```
<br>

## 2. Create and Activate a Virtual Environment
```bash
# Create virtual environment
python -m venv .venv

# Activate on Windows
.venv\Scripts\activate

# Activate on macOS / Linux
source .venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

_(Or install directly with pip install "fastapi[standard]")_



## 4. Run the Development Server

```bash
uvicorn app.main:app --reload
```

Once running, open your browser to:

• **Swagger UI Docs**: `http://127.0.0.1:8000/docs`

• **ReDoc Docs**: `http://127.0.0.1:8000/redoc`


<br>
<br>
<br>

## API Endpoints


| Method | Endpoint | Description | Success Status |
| :--- | :--- | :--- | :--- |
| `POST` | `/teas` | Register a new tea profile | `201 Created` |
| `GET` | `/teas` | Retrieve all tea profiles | `200 OK` |
| `GET` | `/teas/{tea_id}` | Retrieve a single tea profile by ID | `200 OK` |
| `PUT` | `/teas/{tea_id}` | Update an existing tea profile | `200 OK` |
| `DELETE` | `/teas/{tea_id}` | Delete a tea profile by ID | `200 OK` |

<br>

## Example Requests & Responses


## Create a Tea (`POST /teas`)

**Request Body:**

```json
{
  "name": "  oolong  ",
  "origin": "taiwan"
}
```

_Note: Supported regions are currently `india`, `japan`, `taiwan`, and `america`._

**Success Response (`201 Created`):**
```json
{
  "success": true,
  "status_code": 201,
  "message": "New tea profile registered successfully.",
  "data": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "name": "Oolong",
    "origin": "Taiwan"
  },
  "error": null
}
```

### Error Response Example (`404 Not Found`)

**Response Body:**
```json
{
  "success": false,
  "status_code": 404,
  "message": "Requested tea resource with ID '999' could not be found.",
  "data": null,
  "error": {
    "resource_name": "Tea",
    "resource_id": "999"
  }
}
```
<br>
<br>
<br>

## Future Improvements

• Replace the in-memory mock list with a persistent database (**MongoDB** or **MySQL/PostgreSQL**).

• Add a `TeaUpdate` schema for partial updates (`PATCH /teas/{tea_id}`).

• Add unit and integration tests using **Pytest** and FastAPI's `TestClient`.
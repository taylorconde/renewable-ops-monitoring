import os
import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI, HTTPException, Header, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest, Counter
from typing import Optional
from pathlib import Path
import asyncio

app = FastAPI(
    title="Renewable Operations Monitoring API",
    description="API para laboratório de monitoramento e troubleshooting",
    version="1.0.0"
)

HTTP_REQUESTS_TOTAL = Counter(
    "renewable_http_requests_total",
    "Total HTTP requests processed by the Renewable API.",
    ["method", "endpoint", "status_code"],
)

def read_db_password():
    password_file = os.getenv("DB_PASSWORD_FILE")
    print(password_file)

    if not password_file:
        raise RuntimeError("DB_PASSWORD_FILE is required")

    return Path(password_file).read_text(encoding="utf-8").strip()

def read_api_token():
    token_file = os.getenv("API_TOKEN_FILE")

    if not token_file:
        raise RuntimeError("API_TOKEN_FILE is required")

    return Path(token_file).read_text(encoding="utf-8").strip()

def get_db_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "renewable"),
        user=os.getenv("DB_USER", "app_user"),
        password=read_db_password(),
        row_factory=dict_row,
        connect_timeout=3,
    )

plants=[
    {
        "id": 1,
        "name": "Solar Plant CE-01",
        "type": "solar",
        "status": "online",
        "power_mw": 42.5
    },
    {
        "id": 2,
        "name": "Solar Plant CE-02",
        "type": "wind",
        "status": "online",
        "power_mw": 78.3
    },
    {
        "id": 3,
        "name": "Solar Plant PI-01",
        "type": "solar",
        "status": "maintenance",
        "power_mw": 0
    }
]

@app.middleware("http")
async def collect_http_request_metrics(request: Request, call_next):
    response = await call_next(request)

    route = request.scope.get("route")
    endpoint = getattr(route, "path", "unmatched")

    HTTP_REQUESTS_TOTAL.labels(
        method=request.method,
        endpoint=endpoint,
        status_code=str(response.status_code),
    ).inc()

    return response

@app.get("/")
def root():
    return {
        "service": "renewable-operations-api",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/plants")
def get_plants():
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, name, plant_type AS type, status, power_mw
                    FROM plants
                    ORDER BY id;
                """)
                rows = cursor.fetchall()

        return rows

    except psycopg.Error as error:
        print(f"Database error while listing plants: {error}")
        raise HTTPException(
            status_code=500,
            detail="Database unavailable"
        ) from error

@app.get("/plants/{plant_id}")
def get_plant(plant_id: int):
    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT id, name, plant_type AS type, status, power_mw
                    FROM plants
                    WHERE id = %s;
                """, (plant_id,))
                plant = cursor.fetchone()

    except psycopg.Error as error:
        print(f"Database error while getting plant {plant_id}: {error}")
        raise HTTPException(
            status_code=500,
            detail="Database unavailable"
        ) from error

    if plant is None:
        raise HTTPException(
            status_code=404,
            detail="Plant not found"
        )

    return plant

@app.get("/simulate/error")
def simulate_error():
    raise HTTPException(
        status_code=500,
        detail="Internal service failure"
    )

@app.get("/simulate/slow")
async def simulate_slow():
    await asyncio.sleep(5)

    return {
        "status": "completed",
        "response_time": "5 seconds"
    }

@app.get("/simulate/bad-request")
def simulate_bad_request(value: int):

    if value < 0:
        raise HTTPException(
            status_code=400,
            detail="Value cannot be negative"
        )

    return {
        "value": value,
        "status": "valid"
    }

@app.get("/simulate/auth")
def simulate_auth(
        authorization: Optional[str] = Header(default=None)
):

    if authorization is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    if authorization != f"Bearer {read_api_token()}":
        raise HTTPException(
            status_code=401,
            detail="Invalide token"
        )

    return {
        "status": "authenticated"
    }

@app.get("/simulate/admin")
def simulate_admin(
        role: Optional[str] = Header(default=None)
):

    if role is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )

    if role != "admin":
        raise HTTPException(
            status_code=403,
            detail="Permission denied"
        )

    return {
        "status": "authorized",
        "message": "Welcome administrator"
    }

@app.get("/simulate/calculation-error")
def calculation_error():

    value = 100
    divisor = 0

    result = value / divisor

    return {
        "result": result
    }

@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )

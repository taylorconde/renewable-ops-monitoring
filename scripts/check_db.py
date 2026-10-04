import os
import psycopg
from pathlib import Path

def read_db_password():
    password_file = os.getenv("DB_PASSWORD_FILE")

    if not password_file:
        raise RuntimeError("DB_PASSWORD_FILE is required")

    return Path(password_file).read_text(encoding="utf-8").strip()

connection_config = {
    "host": os.getenv("DB_HOST", "127.0.0.1"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "renewable"),
    "user": os.getenv("DB_USER", "app_user"),
    "password": read_db_password()
}

try:
    with psycopg.connect(**connection_config, connect_timeout=3) as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT current_user, current_database();")
            user, database = cursor.fetchone()

    print("STATUS: OK")
    print(f"User: {user}")
    print(f"Database: {database}")

except psycopg.OperationalError as error:
    print("STATUS: CRITICAL")
    print(f"Database connection failed: {error}")
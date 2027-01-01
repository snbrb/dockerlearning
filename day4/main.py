import os

import psycopg
from fastapi import FastAPI

app = FastAPI()

DATABASE_URL = os.environ["DATABASE_URL"]


@app.get("/users")
def get_users():
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT id, name FROM users")
            rows = cursor.fetchall()

    return [
        {"id": row[0], "name": row[1]}
        for row in rows
    ]
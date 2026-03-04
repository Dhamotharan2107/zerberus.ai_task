import psycopg2
import psycopg2.extras
import os
from dotenv import load_dotenv

load_dotenv()

SERVICE_URI = os.getenv("DATABASE_URL")

def get_connection():
    conn = psycopg2.connect(SERVICE_URI)
    return conn


def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id          SERIAL       PRIMARY KEY,
                name        VARCHAR(100) NOT NULL,
                email       VARCHAR(100) NOT NULL UNIQUE,
                department  VARCHAR(100) NOT NULL,
                salary      NUMERIC      NOT NULL
            )
        """)
        conn.commit()
        print("Table ready.")
    except Exception as e:
        print("Error creating table:", e)
    finally:
        cursor.close()
        conn.close()
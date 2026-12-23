import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

DATABASE_FILE = DATA_DIR / "moneymate.db"


def getConnection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DATABASE_FILE)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def initializeDatabase():
    schema_file = PROJECT_ROOT / "database" / "schema.sql"
    connection = getConnection()
    try:
        with schema_file.open("r", encoding="utf-8") as file:
            schema = file.read()
        connection.executescript(schema)
        connection.commit()
    finally:
        connection.close()

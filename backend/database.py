
import os
from pathlib import Path

import mariadb
from dotenv import load_dotenv


# Ielade projekta iestatijumus no .env faila
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


# Izveido savienojumu ar MariaDB datubazi
def get_db_connection():
    connection = mariadb.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    return connection


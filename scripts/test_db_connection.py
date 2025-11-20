"""
Database Connection Test Script

Run this script to verify that the application can connect to the MySQL database
defined in your environment variables.

Usage:
    python scripts/test_db_connection.py
"""
# python -m scripts.test_db_connection
from sqlalchemy import text

from app.config.database import engine
from app.config.settings import settings


def main() -> None:
    print("==========================================")
    print("🔌 Database Connection Test")
    print("==========================================")
    print(f"Database URL: mysql://{settings.DB_USER}:***@{settings.DB_HOST}:{settings.DB_PORT}/{settings.DB_NAME}")

    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            value = result.scalar()
            if value == 1:
                print("✅ Connection successful! (SELECT 1 returned 1)")
            else:
                print("⚠️ Connection established but unexpected result:", value)
    except Exception as exc:
        print("❌ Connection failed!")
        print(f"Error: {exc}")
    else:
        print("==========================================")
        print("🎉 Database connection is working properly.")
        print("==========================================")


if __name__ == "__main__":
    main()


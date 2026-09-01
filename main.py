import os
import time
from sqlalchemy import create_engine, text

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

def main():
    print("Проверка подключения к PostgreSQL...")
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print(f"Подключено к: {result.scalar()}")

    print("Парсер готов к работе!")

if __name__ == "__main__":
    main()
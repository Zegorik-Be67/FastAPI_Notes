from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()

# Строка подключения
SQLALCHEMY_DATABASE_URL = os.environ.get('DATABASE_URL')

# Создаём движок
engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Фабрика сессий (менеджер запросов)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Базовый класс (models.Model)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Используем синхронный SQLite
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./qna.db"
)

# Создаем engine (синхронный)
engine = create_engine(
    DATABASE_URL,
    echo=True,
    connect_args={"check_same_thread": False}
)

# Создаем сессию (синхронную)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# Синхронная зависимость для БД
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
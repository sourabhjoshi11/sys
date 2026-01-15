from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase,sessionmaker

# Format: postgresql+asyncpg://user:password@host:port/database
DATABASE_URL = "postgresql://postgres:    @localhost:5432/postgres"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)

Base = DeclarativeBase()
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

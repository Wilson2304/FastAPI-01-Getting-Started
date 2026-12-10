from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}, # Disable single thread check for sqlite as fastapi handles
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # Each session is a DB transaction


class Base(DeclarativeBase):
    pass


def get_db(): # FastAPI calls this for dependency injection to create and clean up sessions
    with SessionLocal() as db:
        yield db
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}, # Disable single thread check for sqlite as fastapi handles
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False # Prevent issue with expired object on commit
) # Each session is a DB transaction


class Base(DeclarativeBase):
    pass


async def get_db(): # FastAPI calls this for dependency injection to create and clean up sessions
    async with AsyncSessionLocal() as session:
        yield session
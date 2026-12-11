from sqlalchemy.ext.asyncio import create_async_engine,async_sessionmaker, AsyncSession
from app.core.config import settings

postgres_url = f"postgresql+asyncpg://{settings.postgres_user}:{settings.postgres_password}@{settings.postgres_host}:{settings.postgres_port}/{settings.postgres_db}"
engine = create_async_engine(postgres_url, echo=True)
Session = async_sessionmaker(engine,class_=AsyncSession,autocommit=False,autoflush=False)

async def get_db():
    async with Session() as session:
        yield session

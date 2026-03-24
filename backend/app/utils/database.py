from collections.abc import AsyncGenerator

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.utils.config import settings

engine = create_async_engine(settings.postgres_url, echo=False, future=True)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

mongo_client = AsyncIOMotorClient(settings.mongodb_url)
mongo_db: AsyncIOMotorDatabase = mongo_client[settings.mongodb_db_name]


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session


def get_mongo_db() -> AsyncIOMotorDatabase:
    return mongo_db

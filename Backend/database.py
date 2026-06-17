import os
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

# Получаем URL из docker-compose и адаптируем под асинхронный драйвер asyncpg
DATABASE_URL = os.getenv("DATABASE_URL", "").replace("postgresql://", "postgresql+asyncpg://")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL environment variable is not set")

# Создаем асинхронный движок
engine = create_async_engine(DATABASE_URL, echo=True)

# Фабрика для создания сессий
async_session = async_sessionmaker(engine, expire_on_commit=False)

# Базовый класс для всех будущих моделей таблиц
class Base(DeclarativeBase):
    pass

# Зависимость (Dependency) для внедрения сессии БД в эндпоинты FastAPI
async def get_db() -> AsyncSession:
    async with async_session() as session:
        yield session


from sqlalchemy.ext.asyncio import create_async_engine ,  async_sessionmaker

from app.config import settings


engine = create_async_engine(settings.database_url)
SessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False,autoflush=False)

async def get_db():
    async with SessionLocal() as db:
        yield db
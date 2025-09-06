import asyncio
from database.db import engine
from database.models import Base



async def init_models():
    print("🔄 Подключаемся к базе...")
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Таблицы успешно созданы!")

if __name__ == "__main__":
    asyncio.run(init_models())

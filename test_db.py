import asyncio
from sqlalchemy import text
from database.db import async_session

async def test():
    async with async_session() as session:
        result = await session.execute(text("SELECT 1"))
        print("✅ Результат запроса:", result.scalar())

if __name__ == "__main__":
    asyncio.run(test())

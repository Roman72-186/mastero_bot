from sqlalchemy import select
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, FileResponse
from database.db import async_session, engine
from database.models import Base, Enterprise, Application
from datetime import datetime, date, time

app = FastAPI()

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/form")
async def get_form():
    return FileResponse("webapp/static/form.html")

@app.post("/api/create_application")
async def create_application(request: Request):
    data = await request.json()

    async with async_session() as session:
        try:
            # проверка предприятия
            result = await session.execute(
                select(Enterprise).where(Enterprise.name == data["company"])
            )
            enterprise = result.scalar_one_or_none()

            if not enterprise:
                enterprise = Enterprise(
                    name=data["company"],
                    phone=data["phone"]
                )
                session.add(enterprise)
                await session.flush()

            # преобразуем строки в объекты date/time
            visit_date = datetime.strptime(data["date"], "%Y-%m-%d").date()
            visit_time = datetime.strptime(data["time"], "%H:%M").time()

            # создаём заявку
            app_record = Application(
                enterprise_id=enterprise.id,
                printer_model=data["model"],
                description=data["problem"],
                visit_date=visit_date,
                visit_time=visit_time,
                telegram_id=data.get("telegram_id")  # 🔹 берём id из формы
            )
            session.add(app_record)

            await session.commit()
            return JSONResponse({"status": "ok", "message": "Заявка сохранена!"})

        except Exception as e:
            await session.rollback()
            return JSONResponse({"status": "error", "message": str(e)})
        
        

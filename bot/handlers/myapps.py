from aiogram import Router, types
from aiogram.filters import Command
from database.db import async_session
from database.models import Application, Enterprise
from sqlalchemy import select

router = Router()

@router.message(Command("myapps"))
async def cmd_myapps(message: types.Message):
    user_id = str(message.from_user.id)

    async with async_session() as session:
        result = await session.execute(
            select(Application, Enterprise)
            .join(Enterprise)
            .where(Application.telegram_id == user_id)
            .order_by(Application.created_at.desc())
            .limit(5)
        )
        rows = result.all()

    if not rows:
        await message.answer("📭 У вас пока нет заявок.")
        return

    text = "📋 <b>Ваши заявки:</b>\n\n"
    for app, ent in rows:
        text += (
            f"🆔 Заявка #{app.id}\n"
            f"🏢 Предприятие: {ent.name}\n"
            f"🖨️ Принтер: {app.printer_model}\n"
            f"📅 Дата: {app.visit_date} {app.visit_time}\n"
            f"📌 Статус: {app.status}\n\n"
        )

    await message.answer(text)

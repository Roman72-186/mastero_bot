from aiogram import Router, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    """
    Приветственное сообщение + кнопка для открытия формы заявки.
    """
    # Кнопка WebApp
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📝 Оставить заявку",
                    url="http://127.0.0.1:8000/form"
                )
            ]
        ]
    )

    # Сообщение пользователю
    text = (
        "👋 Добро пожаловать в компанию <b>МастерО</b>!\n\n"
        "Мы занимаемся ремонтом и обслуживанием оргтехники, "
        "а также заправкой картриджей.\n\n"
        "Нажмите кнопку ниже, чтобы оставить заявку ⬇️"
    )

    await message.answer(text, reply_markup=kb)

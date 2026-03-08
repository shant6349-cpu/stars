import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command

# Твой токен
TOKEN = "8440988064:AAGfda8D2xueN7iSddKMlBcXbYq5AxqZw8k"
bot = Bot(token=TOKEN)
dp = Dispatcher()

# Кнопки
def get_kb():
    buttons = [
        [types.KeyboardButton(text="👤 3D Аватар"), types.KeyboardButton(text="🛒 Карточка WB")],
        [types.KeyboardButton(text="🎬 Оживление фото"), types.KeyboardButton(text="👨‍💻 Мастер")]
    ]
    return types.ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("Студия tg_AI_SHANT приветствует тебя! Выбери услугу:", reply_markup=get_kb())

@dp.message(F.text == "👤 3D Аватар")
async def serv_1(message: types.Message):
    await message.answer("👤 3D Аватар — 500р. Присылай фото мастеру @blyad_ara_0")

@dp.message(F.text == "🛒 Карточка WB")
async def serv_2(message: types.Message):
    await message.answer("🛒 Дизайн карточек — от 300р. Пиши мастеру @blyad_ara_0")

@dp.message(F.text == "🎬 Оживление фото")
async def serv_3(message: types.Message):
    await message.answer("🎬 Оживим фото за 400р! Пиши мастеру @blyad_ara_0")

@dp.message(F.text == "👨‍💻 Мастер")
async def serv_4(message: types.Message):
    await message.answer("👨‍💻 Связь с мастером: @blyad_ara_0")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
import logging
import asyncio
import random
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = "8877584708:AAFxMoA2G9hycKrsGsvR8nw-ebX7HaSo0t0"
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

blocked_users = set()
DELAY = 5


class BotStates(StatesGroup):
    waiting_for_name_confirm = State()


def start_button():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Начать", callback_data="start_bot", style="success")]
    ])

def name_confirm_buttons():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да", callback_data="name_yes", style="success")],
        [InlineKeyboardButton(text="Нет", callback_data="name_no", style="danger")]
    ])

def blocked_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Написать @kuqox", url="https://t.me/kuqox", style="primary")]
    ])

def compliment_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Ещё", callback_data="more_compliment", style="primary")],
        [InlineKeyboardButton(text="Хватит", callback_data="stop_compliments", style="danger")]
    ])


def is_blocked(user_id: int) -> bool:
    return user_id in blocked_users

def block_user(user_id: int):
    blocked_users.add(user_id)


# ==================== КОМПЛИМЕНТЫ ====================
COMPLIMENTS = [
    "Ты такая красивая, что у меня сердце выпрыгивает из груди.",
    "Твои глаза — как два океана, в которых хочется утонуть.",
    "Когда ты улыбаешься, весь мир становится ярче.",
    "Ты не просто девушка, ты произведение искусства.",
    "У тебя такая энергетика, что хочется быть рядом вечно.",
    "Ты как лучик света в моей серой жизни.",
    "Твоя улыбка — это мой любимый фильм, который я готов пересматривать бесконечно.",
    "Если бы красота была преступлением, ты бы сидела пожизненно.",
    "Ты такая милая, что я забываю, как дышать.",
    "Твои глаза завораживают, как звёзды в ночном небе.",
    "Ты лучше любого заката, который я когда-либо видел.",
    "У тебя невероятная аура, рядом с тобой хочется быть лучше.",
    "Твоя улыбка лечит душу, даже если она не болела.",
    "Ты как редкий цветок — красивая, уникальная, желанная.",
    "Каждый раз, когда ты появляешься, я чувствую бабочек в животе.",
    "Ты делаешь этот мир чуточку добрее только своим присутствием.",
    "Твои волосы — как шёпот ветра, который хочется слышать вечно.",
    "Ты — моя самая любимая мысль в голове.",
    "Если бы я был художником, я бы рисовал только тебя.",
    "Ты такая классная, что даже роботы влюбляются."
]


# ==================== СТАРТ ====================
@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    
    if is_blocked(user_id):
        await message.answer(
            random.choice([
                "Ты и так красотка! Зачем тебе опять слушать это от бота?",
                "Нет, теперь давай пиши в лс!",
                "Ты уже всё знаешь... Не надо повторять!"
            ]),
            reply_markup=blocked_keyboard()
        )
        return
    
    await state.clear()
    
    msg = await message.answer(
        "Привет, что ты сюда зашла то?",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    await message.answer(
        "Ладно, я шучу.\n\nЖми кнопку ниже.",
        reply_markup=start_button()
    )


# ==================== НАЧАЛО ====================
@dp.callback_query(F.data == "start_bot")
async def start_bot(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            random.choice([
                "Ты и так красотка!",
                "Пиши в лс @kuqox",
                "Не надо повторять!"
            ]),
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    await callback.message.delete()
    
    msg = await callback.message.answer(
        "Ты самая красивая...\n\nТы вообще модель, серьёзно.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    await callback.message.answer(
        "Хочешь узнать, на кого ты похожа?",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Узнать", callback_data="know", style="primary")]
        ])
    )
    await callback.answer()


# ==================== УЗНАТЬ ====================
@dp.callback_query(F.data == "know")
async def know(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            "Пиши в лс @kuqox",
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    await callback.message.delete()
    
    msg = await callback.message.answer(
        "Ты похожа на красивую и самую самую милую девушку...",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Почему твоя улыбка такая красивая?",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Представь, если бы ты была звездой... Как бы мне тяжело было до тебя достать.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Хотя нет... Ради тебя я бы на всё пошёл.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Давай представим, что ты далеко в космосе... А я на земле.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    await callback.message.answer(
        "Что смущаешься?"
    )
    await asyncio.sleep(DELAY)
    
    msg = await callback.message.answer(
        "Я уже вижу твою улыбку...\n\nА ну покажи ширее улыбку!",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Ну и зачем ты мне показываешь? Я же робот.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Ладно, в любом случае я действую по скрипту.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Нравится такой бот?\n\nЕго сделал @kuqox",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Ну этот... как его зовут там...",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    await callback.message.answer(
        "Наверное... Никита?",
        reply_markup=name_confirm_buttons()
    )
    await callback.answer()


# ==================== ИМЯ - ДА ====================
@dp.callback_query(F.data == "name_yes")
async def name_yes(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    block_user(user_id)
    
    await callback.message.delete()
    
    msg = await callback.message.answer(
        "Я так и знал!\n\nЛадно, красотка, спасибо за выделенное время.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "ТЕБЕ НЕДОСТАТОЧНО????",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Бля, давай лучше ты напишешь этому...",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    msg = await callback.message.answer(
        "Как его зовут то...",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    await callback.message.answer(
        "Никита же!\n\nВот ему и пиши!",
        reply_markup=blocked_keyboard()
    )
    await callback.answer()


# ==================== ИМЯ - НЕТ ====================
@dp.callback_query(F.data == "name_no")
async def name_no(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            "Пиши в лс @kuqox",
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    await callback.message.delete()
    
    await callback.message.answer(
        "А кто тогда?\n\nНаверное... Никита?",
        reply_markup=name_confirm_buttons()
    )
    await callback.answer()


# ==================== НОВЫЕ ПОДКАТЫ ====================
@dp.callback_query(F.data == "more_compliment")
async def more_compliment(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            "Пиши в лс @kuqox",
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    compliment = random.choice(COMPLIMENTS)
    
    msg = await callback.message.answer(
        compliment,
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    await callback.message.answer(
        "Хочешь ещё?",
        reply_markup=compliment_keyboard()
    )
    await callback.answer()


@dp.callback_query(F.data == "stop_compliments")
async def stop_compliments(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            "Пиши в лс @kuqox",
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    await callback.message.delete()
    
    msg = await callback.message.answer(
        "Ну и ладно...\n\nТы всё равно самая красивая.",
        parse_mode="Markdown"
    )
    await asyncio.sleep(DELAY)
    await msg.delete()
    
    await callback.message.answer(
        "На этом всё. Я недостаточно хорош, чтобы любоваться тобой.",
        reply_markup=blocked_keyboard()
    )
    await callback.answer()


# ==================== НЕИЗВЕСТНЫЕ ====================
@dp.message()
async def unknown(message: types.Message):
    user_id = message.from_user.id
    
    if is_blocked(user_id):
        await message.answer(
            random.choice([
                "Ты и так красотка! Зачем тебе опять слушать это от бота?",
                "Нет, теперь давай пиши в лс!",
                "Ты уже всё знаешь... Не надо повторять!"
            ]),
            reply_markup=blocked_keyboard()
        )
        return
    
    await message.answer(
        "Нажми /start, чтобы начать!",
        parse_mode="Markdown"
    )


# ==================== ЗАПУСК ====================
async def main():
    await bot.delete_webhook()
    print("БОТ ЗАПУЩЕН!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

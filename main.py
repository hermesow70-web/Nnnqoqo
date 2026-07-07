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

# Хранилище для заблокированных пользователей
blocked_users = set()


# ==================== СОСТОЯНИЯ ====================
class BotStates(StatesGroup):
    waiting_for_name_confirm = State()


# ==================== КНОПКИ ====================
def start_button():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🚀 Начать", callback_data="start_bot", style="success")]
    ])

def name_confirm_buttons():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="✅ Да", callback_data="name_yes", style="success")],
        [InlineKeyboardButton(text="❌ Нет", callback_data="name_no", style="danger")]
    ])

def blocked_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💬 Написать @kuqox", url="https://t.me/kuqox", style="primary")]
    ])


# ==================== ПРОВЕРКА БЛОКИРОВКИ ====================
def is_blocked(user_id: int) -> bool:
    return user_id in blocked_users

def block_user(user_id: int):
    blocked_users.add(user_id)


# ==================== СТАРТ ====================
@dp.message(Command("start"))
async def start(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    
    if is_blocked(user_id):
        await message.answer(
            random.choice([
                "🌸 *Ты и так красотка!* 😊\nЗачем тебе опять слушать это от бота? 💕",
                "😏 *Нет, теперь давай пиши в лс!* 💬\n@kuqox",
                "💖 *Ты уже всё знаешь...* 😘\nНе надо повторять!"
            ]),
            parse_mode="Markdown",
            reply_markup=blocked_keyboard()
        )
        return
    
    await state.clear()
    
    msg = await message.answer(
        "🌸 *Привет, что ты сюда зашла то?* 😏",
        parse_mode="Markdown"
    )
    await asyncio.sleep(3)
    await msg.delete()  # ✅ УДАЛЯЕТСЯ
    
    msg = await message.answer(
        "🌝 *Ладно, я шучу!* 🤭\n\nЖми кнопку 👇",
        parse_mode="Markdown",
        reply_markup=start_button()
    )
    # ЭТО НЕ УДАЛЯЕТСЯ — там кнопка


# ==================== НАЧАЛО ====================
@dp.callback_query(F.data == "start_bot")
async def start_bot(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            random.choice([
                "🌸 *Ты и так красотка!* 😊",
                "😏 *Пиши в лс @kuqox* 💬",
                "💖 *Не надо повторять!* 😘"
            ]),
            parse_mode="Markdown",
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    await callback.message.delete()  # ✅ УДАЛЯЕТСЯ (кнопка "Начать")
    
    msg = await callback.message.answer(
        "💖 *Ты самая красивая...* 😳\n\n🌺 *Ты вообще модель, ебать!* 😍",
        parse_mode="Markdown"
    )
    await asyncio.sleep(3)
    await msg.delete()  # ✅ УДАЛЯЕТСЯ
    
    msg = await callback.message.answer(
        "🌸 *Хочешь узнать, на кого ты похожа?* 👀",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="💗 УЗНАТЬ", callback_data="know", style="primary")]
        ])
    )
    # ЭТО НЕ УДАЛЯЕТСЯ — там кнопка
    await callback.answer()


# ==================== УЗНАТЬ ====================
@dp.callback_query(F.data == "know")
async def know(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            "😏 *Пиши в лс @kuqox* 💬",
            parse_mode="Markdown",
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    await callback.message.delete()  # ✅ УДАЛЯЕТСЯ (кнопка "УЗНАТЬ")
    
    msgs = []
    
    msg = await callback.message.answer(
        "🌺 *Ты похожа на красивую и самую самую милую девушку...* 😳💕",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "💗 *Почему твоя улыбка такая красивая?* 😊✨",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "⭐ *Представь, если бы ты была звездой...*\nКак бы мне тяжело было до тебя достать... 😩💫",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "🌠 *Хотя не-не-не!* 😤\nРади тебя я бы *достал*! 🚀💪",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "🌌 *Давай представим, что ты далеко в космосе...*\n🌍 *А я на земле...* 💫",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "😏 *Что смущаешься?* 🥰",
        parse_mode="Markdown"
    )
    # ❌ НЕ УДАЛЯЕТСЯ (ты сказала не удалять)
    
    await asyncio.sleep(3)
    
    msg = await callback.message.answer(
        "😊 *Я уже вижу твою улыбку...* 💕\n\n👀 *А ну покажи ширее улыбку!* 😁✨",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ через 2 сек (я сделал 3)
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "🤖 *Ну и зачем ты мне показываешь?*\nЯ же робот! 🤖😂",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "😅 *Ладно, в любом случае я действую по скрипту...* 📜🤖",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "💗 *Нравится такой бот?* 😊\n\n👨‍💻 *Его сделал @kuqox* 🚀",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "🤔 *Ну этот... как его зовут там...* 🤔💭",
        parse_mode="Markdown"
    )
    msgs.append(msg)
    await asyncio.sleep(3)
    for m in msgs:
        try:
            await m.delete()  # ✅ УДАЛЯЕТСЯ
        except:
            pass
    msgs.clear()
    
    msg = await callback.message.answer(
        "🧐 *Наверное... Никита?* 🤔",
        parse_mode="Markdown",
        reply_markup=name_confirm_buttons()
    )
    # ❌ НЕ УДАЛЯЕТСЯ — там кнопки
    await callback.answer()


# ==================== ИМЯ - ДА ====================
@dp.callback_query(F.data == "name_yes")
async def name_yes(callback: types.CallbackQuery):
    user_id = callback.from_user.id
    block_user(user_id)
    
    await callback.message.delete()  # ✅ УДАЛЯЕТСЯ (кнопки Да/Нет)
    
    msg = await callback.message.answer(
        "😎 *Я так и знал!* 😏💪\n\n💕 *Ладно, красотка, спасибо за выделенное время...* 💖\n😘 *Сердечко тебе!* ❤️",
        parse_mode="Markdown"
    )
    await asyncio.sleep(3)
    await msg.delete()  # ✅ УДАЛЯЕТСЯ
    
    msg = await callback.message.answer(
        "😤 *ТЕБЕ НЕДОСТАТОЧНО????* 😡",
        parse_mode="Markdown"
    )
    await asyncio.sleep(3)
    await msg.delete()  # ✅ УДАЛЯЕТСЯ
    
    msg = await callback.message.answer(
        "🙄 *Бля, давай лучше ты напишешь этому...* ✍️",
        parse_mode="Markdown"
    )
    await asyncio.sleep(3)
    await msg.delete()  # ✅ УДАЛЯЕТСЯ
    
    msg = await callback.message.answer(
        "🤔 *Как его зовут то...* 🤔💭",
        parse_mode="Markdown"
    )
    await asyncio.sleep(3)
    await msg.delete()  # ✅ УДАЛЯЕТСЯ
    
    msg = await callback.message.answer(
        "😎 *Никита же!* 😏\n\n💬 *Вот ему и пиши!* 👇",
        parse_mode="Markdown",
        reply_markup=blocked_keyboard()
    )
    # ❌ НЕ УДАЛЯЕТСЯ — там кнопка
    
    await callback.answer()


# ==================== ИМЯ - НЕТ ====================
@dp.callback_query(F.data == "name_no")
async def name_no(callback: types.CallbackQuery):
    if is_blocked(callback.from_user.id):
        await callback.message.answer(
            "😏 *Пиши в лс @kuqox* 💬",
            parse_mode="Markdown",
            reply_markup=blocked_keyboard()
        )
        await callback.answer()
        return
    
    await callback.message.delete()  # ✅ УДАЛЯЕТСЯ (кнопки Да/Нет)
    
    msg = await callback.message.answer(
        "🤔 *А кто тогда?* 😏\n\n🧐 *Наверное... Никита?* 🤔💭",
        parse_mode="Markdown",
        reply_markup=name_confirm_buttons()
    )
    # ❌ НЕ УДАЛЯЕТСЯ — там кнопки
    await callback.answer()


# ==================== НЕИЗВЕСТНЫЕ ====================
@dp.message()
async def unknown(message: types.Message):
    user_id = message.from_user.id
    
    if is_blocked(user_id):
        await message.answer(
            random.choice([
                "🌸 *Ты и так красотка!* 😊\nЗачем тебе опять слушать это от бота? 💕",
                "😏 *Нет, теперь давай пиши в лс!* 💬\n@kuqox",
                "💖 *Ты уже всё знаешь...* 😘\nНе надо повторять!"
            ]),
            parse_mode="Markdown",
            reply_markup=blocked_keyboard()
        )
        return
    
    await message.answer(
        "😊 *Нажми /start, чтобы начать!* 🚀",
        parse_mode="Markdown"
    )


# ==================== ЗАПУСК ====================
async def main():
    await bot.delete_webhook()
    print("🚀 БОТ ЗАПУЩЕН!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

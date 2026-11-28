import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

BOT_TOKEN = "9215285496:AAFJ41aeSrjlTB0DjMMPpLdxZ0Wh1wc6MgI"
SUPPORT_LINK = "https://t.me/coo_vernost"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def get_main_menu():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="⭐ Личный кабинет", callback_data="profile"),
        InlineKeyboardButton(text="🔍 Подобрать анкету", callback_data="find_girl")
    )
    builder.row(
        InlineKeyboardButton(text="💬 Поддержка", callback_data="support"),
        InlineKeyboardButton(text="📖 О нас", callback_data="info")
    )
    builder.row(
        InlineKeyboardButton(text="📝 Заполнить анкету", callback_data="apply")
    )
    builder.row(
        InlineKeyboardButton(text="🚀 Открыть приложение", url="https://t.me/твой_бот/app") 
    )
    return builder.as_markup()

def get_profile_menu():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="💳 Пополнить", callback_data="deposit"),
        InlineKeyboardButton(text="💸 Вывести", callback_data="withdraw")
    )
    builder.row(
        InlineKeyboardButton(text="❤️ Избранное", callback_data="favorites")
    )
    builder.row(
        InlineKeyboardButton(text="💱 Сменить валюту", callback_data="currency")
    )
    builder.row(
        InlineKeyboardButton(text="⬅️ Назад", callback_data="main_menu")
    )
    return builder.as_markup()

def get_support_menu():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="👨‍💻 Написать в поддержку", url=SUPPORT_LINK)
    )
    builder.row(
        InlineKeyboardButton(text="⬅️ Назад", callback_data="main_menu")
    )
    return builder.as_markup()

def get_find_girl_menu():
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="⬅️ Назад", callback_data="main_menu")
    )
    return builder.as_markup()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    text = (
        "👋 Добро пожаловать в <b>Velux Agency</b>!\n\n"
        "Здесь вы найдете лучшие анкеты и качественный сервис.\n"
        "Выберите нужный раздел ниже:"
    )
    await message.answer_photo(
        photo="https://i.ibb.co/6PZ8Z9x/placeholder.jpg",
        caption=text,
        reply_markup=get_main_menu(),
        parse_mode="HTML"
    )

@dp.callback_query(F.data == "main_menu")
async def back_to_main(callback: types.CallbackQuery):
    await callback.message.delete()
    await cmd_start(callback.message)
    await callback.answer()

@dp.callback_query(F.data == "profile")
async def show_profile(callback: types.CallbackQuery):
    text = (
        "👤 <b>Ваш профиль Velux Agency</b>\n\n"
        "⭐ Ваш рейтинг: <b>0.0/5</b>\n"
        "🆔 Ваш ID: <code>{}</code>\n"
        "💳 Баланс: <b>0.00 RUB</b>\n"
        "📦 Проведено встреч: <b>0</b>\n\n"
        "📅 Дата регистрации: <b>11/27/2026</b>"
    ).format(callback.from_user.id)
    
    await callback.message.edit_caption(
        caption=text,
        reply_markup=get_profile_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "support")
async def show_support(callback: types.CallbackQuery):
    text = (
        "🛠 <b>Служба заботы Velux Agency</b>\n\n"
        "Наши специалисты на связи круглосуточно и готовы решить любой вопрос:\n\n"
        "• Бронирование и перенос встреч\n"
        "• Проблемы с оплатой или выводом\n"
        "• Технические неполадки в боте\n"
        "• Жалобы и предложения по улучшению\n\n"
        "Нажмите кнопку ниже, чтобы открыть диалог с оператором:"
    )
    await callback.message.edit_caption(
        caption=text,
        reply_markup=get_support_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "find_girl")
async def find_girl(callback: types.CallbackQuery):
    text = (
        "🔍 <b>Поиск анкеты</b>\n\n"
        "Введите код модели, чтобы найти конкретную девушку, "
        "или воспользуйтесь фильтрами (в разработке)."
    )
    await callback.message.edit_caption(
        caption=text,
        reply_markup=get_find_girl_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

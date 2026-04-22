import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Инициализация бота и диспетчера
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("Переменная окружения BOT_TOKEN не задана")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


# ── Обработчик /start ──────────────────────────────────────────────────────────
@dp.message(Command("start"))
async def cmd_start(message: Message) -> None:
    user = message.from_user
    await message.answer(
        f"👋 Привет, {user.first_name}!\n\n"
        "Я — <b>AI-агент</b>, готов помочь тебе с любыми задачами.\n\n"
        "📋 <b>Доступные команды:</b>\n"
        "/start — приветствие и справка\n"
        "/task  — передать задачу агенту\n\n"
        "Просто напиши /task и опиши, что нужно сделать.",
        parse_mode="HTML",
    )


# ── Обработчик /task ───────────────────────────────────────────────────────────
@dp.message(Command("task"))
async def cmd_task(message: Message) -> None:
    # Получаем текст после команды, например: /task Напиши резюме
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip():
        await message.answer(
            "📝 <b>Укажи задачу</b> после команды.\n\n"
            "Пример:\n"
            "<code>/task Напиши краткое резюме по теме машинного обучения</code>",
            parse_mode="HTML",
        )
        return

    task_text = args[1].strip()
    logger.info("Получена задача от %s (id=%s): %s", message.from_user.username, message.from_user.id, task_text)

    # Уведомляем пользователя о получении задачи
    await message.answer(
        f"⚙️ <b>Задача принята:</b>\n<i>{task_text}</i>\n\n"
        "🔄 Агент обрабатывает запрос...",
        parse_mode="HTML",
    )

    # TODO: здесь подключается логика AI-агента (OpenAI, LangChain, и т.д.)
    result = await process_task(task_text)

    await message.answer(
        f"✅ <b>Результат:</b>\n\n{result}",
        parse_mode="HTML",
    )


async def process_task(task: str) -> str:
    """
    Заглушка для AI-агента.
    Замените эту функцию на реальный вызов LLM / агентной логики.
    """
    await asyncio.sleep(1)  # имитация задержки обработки
    return (
        f"Агент обработал задачу:\n«{task}»\n\n"
        "ℹ️ Это демо-ответ. Подключите LLM в функции <code>process_task()</code> в файле <code>bot.py</code>."
    )


# ── Обработчик произвольных сообщений ─────────────────────────────────────────
@dp.message()
async def echo_handler(message: Message) -> None:
    await message.answer(
        "Я понимаю только команды 👇\n"
        "/start — справка\n"
        "/task  — передать задачу агенту"
    )


# ── Точка входа ────────────────────────────────────────────────────────────────
async def main() -> None:
    logger.info("Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

# 🤖 telegram-ai-agents-bot

AI агенты для задач пользователей через Telegram

## Описание

Telegram-бот на базе [aiogram 3](https://docs.aiogram.dev/), который принимает задачи от пользователей и передаёт их AI-агентам для обработки. Реализованы базовые команды `/start` и `/task`, а также точка расширения для подключения LLM (OpenAI, LangChain, и т.д.).

## Команды бота

| Команда | Описание |
|---------|----------|
| `/start` | Приветствие и список команд |
| `/task <текст>` | Передать задачу AI-агенту |

## Быстрый старт

### 1. Клонировать репозиторий

```bash
git clone https://github.com/Passuer/telegram-ai-agents-bot.git
cd telegram-ai-agents-bot
```

### 2. Создать виртуальное окружение и установить зависимости

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

### 3. Настроить токен бота

```bash
cp .env.example .env
```

Открой `.env` и вставь токен, полученный от [@BotFather](https://t.me/BotFather):

```
BOT_TOKEN=your_telegram_bot_token_here
```

### 4. Запустить бота

```bash
python bot.py
```

## Структура проекта

```
telegram-ai-agents-bot/
├── bot.py              # Основной файл бота
├── requirements.txt    # Зависимости Python
├── .env.example        # Шаблон переменных окружения
├── .gitignore          # Исключения Git
├── LICENSE             # MIT лицензия
└── README.md           # Документация
```

## Расширение: подключение LLM

В файле `bot.py` найди функцию `process_task()` и замени заглушку на вызов реального агента:

```python
# Пример с OpenAI
from openai import AsyncOpenAI

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

async def process_task(task: str) -> str:
    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": task}],
    )
    return response.choices[0].message.content
```

## Лицензия

[MIT](LICENSE)

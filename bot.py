# -*- coding: utf-8 -*-
"""
FinetuneDatasetBot — сбор датасета для файнтюна.
/add → вопрос → ответ → запись в dataset.jsonl (формат messages: system, user, assistant).
"""
import json
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

from config import BOT_TOKEN, DATASET_FILE, SYSTEM_PROMPT

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

KEY_STATE = "dataset_state"
KEY_QUESTION = "dataset_question"
STATE_WAIT_QUESTION = "question"
STATE_WAIT_ANSWER = "answer"


def append_to_jsonl(question: str, answer: str) -> None:
    record = {
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question.strip()},
            {"role": "assistant", "content": answer.strip()},
        ]
    }
    line = json.dumps(record, ensure_ascii=False) + "\n"
    with open(DATASET_FILE, "a", encoding="utf-8") as f:
        f.write(line)
    logger.info("Записано в %s", DATASET_FILE)


def count_lines_in_dataset() -> int:
    if not DATASET_FILE.exists():
        return 0
    with open(DATASET_FILE, "r", encoding="utf-8") as f:
        return sum(1 for _ in f if _.strip())


async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Сбор датасета для файнтюна.\n"
        "Команды:\n"
        "/add — добавить пару вопрос–ответ\n"
        "/cancel — отменить ввод\n"
        "/stats — сколько примеров в файле"
    )


async def cmd_add(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data[KEY_STATE] = STATE_WAIT_QUESTION
    context.user_data.pop(KEY_QUESTION, None)
    await update.message.reply_text("Напишите вопрос клиента:")


async def cmd_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    context.user_data.pop(KEY_STATE, None)
    context.user_data.pop(KEY_QUESTION, None)
    await update.message.reply_text("Ввод отменён.")


async def cmd_stats(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    n = count_lines_in_dataset()
    await update.message.reply_text(f"В dataset.jsonl сейчас примеров: {n}")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return
    state = context.user_data.get(KEY_STATE)
    text = update.message.text.strip()

    if state == STATE_WAIT_QUESTION:
        context.user_data[KEY_QUESTION] = text
        context.user_data[KEY_STATE] = STATE_WAIT_ANSWER
        await update.message.reply_text("Напишите ответ:")
        return

    if state == STATE_WAIT_ANSWER:
        question = context.user_data.get(KEY_QUESTION, "")
        context.user_data.pop(KEY_STATE, None)
        context.user_data.pop(KEY_QUESTION, None)
        if not question:
            await update.message.reply_text("Вопрос потерялся. Начните заново: /add")
            return
        try:
            append_to_jsonl(question, text)
            n = count_lines_in_dataset()
            await update.message.reply_text(f"Записано. Всего примеров в файле: {n}")
        except Exception as e:
            logger.exception("Ошибка записи в jsonl")
            await update.message.reply_text(f"Ошибка записи: {e}")


def main() -> None:
    if not BOT_TOKEN:
        print("Задайте BOT_TOKEN в .env или переменной окружения.")
        return
    DATASET_FILE.parent.mkdir(parents=True, exist_ok=True)

    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("add", cmd_add))
    app.add_handler(CommandHandler("cancel", cmd_cancel))
    app.add_handler(CommandHandler("stats", cmd_stats))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("FinetuneDatasetBot запущен. Файл: %s", DATASET_FILE)
    app.run_polling(allowed_updates=Update.ALL_TYPES)


if __name__ == "__main__":
    main()

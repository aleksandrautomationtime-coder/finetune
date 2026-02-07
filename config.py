# -*- coding: utf-8 -*-
import os
from pathlib import Path

from dotenv import load_dotenv
load_dotenv(Path(__file__).resolve().parent / ".env")

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()

DATASET_DIR = Path(__file__).resolve().parent
DATASET_FILE = DATASET_DIR / "dataset.jsonl"
EDITABLE_FILE = DATASET_DIR / "dataset_edit.txt"

SYSTEM_PROMPT = (
    "Ты консультант строительной компании КаркасДом. "
    "Отвечай кратко, по делу, на русском. "
    "Не придумывай цены и сроки — опирайся только на типовую информацию."
)

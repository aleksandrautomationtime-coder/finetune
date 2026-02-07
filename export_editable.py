# -*- coding: utf-8 -*-
"""Экспорт dataset.jsonl в dataset_edit.txt для правок текста."""
import json
from config import DATASET_FILE, EDITABLE_FILE

BLOCK_SEP = "==="
QUESTION_LABEL = "QUESTION:"
ANSWER_LABEL = "ANSWER:"


def export() -> None:
    if not DATASET_FILE.exists():
        print(f"Файл {DATASET_FILE} не найден.")
        return
    pairs = []
    with open(DATASET_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                data = json.loads(line)
                msgs = data.get("messages", [])
                user_text = ""
                assistant_text = ""
                for m in msgs:
                    role = m.get("role", "")
                    content = (m.get("content") or "").strip()
                    if role == "user":
                        user_text = content
                    elif role == "assistant":
                        assistant_text = content
                if user_text or assistant_text:
                    pairs.append((user_text, assistant_text))
            except (json.JSONDecodeError, TypeError):
                continue
    if not pairs:
        print("Нет записей для экспорта.")
        return
    lines = []
    for q, a in pairs:
        lines.append(BLOCK_SEP)
        lines.append(QUESTION_LABEL)
        lines.append(q)
        lines.append(ANSWER_LABEL)
        lines.append(a)
    lines.append(BLOCK_SEP)
    EDITABLE_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"Экспорт: {len(pairs)} примеров → {EDITABLE_FILE}")


if __name__ == "__main__":
    export()

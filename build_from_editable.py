# -*- coding: utf-8 -*-
"""Сборка dataset.jsonl из отредактированного dataset_edit.txt."""
import json
from config import DATASET_FILE, EDITABLE_FILE, SYSTEM_PROMPT

BLOCK_SEP = "==="
QUESTION_LABEL = "QUESTION:"
ANSWER_LABEL = "ANSWER:"


def parse_editable(content: str) -> list[tuple[str, str]]:
    blocks = content.split(BLOCK_SEP)
    pairs = []
    for block in blocks:
        lines = [ln.rstrip() for ln in block.split("\n")]
        q_lines, a_lines = [], []
        mode = None
        for ln in lines:
            stripped = ln.strip()
            if stripped == QUESTION_LABEL:
                mode = "q"
                continue
            if stripped == ANSWER_LABEL:
                mode = "a"
                continue
            if mode == "q":
                q_lines.append(ln)
            elif mode == "a":
                a_lines.append(ln)
        q_part = "\n".join(q_lines).strip()
        a_part = "\n".join(a_lines).strip()
        if q_part or a_part:
            pairs.append((q_part, a_part))
    return pairs


def build() -> None:
    if not EDITABLE_FILE.exists():
        print(f"Файл {EDITABLE_FILE} не найден. Сначала export_editable.py")
        return
    pairs = parse_editable(EDITABLE_FILE.read_text(encoding="utf-8"))
    if not pairs:
        print("Не найдено пар QUESTION/ANSWER.")
        return
    with open(DATASET_FILE, "w", encoding="utf-8") as f:
        for q, a in pairs:
            record = {
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": q},
                    {"role": "assistant", "content": a},
                ]
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    print(f"Сборка: {len(pairs)} примеров → {DATASET_FILE}")


if __name__ == "__main__":
    build()

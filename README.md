# FinetuneDatasetBot

Telegram-бот для сбора датасета под файнтюн. Команда **/add** → вопрос → ответ → запись в `dataset.jsonl` (формат messages: system, user, assistant).

## Команды в боте

- **/add** — добавить пару вопрос–ответ (бот попросит вопрос, затем ответ).
- **/cancel** — отменить ввод.
- **/stats** — сколько примеров в `dataset.jsonl`.

## Локальный запуск

```bash
cd finetune_bot_upload
pip install -r requirements.txt
```

Создайте `.env` с токеном (скопируйте `.env.example`):

```
BOT_TOKEN=токен_от_BotFather
```

Запуск:

```bash
python bot.py
```

Файлы `dataset.jsonl` и `dataset_edit.txt` создаются при работе бота. Экспорт в текст для правок: `python export_editable.py`. После правок: `python build_from_editable.py`.

---

## Загрузка на GitHub

Загрузите **только эту папку** (все файлы, кроме `.env`):

- `bot.py`, `config.py`, `export_editable.py`, `build_from_editable.py`
- `requirements.txt`, `.env.example`, `.gitignore`, `README.md`
- `colab_run_bot.ipynb` (ноутбук для Colab)

Файл **`.env` не загружайте**. В репозиторий не попадут также `dataset.jsonl` и `dataset_edit.txt` (они в `.gitignore`).

---

## Запуск в Google Colab

1. Залейте эту папку в отдельный репозиторий на GitHub (или добавьте в существующий).
2. Откройте [colab.research.google.com](https://colab.research.google.com).
3. **Файл** → **Загрузить блокнот** → выберите `colab_run_bot.ipynb` из этой папки.
4. В первой ячейке укажите ссылку на **свой** репозиторий с ботом (например `https://github.com/ВАШ_ЛОГИН/finetune-dataset-bot.git`).
5. Выполните ячейки по порядку. В ячейке запуска введите **BOT_TOKEN** по запросу.
6. Не останавливайте выполнение последней ячейки — бот работает, пока она выполняется.

**Важно:** в Colab бот не 24/7. Сессия отключится при неактивности. Данные (`dataset.jsonl`) сохраняются только в среде Colab — для постоянного хранения используйте хостинг (BotHost, Railway и т.п.) или скачивайте файл вручную из Colab.

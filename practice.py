# -*- coding: utf-8 -*-
"""Банк практических задач для сайта.

Задачи взяты с kompege.ru: основная волна 2023–2026, досрочная
волна, апробация, пересдача и резервные дни. Номера совпадают с номерами ЕГЭ.
Данные лежат в kompege_tasks.json (обновляются скриптом fetch_kompege.py).

PRACTICE — словарь «страница -> список задач». Каждая задача:
    id       — стабильный идентификатор (для прогресса в localStorage),
    text     — условие (HTML, LaTeX в \\( \\)),
    answer   — официальный ответ,
    type     — number | text,
    hint     — подсказка,
    solve    — решение (может быть пустым),
    source   — ссылка на исходную задачу kompege.ru,
    comment  — источник/дата (например, «Основная волна 19.06.26»),
    year     — год варианта (для фильтра в тренажёре).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "kompege_tasks.json"

PRACTICE = {}
ALL_TASKS = []


def _rules(text: str) -> str:
    """Описание игры из задания 19 — нужно подпунктам 20 и 21."""
    i = text.find("Будем говорить")
    if i != -1:
        j = text.find("<br", i)
        return text[:j] if j != -1 else text
    # в некоторых вариантах апробации фразы «Будем говорить» нет:
    # правила заканчиваются сразу после условия «В начальный момент …»
    i = text.find("В начальный момент")
    if i != -1:
        j = text.find(".", i)
        if j != -1:
            return text[:j + 1]
    return ""


def _load():
    if not DATA.exists():
        raise SystemExit(
            "Нет kompege_tasks.json — запустите python fetch_kompege.py")
    items = json.loads(DATA.read_text(encoding="utf-8"))
    parents = {it["taskId"]: it for it in items if it["number"] == 19}
    for it in items:
        it.setdefault("solve", "")
        it.setdefault("hint", "")
        # 20 и 21 ссылаются на «игру, описанную в задании 19» — вставляем правила
        if it["number"] in (20, 21):
            parent = parents.get(it["taskId"])
            rules = _rules(parent["text"]) if parent else ""
            if rules:
                it["text"] = (
                    '<details class="rules"><summary>Правила игры '
                    f'(задание 19, {it["comment"]})</summary>'
                    f"<div>{rules}</div></details>" + it["text"])
        PRACTICE.setdefault(it["page"], []).append(it)
        ALL_TASKS.append(it)


_load()


def write_files():
    """Файлы задач (17.txt и т.п.) уже лежат в files/ — их скачал fetch_kompege.py."""
    return None


if __name__ == "__main__":
    for page, items in PRACTICE.items():
        print(f"{page}: {len(items)}")
    print("Всего:", len(ALL_TASKS))

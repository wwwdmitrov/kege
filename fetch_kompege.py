# -*- coding: utf-8 -*-
"""Скачивает задачи с kompege.ru в kompege_tasks.json.

Берём основную волну 2023–2026, досрочную волну, апробацию, пересдачу
и резервные дни. Запуск: python fetch_kompege.py

Скрипт нужен только для обновления банка задач. Сборка сайта (build_site.py)
работает офлайн и читает готовый kompege_tasks.json.
"""
import json
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
API = "https://kompege.ru/api/v1/task/number/{n}"
SITE = "https://kompege.ru/task?id={task_id}"
MAIN_WAVE = re.compile(r"^Основная волна \d{2}\.\d{2}\.(23|24|25|26)$")
EXTRA_WAVE = re.compile(r"^(?:Досроч|Апробац|Пересдач|Резерв)")
NUMBERS = [2, 5, 8, 13, 14, 15, 16, 17, 19, 23, 25]

HINTS = {
    "task02": "Переберите все наборы переменных 0/1 и проверьте формулу. "
              "В ответе — порядок столбцов, а не значения F.",
    "task05": "Смоделируйте алгоритм перебором N. Следите за основанием системы "
              "и за тем, куда приписывается фрагмент.",
    "task08": "Вложенные циклы по буквам/цифрам. Для номера слова счётчик "
              "увеличивается для каждого слова в алфавитном порядке.",
    "task13": "Модуль ipaddress: сеть, маска, число хостов, двоичная запись адреса.",
    "task14": "Переберите x: вручную по степеням основания или строкой "
              "printable[:base] + int(..., base) — но только для base от 2 до 36.",
    "task15": "Два типа: A — число (перебор A, x, y) и A — отрезок "
              "(все границы и точки ±0.01, проверка all(f(x) == 0)).",
    "task16": "Считайте значения по возрастанию n в списке или включите "
              "@lru_cache. Используйте целое деление //.",
    "task17": "Скачайте файл и положите рядом со скриптом под именем 17.txt. "
              "Сначала опорное значение, затем проход по парам/тройкам.",
    "task19_21": "Рекурсия f(s, m): m — сколько ходов осталось. "
                 "Обычный случай: any(h) if m % 2 != 0 else all(h). "
                 "Если в 19 «после неудачного хода Пети» — для 19 используйте return any(h).",
    "task23": "Количество программ считайте рекурсией с @lru_cache, "
              "запрещённая точка возвращает 0.",
    "task25": "Перебирайте только кратные делителю, проверяйте маску через "
              "fnmatch, делители — до sqrt(n). Проверка на простоту: "
              "return True после цикла, а не внутри.",
}


def clean(html: str) -> str:
    html = re.sub(r"<script.*?</script>", "", html or "", flags=re.S | re.I)
    html = re.sub(r"<style.*?</style>", "", html, flags=re.S | re.I)
    # реальные переносы строк в выгрузке — это форматирование разметки
    # (в том числе между <td>, <tr> и перед <table>), а не переводы строк.
    # Настоящие переводы строк в условиях уже заданы тегами <br />.
    html = html.replace("\r\n", " ").replace("\n", " ")
    html = html.replace("\xa0", " ")
    html = re.sub(r"[ \t]{2,}", " ", html)
    return html.strip()


def answer_text(key: str) -> str:
    return (key or "").strip().replace("\\n", "\n")


def answer_type(key: str) -> str:
    k = (key or "").strip()
    if re.fullmatch(r"-?\d+", k):
        return "number"
    if "\n" in k:                       # несколько строк — порядок не важен
        return "set"
    return "text"


def date_key(comment: str) -> int:
    """Ключ сортировки: сначала новые варианты.

    Полная дата ДД.ММ.ГГ; дата без года (ДД.ММ) — это 2023 год;
    иначе берём год из названия («Досрочная волна 2023», «волна 26»).
    """
    c = comment or ""
    m = re.search(r"(\d{2})\.(\d{2})\.(\d{2})", c)
    if m:
        d, mo, y = map(int, m.groups())
        return y * 10000 + mo * 100 + d
    m = re.search(r"(\d{2})\.(\d{2})", c)
    if m:
        d, mo = map(int, m.groups())
        return 23 * 10000 + mo * 100 + d
    m = re.search(r"(20\d{2})", c)
    if m:
        return int(m.group(1)[2:]) * 10000
    m = re.search(r"\b(\d{2})\b", c)
    if m:
        return int(m.group(1)) * 10000
    return 0


def page_of(n: int) -> str:
    return "task19_21" if n in (19, 20, 21) else f"task{n:02d}"


def year_of(t: dict) -> int:
    """Год варианта: сначала дата создания карточки, затем год из подписи.

    В подписях вида «Апробация 17.05» года нет, поэтому createdAt надёжнее.
    """
    m = re.search(r"(20\d{2})", t.get("createdAt") or "")
    if m:
        return int(m.group(1))
    c = t.get("comment") or ""
    m = re.search(r"(20\d{2})", c)
    if m:
        return int(m.group(1))
    m = re.search(r"\d{2}\.\d{2}\.(\d{2})", c)
    if m:
        return 2000 + int(m.group(1))
    return 0


def fetch_number(n: int, retries: int = 3):
    url = API.format(n=n)
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:                      # сеть бывает нестабильной
            print(f"  {n}: попытка {attempt + 1} не удалась ({e})")
            time.sleep(2)
    raise RuntimeError(f"не удалось скачать задание {n}")


def main():
    files_dir = ROOT / "files"
    files_dir.mkdir(exist_ok=True)
    items = []

    for n in NUMBERS:
        tasks = [t for t in fetch_number(n)
                 if MAIN_WAVE.match(t.get("comment") or "")
                 or EXTRA_WAVE.match(t.get("comment") or "")]
        tasks.sort(key=lambda t: date_key(t.get("comment") or ""), reverse=True)
        print(f"№ {n}: {len(tasks)} задач")

        for t in tasks:
            page = page_of(n)
            solve = clean(t.get("solve_text") or "")
            local_files = []
            for f in t.get("files") or []:
                if not f.get("url"):
                    continue
                name = f"{t['taskId']}-{f.get('name') or 'file.txt'}"
                dest = files_dir / name
                if not dest.exists():
                    req = urllib.request.Request(
                        "https://kompege.ru" + f["url"],
                        headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=60) as r:
                        dest.write_bytes(r.read())
                local_files.append({"name": f.get("name") or name,
                                    "href": f"files/{name}"})

            text = clean(t.get("text") or "")
            if local_files:
                links = " ".join(
                    f'<a class="download" href="{x["href"]}" '
                    f'download="{x["name"]}">Скачать {x["name"]}</a>'
                    for x in local_files)
                text = f'<p class="file-line">{links}</p>' + text

            items.append({
                "id": f"k{t['taskId']}",
                "page": page,
                "number": n,
                "taskId": t["taskId"],
                "comment": t.get("comment") or "",
                "source": SITE.format(task_id=t["taskId"]),
                "text": text,
                "answer": answer_text(t.get("key")),
                "type": answer_type(answer_text(t.get("key"))),
                "hint": HINTS[page],
                "solve": solve,
                "difficulty": t.get("difficulty", 0),
                "year": year_of(t),
            })

            # задания 20 и 21 лежат внутри задания 19 как подпункты
            for sub in t.get("subTask") or []:
                sub_n = sub.get("number")
                if sub_n not in (20, 21):
                    continue
                items.append({
                    "id": f"k{t['taskId']}-{sub_n}",
                    "page": page,
                    "number": sub_n,
                    "taskId": t["taskId"],
                    "comment": t.get("comment") or "",
                    "source": SITE.format(task_id=t["taskId"]),
                    "text": clean(sub.get("text") or ""),
                    "answer": answer_text(sub.get("key")),
                    "type": answer_type(answer_text(sub.get("key"))),
                    "hint": HINTS[page],
                    "solve": "",
                    "difficulty": t.get("difficulty", 0),
                    "year": year_of(t),
                })

    items.sort(key=lambda x: (x["page"], -date_key(x["comment"]),
                              x["number"], x["taskId"]))
    (ROOT / "kompege_tasks.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nВсего задач: {len(items)} -> kompege_tasks.json")


if __name__ == "__main__":
    main()

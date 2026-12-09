# -*- coding: utf-8 -*-
"""Генератор статического сайта «ЕГЭ-2026: задания, решаемые кодом».

Запуск: python build_site.py
Результат: index.html, style.css, task*.html, .nojekyll, templates/*.py и *.ipynb
Ссылки на Colab собираются JavaScript'ом из адреса страницы,
поэтому после загрузки на GitHub ничего править вручную не нужно.
"""
from pathlib import Path
from html import escape
import json

from practice import PRACTICE, write_files

ROOT = Path(__file__).resolve().parent
(ROOT / "templates").mkdir(exist_ok=True)

PAGES = [
    ("index.html", "Главная"),
    ("theory.html", "Учебная часть"),
    ("practice.html", "Тренажёр"),
    ("task02.html", "№ 2"),
    ("task05.html", "№ 5"),
    ("task08.html", "№ 8"),
    ("task13.html", "№ 13"),
    ("task14.html", "№ 14"),
    ("task15.html", "№ 15"),
    ("task16.html", "№ 16"),
    ("task17.html", "№ 17"),
    ("task19_21.html", "№ 19–21"),
    ("task23.html", "№ 23"),
    ("task25.html", "№ 25"),
]

TASK_PAGES = [(f, label) for f, label in PAGES if f.startswith("task")]

TOTAL_TASKS = sum(len(v) for v in PRACTICE.values())

CODE = {}

CODE["task02"] = r'''# Задание 2. Истина / ложь формулы
# Нужно вывести все строки таблицы, при которых формула принимает
# заданное значение. В шаблоне — «формула ложна».
print('x y w z')
for x in 0, 1:
    for y in 0, 1:
        for w in 0, 1:
            for z in 0, 1:
                f = x <= y and w or z
                f1 = x <= (y and w or z)
                if f1 == 0:          # поменяйте на f1 == 1, если просят истину
                    print(x, y, w, z)'''

CODE["task05"] = r'''# Задание 5. Системы счисления
# Вариант А: число переводим в двоичную запись
for n in range(1, 101):
    x = bin(n)[2:]
    x = x + '10' if n % 3 == 0 else '10' + x
    r = int(x, 2)
    if r > 100:
        print(n)

# Вариант Б: число переводим в троичную запись
def tr(n):
    s = ''
    while n > 0:
        s = str(n % 3) + s
        n //= 3
    return s

for n in range(1, 101):
    x = tr(n)
    x = x + '10' if n % 3 == 0 else '10' + x
    r = int(x, 3)
    if r > 100:
        print(n)'''

CODE["task08"] = r'''# Задание 8. Перебор слов / чисел / номер в списке

# А) Сколько трёхбуквенных слов из алфавита РАЗГ начинаются с Р, З или Г
alf = 'РАЗГ'
cnt = 0
for a in alf:
    for b in alf:
        for c in alf:
            if a in 'РЗГ':
                cnt += 1
print(cnt)

# Б) Сколько трёхзначных чисел из цифр 01234567, первая не 0, ровно две «7»
cnt = 0
for a in '01234567':
    for b in '01234567':
        for c in '01234567':
            s = a + b + c
            if s[0] != '0' and s.count('7') == 2:
                cnt += 1
print(cnt)

# В) Номер слова в списке (слова в алфавитном порядке!)
# alf — последовательность из условия задания
alf = 'АГДИЛНРЯ'
cnt = 0
for a in alf:
    for b in alf:
        for c in alf:
            for d in alf:
                for e in alf:
                    for f in alf:
                        w = a + b + c + d + e + f
                        cnt += 1
                        if w[0] != 'Я' and w.count('Д') == 3 and cnt % 2 == 0:
                            print(cnt, w)'''

CODE["task13"] = r'''# Задание 13. IP-адреса и маски
from ipaddress import *

# А) Найти сеть по адресу и маске
net = ip_network('224.37.249.32/255.255.224.0', 0)
print(net)

# Б) Посчитать адреса сети, у которых число единиц в двоичной записи
#    не кратно 5
cnt = 0
net = ip_network('172.16.168.0/255.255.255.248', 0)
for ip in net:
    b = f'{ip:b}'
    if b.count('1') % 5 != 0:
        cnt += 1
print(cnt)

# В) Перебрать все префиксы и посмотреть маску
for m in range(33):
    net = ip_network(f'224.128.112.142/{m}', 0)
    print(net, net.netmask)'''

CODE["task14"] = r'''# Задание 14. Неизвестная цифра в 17-ричной системе
# Наименьшее x, при котором сумма кратно 16; вывести частное
for x in range(17):
    n1 = (1*17**7 + 2*17**6 + 3*17**5 + 4*17**4 +
          6*17**3 + x*17**2 + 1*17 + 7)
    n2 = 7*17**4 + x*17**3 + 1*17**2 + 7*17 + 1
    if (n1 + n2) % 16 == 0:
        print(x, (n1 + n2) // 16)
# Если просят НАИБОЛЬШEEE x — выводите последнюю строку'''

CODE["task15"] = r'''# Задание 15. Логическое выражение с параметром A
# Наибольшее A, при котором найдутся НЕОТРИЦАТЕЛЬНЫЕ x, y,
# делающие выражение ложным
best = None
for a in range(1, 301):
    ok = False
    for x in range(0, 301):
        for y in range(0, 301):
            f = (3*x + y > 48) or (x > y) or (4*x + y < a)
            if not f:
                ok = True
    if ok:
        best = a
print(best)'''

CODE["task16"] = r'''# Задание 16. Рекурсия
# Способ 1 (рекомендую): список, без рекурсии
a = [0] * 2029
a[1] = a[2] = a[3] = 1
for n in range(4, 2029):
    a[n] = (n + 3) * a[n - 2]
print(a[2028] // a[2024])

# Способ 2: рекурсия с кэшем
from functools import lru_cache
from sys import setrecursionlimit
setrecursionlimit(3000)

@lru_cache(None)          # прямо перед функцией!
def f(n):
    if n <= 3:
        return 1
    return (n + 3) * f(n - 2)

print(f(2028) // f(2024))'''

CODE["task17"] = r'''# Задание 17. Тройки подряд в файле
with open('17.txt') as f:
    a = [int(s) for s in f]

# максимум среди пятизначных чисел, оканчивающихся на 3
# abs() учитывает отрицательные числа: abs(-107) % 10 == 7
maxn = max((abs(x) for x in a if 9999 < abs(x) < 100000 and abs(x) % 10 == 3),
           default=0)

ans = []
for i in range(len(a) - 2):
    t = a[i:i + 3]
    if any(abs(x) % 10 == 3 for x in t) and sum(t) <= maxn:
        ans.append(sum(t))

print(len(ans), max(ans) if ans else 0)'''

CODE["task19_21"] = r'''# Задания 19–21. Игры с выигрышной стратегией
# f(s, m): m — сколько ходов осталось; нечётное m — ход Пети, чётное — Вани.
# Ход Пети: any(h), ход Вани: all(h).

# --- Игра 1: одна куча, убрать 3 / убрать 7 / разделить на 4 ---
def moves(s):
    return s - 3, s - 7, s // 4

def f(s, m):
    if s <= 15:
        return m % 2 == 0
    if m == 0:
        return False
    h = [f(x, m - 1) for x in moves(s)]
    return any(h) if m % 2 != 0 else all(h)

# 19. «Ваня выиграл после неудачного хода Пети»:
# Петя не выигрывает сразу, но есть хотя бы один его проигрышный ход.
bad = [s for s in range(16, 5001)
       if not f(s, 1) and any(f(x, 1) for x in moves(s))]
print('19, неудачный ход Пети:', min(bad) if bad else None)

# 19. «...при любом ходе Пети Ваня выигрывает своим первым ходом»
for s in range(16, 5001):
    if not f(s, 1) and f(s, 2):
        print('19, любой ход Пети:', s)

# 20. Петя выигрывает вторым ходом при любых ходах Вани.
for s in range(16, 5001):
    if not f(s, 1) and f(s, 3):
        print('20:', s)

# 21. У Вани есть стратегия на первый или второй ход,
# но нет гарантированной победы первым ходом.
vals = [s for s in range(16, 5001) if not f(s, 2) and f(s, 4)]
print('21:', min(vals) if vals else None)

# --- Игра 2: две кучи, +1 или удвоить; цель >= 171 ---
from functools import lru_cache

@lru_cache(None)
def g(s1, s2, m):
    if s1 + s2 >= 171:
        return m % 2 == 0
    if m == 0:
        return False
    h = [g(s1 + 1, s2, m - 1), g(s1, s2 + 1, m - 1),
         g(s1 * 2, s2, m - 1), g(s1, s2 * 2, m - 1)]
    return any(h) if m % 2 != 0 else all(h)

vals2 = [s2 for s2 in range(1, 146)
         if not g(25, s2, 2) and g(25, s2, 4)]   # задание 21
print('21, две кучи:', min(vals2) if vals2 else None)'''

CODE["task23"] = r'''# Задание 23. Исполнитель: сколько программ приводят к результату
from functools import lru_cache

# А) +1, +3, в квадрат; из 3 в 20, не заходя в 16
@lru_cache(None)
def f(s, e):
    if s == 16:
        return 0
    if s == e:
        return 1
    if s > e:
        return 0
    return f(s + 1, e) + f(s + 3, e) + f(s ** 2, e)

print(f(3, 20) * f(20, 26))

# Б) -2, -3, целая часть от деления на 5; из 41 в 5, не заходя в 20
@lru_cache(None)
def g(s, e):
    if s == 20:
        return 0
    if s == e:
        return 1
    if s < e:
        return 0
    return g(s - 2, e) + g(s - 3, e) + g(s // 5, e)

print(g(41, 10) * g(10, 5))'''

CODE["task25"] = r'''# Задание 25. Шаблоны в числах + делители
from fnmatch import fnmatch

def divs(n):
    """Все делители числа n (sorted)."""
    res = set()
    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            res.add(i)
            res.add(n // i)
    return sorted(res)

for n in range(1987, 10**10 + 1, 1987):
    if fnmatch(str(n), '1?6154*1'):
        print(n, n // 1987)'''

CONTENT = {
    "index": ("Главная", "Подборка заданий ЕГЭ по информатике, которые решаются кодом", []),
    "task02": (
        "Задание 2. Логика: какая строка таблицы?",
        "Перебор всех сочетаний переменных 0/1 и проверка формулы.",
        [
            ("h2", "Идея"),
            ("p", "Вложенные циклы по каждой переменной (обычно 0 и 1). Внутри — проверка формулы. "
                   "Скобки меняют всё: <code>x &lt;= y and w or z</code> и <code>x &lt;= (y and w or z)</code> "
                   "— разные выражения."),
            ("warn", "Выводите <b>значения переменных</b>, а не значение f. Строка заголовка "
                     "(<code>print('x y w z')</code>) нужна только если просят именно её."),
            ("h2", "Шаблон"),
            ("code", "task02"),
        ]),
    "task05": (
        "Задание 5. Системы счисления",
        "Перевод в другую систему, приписывание «10», обратный перевод.",
        [
            ("h2", "Идея"),
            ("p", "Переводим <code>n</code> в нужную систему (двоичную — <code>bin(n)[2:]</code>, "
                   "троичную — своим циклом), приписываем <code>10</code> слева или справа, "
                   "затем читаем получившуюся запись как число и сравниваем с границей."),
            ("h2", "Шаблон"),
            ("code", "task05"),
        ]),
    "task08": (
        "Задание 8. Перебор слов, чисел и номеров",
        "Три типа: посчитать слова, посчитать числа, найти номер слова в списке.",
        [
            ("h2", "Идея"),
            ("ul", ["Слова: вложенные циклы по буквам алфавита.",
                    "Числа: первая цифра не 0 — обязательная проверка <code>s[0] != '0'</code>.",
                    "Номер слова: счётчик увеличивается <b>для каждого</b> слова, "
                    "а условие проверяется при уже увеличенном счётчике."]),
            ("warn", "Буквы в списке идут в <b>алфавитном порядке</b> — он не всегда совпадает с порядком "
                     "в условии. И следите, чтобы количество букв в списке совпадало с условием."),
            ("h2", "Шаблон"),
            ("code", "task08"),
        ]),
    "task13": (
        "Задание 13. IP-адреса и маски",
        "Библиотека ipaddress: сеть, хосты, двоичная запись адреса.",
        [
            ("h2", "Идея"),
            ("p", "<code>ip_network('адрес/маска', 0)</code> — строгая проверка (второй аргумент 0 "
                   "запрещает «подрезать» адрес). Перебор адресов сети — просто <code>for ip in net</code>. "
                   "Двоичная запись: <code>f'{ip:b}'</code>."),
            ("warn", "В <code>f'{ip:b}'</code> входят все 32 бита, включая ведущие нули — "
                     "это важно при подсчёте единиц."),
            ("h2", "Шаблон"),
            ("code", "task13"),
        ]),
    "task14": (
        "Задание 14. Неизвестная цифра в 17-ричной системе",
        "Перебор цифры x от 0 до 16 и проверка кратности.",
        [
            ("h2", "Идея"),
            ("p", "Записываем число многочленом по степеням 17, перебираем <code>x in range(17)</code>, "
                   "проверяем <code>%(16) == 0</code> и выводим частное."),
            ("warn", "В ответе — <b>частное</b>, а не x. Если просят наибольший x — уберите <code>break</code> "
                     "и выведите последнее найденное частное."),
            ("h2", "Шаблон"),
            ("code", "task14"),
        ]),
    "task15": (
        "Задание 15. Логика с параметром A",
        "Перебор A и поиск пары (x, y), делающей выражение ложным.",
        [
            ("h2", "Идея"),
            ("p", "Перебираем A, внутри — x и y. Как только нашли <code>f == False</code>, "
                   "запоминаем A. Ответ — последнее (наибольшее) такое A."),
            ("h2", "Шаблон"),
            ("code", "task15"),
        ]),
    "task16": (
        "Задание 16. Рекурсивная функция",
        "Глубина рекурсии, кэширование и способ через список.",
        [
            ("h2", "Идея"),
            ("p", "Самый надёжный способ — <b>динамика через список</b>: "
                   "<code>a[n] = (n+3)*a[n-2]</code>. Если всё же рекурсия: "
                   "<code>setrecursionlimit</code> и <code>@lru_cache(None)</code> прямо перед функцией."),
            ("h2", "Шаблон"),
            ("code", "task16"),
        ]),
    "task17": (
        "Задание 17. Тройки чисел в файле",
        "Два прохода по файлу: сначала опорное число, затем тройки подряд.",
        [
            ("h2", "Идея"),
            ("p", "1) Считываем файл в список. 2) Ищем максимальное число, удовлетворяющее "
                   "условию (например, пятизначное, оканчивающееся на 3). "
                   "3) Перебираем <code>a[i:i+3]</code> и считаем подходящие тройки."),
            ("p", "Положите файл <code>17.txt</code> рядом со скриптом (в Colab — загрузите через "
                   "левое меню «Файлы»). Файл к каждой задаче — в разделе практики ниже."),
            ("h2", "Шаблон"),
            ("code", "task17"),
        ]),
    "task19_21": (
        "Задания 19–21. Игры и выигрышные стратегии",
        "Один рекурсивный шаблон на все три задания.",
        [
            ("h2", "Идея"),
            ("p", "Функция <code>f(s, m)</code>: <code>s</code> — позиция, <code>m</code> — сколько ходов "
                   "осталось. При нечётном <code>m</code> ходит Петя, при чётном — Ваня. "
                   "Поэтому <code>return any(h) if m % 2 != 0 else all(h)</code>."),
            ("ul", ["19, «после неудачного хода Пети»: <code>not f(s, 1) and "
                    "any(f(x, 1) for x in moves(s))</code> — достаточно одного плохого хода;",
                    "19, «при любом ходе Пети»: <code>not f(s, 1) and f(s, 2)</code>;",
                    "20: <code>not f(s, 1) and f(s, 3)</code>;",
                    "21: <code>not f(s, 2) and f(s, 4)</code>."]),
            ("p", "В заданиях 20 и 21 всегда используется общая рекурсия с чередованием "
                   "<code>any</code> и <code>all</code>. Для задания 19 с неудачным ходом "
                   "и для задания 21 в ответ идёт минимальное подходящее S."),
            ("h2", "Шаблон"),
            ("code", "task19_21"),
        ]),
    "task23": (
        "Задание 23. Исполнитель: число программ",
        "Пути в графе состояний с запрещёнными точками.",
        [
            ("h2", "Идея"),
            ("p", "Рекурсия <code>f(s, e)</code>: сколько способов дойти из <code>s</code> до <code>e</code>. "
                   "Запрещённая точка возвращает 0, достигнутая цель — 1, дальше цели — 0. "
                   "Если траектория должна содержать промежуточную точку, "
                   "ответ = произведение <code>f(старт, точка) * f(точка, финиш)</code>."),
            ("h2", "Шаблон"),
            ("code", "task23"),
        ]),
    "task25": (
        "Задание 25. fnmatch и делители",
        "Поиск чисел по шаблону и разложение на делители.",
        [
            ("h2", "Идея"),
            ("p", "<code>fnmatch(str(n), '1?6154*1')</code> проверяет шаблон: "
                   "<code>?</code> — ровно один символ, <code>*</code> — любое количество. "
                   "Делители ищём до <code>sqrt(n)</code>, добавляя сразу пару <code>i</code> и <code>n//i</code>."),
            ("h2", "Шаблон"),
            ("code", "task25"),
        ]),
    "theory": (
        "Учебная часть. Python для ЕГЭ: шпаргалка",
        "Короткие приёмы, которые закрывают большинство заданий, решаемых кодом.",
        [
            ("h2", "С чего начать"),
            ("p", "Каждая страница задания устроена одинаково: <b>идея</b> → <b>готовый шаблон</b> → "
                   "<b>практика</b> с автопроверкой. Сначала прочитайте идею и запустите шаблон на "
                   "небольших числах, затем решайте задачи. Если не получается — откройте подсказку, "
                   "а потом решение."),
            ("p", "Порядок изучения удобно выбрать от простого к сложному: "
                   "№ 2 и 8 (перебор) → № 5 и 14 (системы счисления) → № 16 и 23 (рекурсия) → "
                   "№ 17 (файлы) → № 13 (ipaddress) → № 15 (логика с параметром) → "
                   "№ 19–21 (игры) → № 25 (делители и маски)."),
            ("h2", "Минимум Python"),
            ("pre", r"""# циклы и диапазоны
for i in range(1, 11):          # 1, 2, ..., 10
    print(i)

# срезы строк
s = '1234567'
print(s[:3], s[-3:], s[::-1])   # 123 567 7654321

# целочисленное деление и остаток
print(17 // 5, 17 % 5)          # 3 2

# системы счисления
print(bin(13), oct(13), hex(13))        # 0b1101 0o15 0xd
print(int('1101', 2), int('210', 3))    # 13 21

# список и генератор
a = [int(x) for x in '3 1 4 1 5'.split()]
print(sum(a), max(a), sorted(a))"""),
            ("h2", "Перебор без вложенных циклов"),
            ("pre", r"""from itertools import product

alf = 'РАЗГ'
cnt = 0
for a, b, c in product(alf, repeat=3):
    word = a + b + c
    if word[0] in 'РЗГ':
        cnt += 1
print(cnt)"""),
            ("p", "Для номеров слов и чисел важен <b>порядок перебора</b>: он должен совпадать "
                   "с алфавитным (или числовым) порядком из условия. Счётчик увеличивайте до проверки "
                   "условия, если нужен номер слова."),
            ("h2", "Функции, рекурсия и кэш"),
            ("pre", r"""from functools import lru_cache
from sys import setrecursionlimit
setrecursionlimit(10000)

@lru_cache(None)        # без кэша рекурсия будет считать слишком долго
def f(n):
    if n < 3:
        return 1
    return f(n - 1) + f(n - 2)

print(f(30))"""),
            ("p", "В задании 16 глубокая рекурсия часто заменяется списком: "
                   "<code>a = [0] * 3000</code>, затем цикл <code>for n in range(...)</code>. "
                   "Это быстрее и не упирается в предел глубины."),
            ("h2", "Файлы (задание 17)"),
            ("pre", r"""with open('17.txt') as f:
    a = [int(x) for x in f]

print(len(a), min(a), max(a))

# тройки подряд
ans = []
for i in range(len(a) - 2):
    t = a[i:i + 3]
    if sum(t) % 2 == 0:
        ans.append(sum(t))
print(len(ans), max(ans) if ans else 0)"""),
            ("p", "Файл <code>17.txt</code> кладите рядом со скриптом. В Colab — "
                   "левое меню «Файлы» → «Загрузить». В карточке задачи есть кнопка скачивания."),
            ("h2", "Полезные модули"),
            ("ul", [
                "<code>fnmatch.fnmatch(str(n), '1?6154*1')</code> — проверка шаблона в № 25.",
                "<code>ipaddress.ip_network('адрес/маска', 0)</code> — сеть, маска и перебор хостов в № 13.",
                "<code>math.gcd(a, b)</code> — наибольший общий делитель.",
                "<code>collections.Counter</code> — подсчёт повторов (буквы, числа).",
                "<code>itertools.product / permutations / combinations</code> — перебор без ручных циклов.",
            ]),
            ("h2", "Логика: частые ловушки"),
            ("ul", [
                "Присваивание — <code>=</code>, сравнение — <code>==</code>.",
                "<code>not</code> сильнее <code>and</code>, а <code>and</code> сильнее <code>or</code>. "
                "Сомневаетесь — ставьте скобки.",
                "Импликация <code>A → B</code> записывается как <code>A &lt;= B</code> "
                "(если A, то B).",
                "В № 2 сравнивайте <b>всю</b> формулу целиком: лишние или недостающие скобки "
                "меняют таблицу истинности.",
            ]),
            ("h2", "Чек-лист на экзамене"),
            ("ul", [
                "Прочитайте, <b>что именно</b> просят вывести: значения переменных, количество, "
                "минимальное/максимальное число, пару чисел.",
                "Проверьте границы перебора: <code>range(1, 101)</code> не включает 101.",
                "Для отрицательных чисел используйте <code>abs()</code>, если важна длина записи.",
                "Перед сдачей прогоните шаблон на маленьком примере и сверьте с ручным счётом.",
                "Сохраняйте ответ в том формате, который просят: без лишних пробелов и слов.",
            ]),
            ("warn", "Шаблон — это только заготовка. В каждой задаче меняйте условие, границы "
                     "и проверку под конкретный текст. Ответ, полученный на чужом примере, "
                     "автоматически не переносится."),
        ]),
}

CSS = r''':root{--bg:#f5f7fb;--card:#fff;--ink:#1f2933;--muted:#62707f;--accent:#0f6f7d;
--accent2:#14a3a7;--line:#d9e2e8;--warn:#fff6e5;--code:#12232b;--shadow:0 2px 10px rgba(16,42,55,.07)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
color:var(--ink);background:var(--bg);line-height:1.65}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header.top{background:linear-gradient(120deg,#0f6f7d,#14a3a7);color:#fff;padding:26px 20px 22px}
header.top .wrap{max-width:1000px;margin:0 auto}
header.top h1{margin:0 0 6px;font-size:28px}header.top p{margin:0;opacity:.92;font-size:15px}
nav.main{background:#123c4a;position:sticky;top:0;z-index:10}
nav.main .wrap{max-width:1000px;margin:0 auto;display:flex;flex-wrap:wrap;gap:4px;padding:8px 12px}
nav.main a{color:#d9f2f2;padding:6px 11px;border-radius:6px;font-size:14px}
nav.main a:hover{background:rgba(255,255,255,.14);text-decoration:none}
nav.main a.active{background:rgba(255,255,255,.22);color:#fff}
main{max-width:1000px;margin:0 auto;padding:26px 18px 60px}
h2{margin-top:34px;border-bottom:2px solid var(--line);padding-bottom:8px;font-size:23px}
h3{margin-top:26px;color:var(--accent);font-size:18px}p,li{font-size:15.5px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px 20px;
margin:16px 0;box-shadow:var(--shadow)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:14px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;
box-shadow:var(--shadow)}.tile h3{margin:0 0 6px;font-size:17px}.tile p{margin:0;font-size:14px}
.codebox{position:relative;background:var(--code);border-radius:10px;margin:12px 0;overflow:hidden}
.codebox pre{margin:0;padding:18px;overflow-x:auto;color:#e8f4f6;font-size:13.5px;line-height:1.55}
.codebox code{font-family:Consolas,"Courier New",monospace;white-space:pre}
.copy,.colab{position:absolute;top:9px;right:9px;background:#23424f;color:#dff6f6;border:1px solid #3c6675;
border-radius:6px;padding:4px 10px;font-size:12px;cursor:pointer}
.colab{position:static;display:inline-block;background:#1a7f5a;border-color:#239a70;margin:0 8px 10px 0;
padding:7px 13px;color:#fff;font-size:14px}
.colab.disabled{background:#9aa7ad;border-color:#9aa7ad;cursor:not-allowed;opacity:.85}
.copy:hover,.colab:hover{text-decoration:none;filter:brightness(1.15)}
.download{display:inline-block;background:#0f6f7d;color:#fff;border-radius:7px;padding:8px 14px;
font-size:14px;margin:0 8px 10px 0}.download:hover{text-decoration:none;background:#0b5a66}
.note,.warn{background:#eef8f8;border-left:4px solid var(--accent2);padding:10px 14px;
margin:12px 0;border-radius:0 8px 8px 0}
.warn{background:var(--warn);border-left-color:#e0a020}
.small{color:var(--muted);font-size:13.5px}
footer{text-align:center;color:var(--muted);font-size:13px;padding:20px}
code{background:#eef2f5;padding:1px 5px;border-radius:4px;font-size:.93em}
.codebox code{background:none;padding:0}
/* --- тренажёр --- */
.task-q{overflow-x:auto}
.task-q table{border-collapse:collapse;margin:10px 0;font-size:14px;max-width:100%}
.task-q td,.task-q th{border:1px solid #b9c8d0;padding:3px 8px;text-align:center}
.task-q img{max-width:100%}
.task-q .katex{font-size:1.02em}
.katex-display{overflow-x:auto;overflow-y:hidden;padding:2px 0}
.src{font-size:12.5px;color:var(--muted);margin-top:10px}
.src a{color:var(--muted);text-decoration:underline}
details.answer{margin:8px 0 0 40px;font-size:14.5px}
details.answer summary{cursor:pointer;color:var(--accent);font-size:14px}
details.answer pre{background:#f1f5f8;border:1px solid var(--line);border-radius:8px;
padding:10px 12px;margin:8px 0 0;white-space:pre-wrap;font-size:13.5px}
details.rules{background:#f4f8fa;border:1px solid var(--line);border-radius:8px;
padding:8px 12px;margin:0 0 10px;font-size:14px}
details.rules summary{cursor:pointer;color:var(--accent);font-size:13.5px;font-weight:600}
details.rules div{margin-top:8px;line-height:1.55}
.task-q details.rules{max-width:100%}
.file-line .download{margin:0 8px 8px 0}
.progress{display:flex;align-items:center;gap:12px;margin:10px 0 18px;font-size:13.5px;color:var(--muted);flex-wrap:wrap}
.progress .bar{flex:1 1 180px;max-width:340px;height:8px;background:#dde6ea;border-radius:99px;overflow:hidden}
.progress .bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#14a3a7,#0f6f7d);transition:width .3s}
.task{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;
margin:14px 0;box-shadow:var(--shadow)}
.task.solved{border-color:#8fcfae;background:#f4fbf7}
.task-head{display:flex;gap:12px;align-items:flex-start}
.badge{flex:0 0 28px;height:28px;border-radius:50%;background:var(--accent);color:#fff;
display:grid;place-items:center;font-size:14px;font-weight:600}
.task.solved .badge{background:#1a7f5a}
.task-q{font-size:15.5px;padding-top:2px}
.task-row{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 2px 40px}
.task-input{flex:1 1 170px;max-width:300px;padding:8px 11px;border:1px solid #b9c8d0;border-radius:8px;
font-size:15px;font-family:inherit;color:inherit;background:#fff}
.task-input:focus{outline:2px solid var(--accent2);outline-offset:1px}
.task-input[readonly]{background:#eef7f2;color:#1a7f5a}
textarea.task-input{max-width:440px;min-height:112px;resize:vertical;
font-family:Consolas,"Courier New",monospace;font-size:13.5px;line-height:1.55}
button.check{background:var(--accent);color:#fff;border:0;border-radius:8px;padding:9px 16px;
font-size:14px;cursor:pointer;font-family:inherit}
button.check:hover{background:#0b5a66}
.verdict{font-size:14px;font-weight:600;min-height:1em}
.verdict.ok{color:#1a7f5a}.verdict.bad{color:#c0392b}.verdict.ask{color:#b07300}
.task details{margin:8px 0 0 40px;font-size:14.5px}
.task details summary{cursor:pointer;color:var(--accent);font-size:14px}
.task details[open] summary{margin-bottom:8px}
.task details p{margin:6px 0}
.task .sol pre{background:var(--code);color:#e8f4f6;padding:14px;border-radius:8px;
overflow-x:auto;font-size:13px;line-height:1.5;margin:8px 0 0}
.task .sol code{background:none;color:inherit;font-family:Consolas,"Courier New",monospace;white-space:pre}
.reset{background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px 14px;
font-size:14px;cursor:pointer;font-family:inherit;color:var(--muted)}
.reset:hover{border-color:#c0392b;color:#c0392b}
.topic-link{display:flex;justify-content:space-between;gap:10px;align-items:baseline}
/* --- фильтры, статистика, тренировка --- */
.task.is-hidden{display:none}
.filters{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0 6px}
.filters .tool-input,.filters select{flex:1 1 160px;max-width:260px;padding:8px 10px;
border:1px solid #b9c8d0;border-radius:8px;font-size:14px;font-family:inherit;
background:#fff;color:inherit}
.filters label{display:flex;gap:6px;align-items:center;font-size:14px;color:var(--muted);cursor:pointer}
.filters .check{margin-left:auto}
.filter-count{margin:2px 0 10px}
.stats{margin:14px 0 4px}
.stats-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:8px}
.stat{display:flex;align-items:center;gap:9px;background:var(--card);border:1px solid var(--line);
border-radius:9px;padding:7px 10px;color:var(--ink);font-size:13.5px}
.stat:hover{text-decoration:none;border-color:var(--accent2)}
.stat-n{flex:0 0 58px;font-weight:600}
.stat-bar{flex:1 1 70px;height:7px;background:#dde6ea;border-radius:99px;overflow:hidden}
.stat-bar i{display:block;height:100%;background:linear-gradient(90deg,#14a3a7,#0f6f7d)}
.stat-t{flex:0 0 52px;text-align:right;color:var(--muted)}
.trainer{border:2px solid var(--accent2);border-radius:14px;padding:14px 16px;margin:18px 0;
background:var(--card);box-shadow:var(--shadow)}
.trainer[hidden]{display:none}
.trainer-head{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-bottom:6px}
.trainer-head b{color:var(--accent)}
.tr-timer{font-variant-numeric:tabular-nums;font-weight:600;background:#eef8f8;
border-radius:6px;padding:3px 9px}
.tr-count{color:var(--muted);font-size:14px}
.trainer-head .reset{margin-left:auto}
.trainer .task{box-shadow:none;margin:10px 0}
.trainer-summary{text-align:center;padding:18px 4px}
.trainer-summary h3{margin:0 0 8px}
.theme-toggle{margin-left:auto;background:rgba(255,255,255,.14);color:#d9f2f2;
border:1px solid rgba(255,255,255,.25);border-radius:6px;padding:5px 10px;font-size:14px;
cursor:pointer}
.theme-toggle:hover{background:rgba(255,255,255,.24)}
.filebtn{display:inline-flex;align-items:center;gap:6px;background:var(--card);
border:1px solid var(--line);border-radius:8px;padding:8px 12px;font-size:14px;
cursor:pointer;color:var(--ink)}
.filebtn:hover{border-color:var(--accent2)}
.import-status{font-size:13px;color:var(--muted)}
/* тёмная тема */
html[data-theme=dark]{--bg:#0e1417;--card:#161f23;--ink:#e5edf0;--muted:#9babb3;
--line:#2b3b42;--warn:#2b2413;--code:#0a1113;--shadow:0 2px 12px rgba(0,0,0,.45);
color-scheme:dark}
html[data-theme=dark] nav.main{background:#0a242b}
html[data-theme=dark] code{background:#223036}
html[data-theme=dark] .codebox code{background:none}
html[data-theme=dark] .note{background:#0f2a2a}
html[data-theme=dark] .warn{background:#2b2413}
html[data-theme=dark] .task.solved{background:#12241b;border-color:#2f6b4f}
html[data-theme=dark] .task-input{background:#0e171a;border-color:#31444c}
html[data-theme=dark] .task-input[readonly]{background:#12241b;color:#7fe0b0}
html[data-theme=dark] details.answer pre{background:#101a1d}
html[data-theme=dark] details.rules{background:#12222a}
html[data-theme=dark] .reset,html[data-theme=dark] .filters select,
html[data-theme=dark] .filters .tool-input,html[data-theme=dark] .filebtn{
background:#101a1d;color:var(--ink);border-color:var(--line)}
html[data-theme=dark] .progress .bar,html[data-theme=dark] .stat-bar{background:#24353c}
html[data-theme=dark] .task-q td,html[data-theme=dark] .task-q th{border-color:#3a4e57}
html[data-theme=dark] .tr-timer{background:#12222a}
@media print{nav.main,.progress,button,.copy,.colab,.download,footer,.task details,.badge,
.filters,.stats,.trainer,.theme-toggle,.import-status{display:none}
 .task{break-inside:avoid;box-shadow:none}.codebox{background:#fff;border:1px solid #ccc}
 .codebox pre{color:#000}}
@media (max-width:640px){
 header.top{padding:20px 14px 18px}header.top h1{font-size:22px}header.top p{font-size:13.5px}
 main{padding:20px 12px 50px}
 nav.main .wrap{padding:6px 8px;gap:2px}nav.main a{padding:5px 8px;font-size:13px}
 .task-row{margin-left:0}.task details,details.answer{margin-left:0}
 .task-head{gap:8px}.filters .tool-input,.filters select{max-width:none}
 .filters .check{margin-left:0}.stats-grid{grid-template-columns:1fr}
 .trainer-head{gap:8px}.trainer-head .reset{margin-left:0}
 .task-input{max-width:none}.task-row .check{flex:1 1 auto}
}
'''

JS = r'''<script>
function copyCode(btn){
  const code = btn.parentElement.querySelector('code').innerText;
  navigator.clipboard.writeText(code).then(()=>{
    const old = btn.innerText; btn.innerText = 'Скопировано ✓';
    setTimeout(()=>btn.innerText = old, 1200);
  });
}
const isLocal = location.protocol === 'file:' ||
  ['', 'localhost', '127.0.0.1'].includes(location.hostname);
document.querySelectorAll('a[data-colab]').forEach(a=>{
  if (isLocal) {
    a.classList.add('disabled');
    a.removeAttribute('href');
    a.title = 'Ссылка появится после публикации сайта на GitHub Pages';
    a.textContent = 'Colab — после загрузки на GitHub';
    a.addEventListener('click', e => e.preventDefault());
    return;
  }
  const parts = location.pathname.split('/').filter(Boolean);
  const user = location.hostname.split('.')[0];
  const repo = parts[0] || 'ege-python-2026';
  a.href = 'https://colab.research.google.com/github/' + user + '/' + repo +
           '/blob/main/templates/' + a.dataset.colab;
});

/* ---------------- прогресс и тренажёр ---------------- */
const SOLVED_KEY = 'ege2026-solved-v1';
const THEME_KEY = 'ege2026-theme-v1';
const TOTAL_TASKS = @@TASKS@@;

function getSolved(){
  try { return new Set(JSON.parse(localStorage.getItem(SOLVED_KEY) || '[]')); }
  catch(e){ return new Set(); }
}
function setSolved(set){
  try { localStorage.setItem(SOLVED_KEY, JSON.stringify([...set])); } catch(e){}
}
function normAnswer(v, type){
  v = (v || '').replace(/\u00a0/g, ' ').trim().toLowerCase().replace(/ё/g, 'е');
  if (type === 'number') {
    const t = v.replace(/\s+/g, '').replace(',', '.');
    const m = t.match(/^[+-]?\d+(?:\.\d+)?$/);
    if (!m) return t;
    return m[0].replace(/^\+/, '').replace(/^(-?)0+(?=\d)/, '$1')
               .replace(/\.0*$/, '').replace(/(\.\d*?)0+$/, '$1');
  }
  if (type === 'set') {
    return v.split(/[\n;]+/).map(s => s.trim().replace(/\s+/g, ' '))
            .filter(Boolean).sort().join(';');
  }
  return v.replace(/\s+/g, ' ').replace(/\s*,\s*/g, ',').replace(/\.$/, '');
}
function checkTask(btn){
  const task = btn.closest('.task');
  const input = task.querySelector('.task-input');
  const verdict = task.querySelector('.verdict');
  if (!input.value.trim()) {
    verdict.textContent = 'Введите ответ';
    verdict.className = 'verdict ask';
    input.focus();
    return;
  }
  const type = task.dataset.type || 'text';
  const got = normAnswer(input.value, type);
  const ok = task.dataset.answer.split('|')
    .some(a => normAnswer(a, type) === got);
  if (ok) {
    verdict.textContent = 'Верно ✓';
    verdict.className = 'verdict ok';
    task.classList.add('solved');
    input.setAttribute('readonly', '');
    const s = getSolved(); s.add(task.dataset.id); setSolved(s);
    if (task.closest('#trainer') && trainer) {
      trainer.solved++;
      const idx = trainer.i;
      setTimeout(() => { if (trainer && trainer.i === idx) nextTraining(); }, 900);
    }
  } else {
    verdict.textContent = 'Пока неверно ✗';
    verdict.className = 'verdict bad';
    task.classList.add('tried');
  }
  refreshProgress();
}
function refreshProgress(){
  const solved = getSolved();
  document.querySelectorAll('.practice .task').forEach(t => {
    if (solved.has(t.dataset.id)) {
      t.classList.add('solved');
      const i = t.querySelector('.task-input');
      if (i) i.setAttribute('readonly', '');
      const v = t.querySelector('.verdict');
      if (v && !v.textContent) { v.textContent = 'решено ✓'; v.className = 'verdict ok'; }
    }
  });
  document.querySelectorAll('[data-progress]').forEach(p => {
    const scope = p.dataset.progress === 'all' ? document : (p.closest('main') || document);
    const tasks = [...scope.querySelectorAll('.practice .task')];
    const done = tasks.filter(t => solved.has(t.dataset.id)).length;
    const bar = p.querySelector('.bar i');
    if (bar) bar.style.width = (tasks.length ? Math.round(done * 100 / tasks.length) : 0) + '%';
    const txt = p.querySelector('.ptext');
    if (txt) txt.textContent = 'Решено ' + done + ' из ' + tasks.length;
  });
  document.querySelectorAll('[data-progress-simple]').forEach(p => {
    const done = solved.size;
    const bar = p.querySelector('.bar i');
    if (bar) bar.style.width = (TOTAL_TASKS ? Math.round(done * 100 / TOTAL_TASKS) : 0) + '%';
    const txt = p.querySelector('.ptext');
    if (txt) txt.textContent = 'Решено ' + done + ' из ' + TOTAL_TASKS;
  });
  renderStats();
}
/* ---------- фильтры и поиск ---------- */
function taskSearchText(t){
  if (!t.dataset.search) {
    const q = t.querySelector('.task-q');
    const src = t.querySelector('.src');
    t.dataset.search = ((q ? q.innerText : '') + ' ' + (src ? src.innerText : ''))
      .toLowerCase().replace(/ё/g, 'е').replace(/\s+/g, ' ');
  }
  return t.dataset.search;
}
function applyFilters(){
  const search = document.querySelector('[data-filter-search]');
  const num = document.querySelector('[data-filter-number]');
  const wave = document.querySelector('[data-filter-wave]');
  const year = document.querySelector('[data-filter-year]');
  const unsolved = document.querySelector('[data-filter-unsolved]');
  const q = (search ? search.value : '').trim().toLowerCase().replace(/ё/g, 'е');
  const solved = getSolved();
  const tasks = [...document.querySelectorAll('.practice .task')];
  let shown = 0;
  tasks.forEach(t => {
    let ok = !q || taskSearchText(t).includes(q);
    if (ok && num && num.value) ok = t.dataset.number === num.value;
    if (ok && wave && wave.value) ok = t.dataset.wave === wave.value;
    if (ok && year && year.value) ok = t.dataset.year === year.value;
    if (ok && unsolved && unsolved.checked) ok = !solved.has(t.dataset.id);
    t.classList.toggle('is-hidden', !ok);
    if (ok) shown++;
  });
  document.querySelectorAll('[data-filter-count]').forEach(el => {
    el.textContent = 'Показано ' + shown + ' из ' + tasks.length;
  });
}
function resetFilters(){
  document.querySelectorAll('[data-filter-search]').forEach(e => e.value = '');
  document.querySelectorAll('[data-filter-number],[data-filter-wave],[data-filter-year]')
    .forEach(e => e.value = '');
  document.querySelectorAll('[data-filter-unsolved]').forEach(e => e.checked = false);
  applyFilters();
}

/* ---------- статистика по заданиям ---------- */
function renderStats(){
  const box = document.getElementById('stats');
  if (!box) return;
  const solved = getSolved();
  const map = {};
  document.querySelectorAll('.practice .task').forEach(t => {
    const n = t.dataset.number || '?';
    const o = map[n] || (map[n] = {total: 0, done: 0});
    o.total++;
    if (solved.has(t.dataset.id)) o.done++;
  });
  const nums = Object.keys(map).sort((a, b) => a - b);
  box.innerHTML = '<h3>Прогресс по заданиям</h3><div class="stats-grid">' +
    nums.map(n => {
      const o = map[n];
      const pct = o.total ? Math.round(o.done * 100 / o.total) : 0;
      return '<a class="stat" href="#practice" data-stat-number="' + n + '">' +
        '<span class="stat-n">№ ' + n + '</span>' +
        '<span class="stat-bar"><i style="width:' + pct + '%"></i></span>' +
        '<span class="stat-t">' + o.done + '/' + o.total + '</span></a>';
    }).join('') + '</div>';
}

/* ---------- экспорт и импорт прогресса ---------- */
function exportProgress(){
  const data = {app: 'ege2026', version: 1,
                exported: new Date().toISOString(), solved: [...getSolved()]};
  const blob = new Blob([JSON.stringify(data, null, 2)], {type: 'application/json'});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = 'ege2026-progress.json';
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function importProgress(file){
  if (!file) return;
  const status = document.querySelector('[data-import-status]');
  const reader = new FileReader();
  reader.onload = () => {
    try {
      const obj = JSON.parse(reader.result);
      const ids = Array.isArray(obj) ? obj : obj.solved;
      if (!Array.isArray(ids)) throw new Error('bad progress file');
      const s = getSolved();
      let added = 0;
      ids.forEach(id => {
        if (typeof id === 'string' && !s.has(id)) { s.add(id); added++; }
      });
      setSolved(s);
      applyFilters();
      refreshProgress();
      if (status) status.textContent = 'Импортировано: ' + added + ' новых решённых';
    } catch (err) {
      if (status) status.textContent = 'Не удалось прочитать файл прогресса';
    }
  };
  reader.readAsText(file);
}

/* ---------- режим тренировки ---------- */
let trainer = null;
function fmtTime(ms){
  const s = Math.max(0, Math.floor(ms / 1000));
  return String(Math.floor(s / 60)).padStart(2, '0') + ':' +
         String(s % 60).padStart(2, '0');
}
function shuffle(a){
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}
function startTraining(){
  if (trainer) clearInterval(trainer.timer);
  const pool = [...document.querySelectorAll('.practice .task')]
    .filter(t => !t.classList.contains('is-hidden'));
  if (!pool.length) { alert('Под текущий фильтр не подходит ни одна задача'); return; }
  const solved = getSolved();
  const unsolved = pool.filter(t => !solved.has(t.dataset.id));
  const base = (unsolved.length ? unsolved : pool).slice();
  const countSel = document.querySelector('[data-trainer-count]');
  let n = countSel ? countSel.value : '10';
  n = n === 'all' ? base.length : Math.min(parseInt(n, 10) || 10, base.length);
  const picked = shuffle(base).slice(0, n);
  trainer = {items: picked.map(t => t.dataset.id), i: 0, solved: 0,
             start: Date.now(), timer: setInterval(tickTraining, 1000)};
  const panel = document.getElementById('trainer');
  if (panel) panel.hidden = false;
  showTrainingCard();
  if (panel) panel.scrollIntoView({behavior: 'smooth', block: 'start'});
}
function showTrainingCard(){
  if (!trainer) return;
  const body = document.getElementById('trainer-body');
  const id = trainer.items[trainer.i];
  const original = document.querySelector('.practice .task[data-id="' + id + '"]');
  if (!body || !original) { finishTraining(); return; }
  const clone = original.cloneNode(true);
  clone.classList.remove('solved', 'tried', 'is-hidden');
  const input = clone.querySelector('.task-input');
  if (input) { input.value = ''; input.removeAttribute('readonly'); }
  const verdict = clone.querySelector('.verdict');
  if (verdict) { verdict.textContent = ''; verdict.className = 'verdict'; }
  body.innerHTML = '';
  body.appendChild(clone);
  const count = document.querySelector('[data-tr-count]');
  if (count) count.textContent = 'Задача ' + (trainer.i + 1) + ' из ' + trainer.items.length;
  const note = document.querySelector('[data-tr-note]');
  if (note) note.textContent = 'Введите ответ или нажмите «Следующая».';
  const first = clone.querySelector('.task-input');
  if (first) setTimeout(() => first.focus({preventScroll: true}), 50);
}
function tickTraining(){
  const el = document.querySelector('[data-tr-timer]');
  if (el && trainer) el.textContent = fmtTime(Date.now() - trainer.start);
}
function nextTraining(){
  if (!trainer) return;
  trainer.i++;
  if (trainer.i >= trainer.items.length) finishTraining();
  else showTrainingCard();
}
function finishTraining(){
  if (!trainer) return;
  clearInterval(trainer.timer);
  const elapsed = Date.now() - trainer.start;
  const body = document.getElementById('trainer-body');
  if (body) {
    body.innerHTML = '<div class="trainer-summary"><h3>Тренировка завершена</h3>' +
      '<p>Верно решено: <b>' + trainer.solved + '</b> из ' + trainer.items.length +
      ' · время ' + fmtTime(elapsed) + '</p>' +
      '<button class="check" type="button" data-trainer-start>Ещё раз</button> ' +
      '<button class="reset" type="button" data-tr-close>Закрыть</button></div>';
  }
  const count = document.querySelector('[data-tr-count]');
  if (count) count.textContent = '';
  const note = document.querySelector('[data-tr-note]');
  if (note) note.textContent = '';
  trainer = null;
  refreshProgress();
}
function closeTraining(){
  if (trainer) finishTraining();
  const panel = document.getElementById('trainer');
  if (panel) panel.hidden = true;
}

/* ---------- тёмная тема ---------- */
function applyTheme(t){
  document.documentElement.dataset.theme = t;
  const btn = document.getElementById('theme-toggle');
  if (btn) {
    btn.textContent = t === 'dark' ? '☀️' : '🌙';
    btn.title = t === 'dark' ? 'Светлая тема' : 'Тёмная тема';
  }
}
(function initTheme(){
  let saved = null;
  try { saved = localStorage.getItem(THEME_KEY); } catch(e){}
  if (!saved && window.matchMedia &&
      window.matchMedia('(prefers-color-scheme: dark)').matches) saved = 'dark';
  applyTheme(saved === 'dark' ? 'dark' : 'light');
})();

/* ---------- обработчики ---------- */
document.addEventListener('click', e => {
  const btn = e.target.closest('button.check');
  if (btn && btn.closest('.task')) { checkTask(btn); return; }
  if (e.target.closest('[data-trainer-start]')) { startTraining(); return; }
  if (e.target.closest('[data-tr-next]')) { nextTraining(); return; }
  if (e.target.closest('[data-tr-finish]')) { finishTraining(); return; }
  if (e.target.closest('[data-tr-close]')) { closeTraining(); return; }
  if (e.target.closest('[data-export]')) { exportProgress(); return; }
  if (e.target.closest('[data-filter-reset]')) { resetFilters(); return; }
  if (e.target.closest('#theme-toggle')) {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    try { localStorage.setItem(THEME_KEY, next); } catch(err){}
    applyTheme(next); return;
  }
  const stat = e.target.closest('[data-stat-number]');
  if (stat) {
    const sel = document.querySelector('[data-filter-number]');
    if (sel) { sel.value = stat.dataset.statNumber; applyFilters(); }
    e.preventDefault();
    const p = document.getElementById('practice');
    if (p) p.scrollIntoView({behavior: 'smooth'});
    return;
  }
  if (e.target.closest('[data-reset]')) {
    try { localStorage.removeItem(SOLVED_KEY); } catch (err) {}
    document.querySelectorAll('.task').forEach(t => {
      t.classList.remove('solved', 'tried');
      const i = t.querySelector('.task-input');
      if (i) { i.removeAttribute('readonly'); i.value = ''; }
      const v = t.querySelector('.verdict');
      if (v) { v.textContent = ''; v.className = 'verdict'; }
    });
    applyFilters();
    refreshProgress();
  }
});
document.addEventListener('input', e => {
  if (e.target.matches('[data-filter-search]')) applyFilters();
});
document.addEventListener('change', e => {
  if (e.target.matches('[data-filter-number],[data-filter-wave],[data-filter-year],[data-filter-unsolved]')) {
    applyFilters();
  }
  if (e.target.matches('[data-import-file]')) importProgress(e.target.files[0]);
});
document.addEventListener('keydown', e => {
  if (e.key === 'Enter' && e.target.tagName === 'INPUT'
      && e.target.classList.contains('task-input')) {
    checkTask(e.target.closest('.task').querySelector('button.check'));
  }
});
applyFilters();
refreshProgress();

/* формулы в условиях задач (KaTeX) */
function renderMath(){
  if (typeof renderMathInElement !== 'function') return;
  renderMathInElement(document.body, {
    delimiters: [
      {left: '\\[', right: '\\]', display: true},
      {left: '\\(', right: '\\)', display: false},
      {left: '$$', right: '$$', display: true}
    ],
    throwOnError: false
  });
}
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', renderMath);
} else {
  renderMath();
}
</script>'''

TPL = '''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@@TITLE@@ — ЕГЭ-2026, информатика</title>
<meta name="description" content="@@DESC@@">
<script>
try {
  var th = localStorage.getItem('ege2026-theme-v1');
  if (!th && window.matchMedia &&
      window.matchMedia('(prefers-color-scheme: dark)').matches) th = 'dark';
  if (th === 'dark') document.documentElement.dataset.theme = 'dark';
} catch (e) {}
</script>
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🐍</text></svg>">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><div class="wrap">
<h1>ЕГЭ-2026: задания, решаемые кодом</h1>
<p>11 шаблонов · @@TASKS@@ задач с автопроверкой · учебная часть · поиск, фильтры и режим тренировки</p>
</div></header>
<nav class="main"><div class="wrap">@@NAV@@</div></nav>
<main>@@BODY@@</main>
<footer>ЕГЭ-2026 · информатика · задания, решаемые кодом</footer>
@@JS@@
</body>
</html>
'''


def render(key, title, body, desc=""):
    nav = "".join(
        f'<a href="{f}"{" class=\'active\'" if f == key else ""}>{label}</a>'
        for f, label in PAGES
    ) + ('<button class="theme-toggle" id="theme-toggle" type="button" '
         'aria-label="Сменить тему">🌙</button>')
    return (TPL.replace("@@TITLE@@", title)
               .replace("@@DESC@@", escape(desc or title))
               .replace("@@NAV@@", nav)
               .replace("@@BODY@@", body)
               .replace("@@JS@@", JS)
               .replace("@@TASKS@@", str(TOTAL_TASKS)))


def wave_of(comment):
    """Тип источника для фильтра в тренажёре."""
    c = (comment or "").lower()
    if c.startswith("основная"):
        return "main"
    if c.startswith("досроч"):
        return "early"
    if c.startswith("апробац"):
        return "approve"
    if c.startswith("пересдач"):
        return "retake"
    if c.startswith("резерв"):
        return "reserve"
    return "other"


def year_of(task):
    """Год варианта: из JSON (createdAt) или из подписи."""
    y = task.get("year")
    if y:
        return y
    m = re.search(r"(20\d{2})", task.get("comment", ""))
    if m:
        return int(m.group(1))
    m = re.search(r"\d{2}\.\d{2}\.(\d{2})", task.get("comment", ""))
    if m:
        return 2000 + int(m.group(1))
    return 0


def practice_items(key):
    """HTML одного списка задач; id задачи стабилен и хранится в JSON."""
    out = []
    for i, t in enumerate(PRACTICE.get(key, []), 1):
        tid = t.get("id") or f"{key}-{i}"
        mode = "numeric" if t["type"] == "number" else "text"
        src = ""
        if t.get("source"):
            src = (f'<div class="src">{escape(t.get("comment", ""))}'
                   f' · <a href="{t["source"]}" target="_blank" rel="noopener">'
                   'задача на kompege.ru</a></div>')
        hint = ""
        if t.get("hint"):
            hint = ('<details class="hint"><summary>Подсказка</summary>'
                    f'<p>{t["hint"]}</p></details>')
        solve = ""
        if t.get("solve"):
            solve = ('<details class="sol"><summary>Решение</summary>'
                     f'{t["solve"]}</details>')
        answer = ('<details class="answer"><summary>Показать ответ</summary>'
                  f'<pre>{escape(t["answer"])}</pre></details>')
        if t["type"] == "set":
            field = ('<textarea class="task-input" rows="5" placeholder="По одной '
                     'паре в строке (порядок строк не важен)" autocomplete="off" '
                     'spellcheck="false" aria-label="Ответ"></textarea>')
        else:
            field = ('<input class="task-input" type="text" '
                     f'inputmode="{mode}" placeholder="Ответ" autocomplete="off" '
                     'spellcheck="false" aria-label="Ответ">')
        out.append(
            f'<article class="task" data-id="{tid}" '
            f'data-answer="{escape(t["answer"])}" data-type="{t["type"]}" '
            f'data-number="{t.get("number", "")}" data-wave="{wave_of(t.get("comment", ""))}" '
            f'data-year="{year_of(t)}">'
            '<div class="task-head">'
            f'<span class="badge">{i}</span>'
            f'<div class="task-q">{t["text"]}{src}</div></div>'
            '<div class="task-row">'
            f'{field}'
            '<button class="check" type="button">Проверить</button>'
            '<span class="verdict" aria-live="polite"></span></div>'
            f'{hint}{solve}{answer}'
            '</article>'
        )
    return "\n".join(out)


def trainer_panel():
    """Панель режима тренировки (используется на страницах заданий и в тренажёре)."""
    return ('<section class="trainer" id="trainer" hidden>'
            '<div class="trainer-head"><b>Режим тренировки</b>'
            '<span class="tr-timer" data-tr-timer>00:00</span>'
            '<span class="tr-count" data-tr-count></span>'
            '<button class="reset" type="button" data-tr-finish>Завершить</button></div>'
            '<div id="trainer-body"></div>'
            '<div class="trainer-foot"><button class="check" type="button" data-tr-next>'
            'Следующая →</button> <span class="small" data-tr-note></span></div>'
            '</section>')


def practice_section(key):
    items = PRACTICE.get(key, [])
    if not items:
        return ""
    return "\n".join([
        '<h2 id="practice">Практика — решите сами</h2>',
        '<p class="small">Задачи основной волны 2023–2026, досрочных волн, апробации, '
        'пересдач и резервных дней с kompege.ru. Введите ответ и нажмите '
        '«Проверить» — правильность считается сразу в браузере. Есть подсказка, решение '
        'и кнопка «Показать ответ». Прогресс сохраняется в браузере.</p>',
        '<div class="filters">'
        '<input class="tool-input" type="search" data-filter-search '
        'placeholder="Поиск по условию…" aria-label="Поиск по задачам">'
        '<label><input type="checkbox" data-filter-unsolved> только нерешённые</label>'
        '<button class="check" type="button" data-trainer-start>Тренировка</button>'
        '<button class="reset" type="button" data-filter-reset>Сбросить фильтры</button>'
        '</div>',
        '<p class="small filter-count" data-filter-count></p>',
        f'<div class="progress" data-progress="page"><span class="bar"><i></i></span>'
        f'<span class="ptext">Решено 0 из {len(items)}</span></div>',
        trainer_panel(),
        '<div class="practice">',
        practice_items(key),
        "</div>",
    ])


def build_trainer():
    numbers = sorted({int(t.get("number")) for items in PRACTICE.values()
                      for t in items if str(t.get("number", "")).isdigit()})
    years = sorted({year_of(t) for items in PRACTICE.values()
                    for t in items if year_of(t)})
    number_opts = "".join(f'<option value="{n}">№ {n}</option>' for n in numbers)
    year_opts = "".join(f'<option value="{y}">{y}</option>' for y in years)
    parts = [
        '<h2 id="practice" style="margin-top:0">Тренажёр: все задания</h2>',
        f'<p class="small">Задач с автопроверкой: {TOTAL_TASKS}. Это официальные задачи основной '
        'волны 2023–2026, а также досрочной волны, апробации, пересдачи и резервных дней '
        'с kompege.ru — те же номера, '
        'что на экзамене. '
        'Введите ответ и нажмите «Проверить»; прогресс хранится только в вашем браузере.</p>',
        '<div class="card" id="progress"><h3 style="margin-top:0">Прогресс</h3>',
        '<div class="progress" data-progress="all"><span class="bar"><i></i></span>'
        '<span class="ptext">Решено 0 из ' + str(TOTAL_TASKS) + '</span></div>',
        '<div class="stats" id="stats"></div>',
        '<p class="small" style="margin-bottom:6px">Экспорт сохраняет прогресс в файл — '
        'его можно перенести на другой компьютер или в другой браузер.</p>',
        '<p><button class="check" type="button" data-export>Экспорт прогресса</button> '
        '<label class="filebtn">Импорт<input type="file" data-import-file '
        'accept=".json,application/json" hidden></label> '
        '<button class="reset" type="button" data-reset>Сбросить прогресс</button> '
        '<span class="import-status" data-import-status></span></p></div>',
        '<div class="filters">'
        '<input class="tool-input" type="search" data-filter-search '
        'placeholder="Поиск по условию…" aria-label="Поиск по задачам">'
        f'<select data-filter-number aria-label="Номер задания"><option value="">Все задания</option>{number_opts}</select>'
        '<select data-filter-wave aria-label="Источник"><option value="">Все источники</option>'
        '<option value="main">Основная волна</option>'
        '<option value="early">Досрочная волна</option>'
        '<option value="approve">Апробация</option>'
        '<option value="retake">Пересдача</option>'
        '<option value="reserve">Резервные дни</option></select>'
        f'<select data-filter-year aria-label="Год"><option value="">Все годы</option>{year_opts}</select>'
        '<label><input type="checkbox" data-filter-unsolved> только нерешённые</label>'
        '<select data-trainer-count aria-label="Длина тренировки">'
        '<option value="10">Тренировка: 10 задач</option>'
        '<option value="20">20 задач</option>'
        '<option value="all">все задачи</option></select>'
        '<button class="check" type="button" data-trainer-start>Начать тренировку</button>'
        '<button class="reset" type="button" data-filter-reset>Сбросить фильтры</button>'
        '</div>',
        '<p class="small filter-count" data-filter-count></p>',
        trainer_panel(),
    ]
    for f, _label in TASK_PAGES:
        key = f.replace(".html", "")
        items = PRACTICE.get(key, [])
        if not items:
            continue
        parts.append(f'<h2><a href="{f}">{CONTENT[key][0]}</a></h2>')
        parts.append('<div class="practice">' + practice_items(key) + "</div>")
    return "\n".join(parts)


def build_body(key):
    if key == "index":
        tiles = "".join(
            f'<div class="tile"><h3>{label} · {CONTENT[k.replace(".html", "")][0]}</h3>'
            f'<p>{CONTENT[k.replace(".html", "")][1]}</p>'
            f'<p><a href="{k}">Открыть →</a>'
            f' <span class="small">· задач: {len(PRACTICE.get(k.replace(".html", ""), []))}</span></p></div>'
            for k, label in TASK_PAGES
        )
        return "\n".join([
            '<div class="card"><h2 style="margin-top:0">Как пользоваться курсом</h2><ol>',
            '<li>Откройте нужное задание в меню сверху или в списке ниже.</li>',
            '<li>Прочитайте идею и посмотрите готовый шаблон решения.</li>',
            '<li>Решите задачи в разделе <b>«Практика»</b> внизу страницы: ответ проверяется сразу.</li>',
            '<li>Не получается — откройте подсказку, затем решение с кодом.</li>',
            '<li>Скопируйте шаблон в <b>Colab</b> или скачайте <b>.py</b> и запустите локально.</li>',
            '<li>Для задания 17 скачайте файл прямо в карточке задачи и положите рядом со скриптом.</li>',
            '<li>Забыли синтаксис — откройте <a href="theory.html">учебную часть</a>: '
            'шпаргалка по Python и чек-лист.</li>',
            '</ol><p class="small">Задачи для тренажёра — основная волна 2023–2026, досрочная '
            'волна, апробация, пересдача и резервные дни с kompege.ru. '
            'Ссылка Colab строится автоматически из адреса страницы.</p></div>',
            '<div class="card"><h2 style="margin-top:0">Тренажёр</h2>'
            f'<p>Все задачи ({TOTAL_TASKS}) собраны на одной странице — удобно решать подряд, '
            'фильтровать по номеру, источнику и году, искать по условию и тренироваться '
            'с таймером.</p>'
            '<p><a class="download" href="practice.html">Перейти в тренажёр →</a>'
            ' <span class="small">Прогресс хранится в браузере и не отправляется на сервер.</span></p></div>',
            '<div class="card"><h2 style="margin-top:0">Учебная часть</h2>'
            '<p>Краткая шпаргалка по Python: перебор, рекурсия и кэш, файлы, полезные модули, '
            'ловушки в логике и чек-лист перед сдачей.</p>'
            '<p><a class="download" href="theory.html">Открыть учебную часть →</a></p></div>',
            '<div class="card"><h2 style="margin-top:0">Мой прогресс</h2>'
            '<p class="small">Решения сохраняются в этом браузере. Прогресс можно выгрузить '
            'в файл и загрузить на другом компьютере.</p>'
            '<div class="progress" data-progress-simple><span class="bar"><i></i></span>'
            '<span class="ptext">Решено 0 из ' + str(TOTAL_TASKS) + '</span></div>'
            '<p><button class="check" type="button" data-export>Экспорт прогресса</button> '
            '<label class="filebtn">Импорт<input type="file" data-import-file '
            'accept=".json,application/json" hidden></label> '
            '<span class="import-status" data-import-status></span></p>'
            '<p><a href="practice.html#progress">Подробная статистика по заданиям →</a></p></div>',
            "<h2>Шаблоны по заданиям</h2>",
            '<div class="grid">' + tiles + "</div>",
        ])
    title, sub, blocks = CONTENT[key]
    parts = [f'<h2 style="margin-top:0">{title}</h2>', f'<p class="small">{sub}</p>']
    if key != "theory":
        parts.append('<p class="small"><a href="theory.html">Шпаргалка по Python '
                     'и типичные ошибки →</a></p>')
    for kind, val in blocks:
        if kind == "h2":
            parts.append(f"<h2>{val}</h2>")
        elif kind == "p":
            parts.append(f"<p>{val}</p>")
        elif kind == "ul":
            parts.append("<ul>" + "".join(f"<li>{x}</li>" for x in val) + "</ul>")
        elif kind == "warn":
            parts.append(f'<div class="warn">{val}</div>')
        elif kind == "file":
            parts.append(f'<p><a class="download" href="{val}" download>Скачать файл {val}</a></p>')
        elif kind == "pre":
            parts.append(
                '<div class="codebox"><button class="copy" onclick="copyCode(this)">Копировать</button>'
                f"<pre><code>{escape(val)}</code></pre></div>"
            )
        elif kind == "code":
            code = CODE[val]
            parts.append(
                '<div class="codebox"><button class="copy" onclick="copyCode(this)">Копировать</button>'
                f"<pre><code>{escape(code)}</code></pre></div>"
            )
            parts.append(
                f'<a class="colab" data-colab="{val}.ipynb" href="#">Открыть в Colab</a>'
                f'<a class="download" href="templates/{val}.py" download>Скачать .py</a>'
            )
    parts.append(practice_section(key))
    return "\n".join(parts)


def make_notebook(name, code):
    """Блокнот Colab с тем же кодом, что в шаблоне .py."""
    title = CONTENT[name][0]
    note = f"# {title}\n\nЗапустите ячейку ниже.\n"
    if name == "task17":
        note += ("\nПеред запуском загрузите файл `17.txt` "
                 "в Colab: левое меню «Файлы» → загрузить.\n")
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "colab": {"name": f"{name}.ipynb", "provenance": []},
            "kernelspec": {"name": "python3", "display_name": "Python 3"},
            "language_info": {"name": "python"},
        },
        "cells": [
            {"cell_type": "markdown", "metadata": {},
             "source": note.splitlines(keepends=True)},
            {"cell_type": "code", "execution_count": None, "metadata": {},
             "outputs": [], "source": code.splitlines(keepends=True)},
        ],
    }


for key in CONTENT:
    (ROOT / (key + ".html")).write_text(
        render(key + ".html", CONTENT[key][0], build_body(key), CONTENT[key][1]),
        encoding="utf-8")

(ROOT / "practice.html").write_text(
    render("practice.html", "Тренажёр", build_trainer(),
           f"Всего заданий: {TOTAL_TASKS} — мгновенная проверка ответа"),
    encoding="utf-8")

write_files()

for name, code in CODE.items():
    (ROOT / "templates" / f"{name}.py").write_text(code + "\n", encoding="utf-8")
    nb = make_notebook(name, code)
    (ROOT / "templates" / f"{name}.ipynb").write_text(
        json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")

(ROOT / "style.css").write_text(CSS, encoding="utf-8")
(ROOT / ".nojekyll").write_text("", encoding="utf-8")

(ROOT / "README.md").write_text(
    "# ЕГЭ-2026: задания, решаемые кодом\n\n"
    "Статический сайт на GitHub Pages: 11 шаблонов и "
    f"{TOTAL_TASKS} задачи основной волны 2023–2026, досрочных волн, апробаций, "
    "пересдач и резервных дней с автопроверкой.\n\n"
    "## Возможности\n"
    "- `theory.html` — учебная часть: шпаргалка по Python, модули, логика и чек-лист.\n"
    "- Тренажёр: поиск по условию, фильтры по номеру, источнику и году, "
    "«только нерешённые».\n"
    "- Режим тренировки: случайные задачи, таймер, счётчик и итог сессии.\n"
    "- Прогресс: статистика по каждому заданию, экспорт и импорт в JSON.\n"
    "- Тёмная тема и адаптивная вёрстка для телефона.\n\n"
    "## Как обновлять\n"
    "1. Задачи: `python fetch_kompege.py` — скачивает основную волну 2023–2026, "
    "досрочную волну, апробацию, пересдачу и резервные дни с kompege.ru "
    "в `kompege_tasks.json` и `files/`.\n"
    "2. Шаблоны и тексты: правьте `build_site.py`.\n"
    "3. Сборка: `python build_site.py`.\n"
    "4. Загрузите изменённые файлы (включая `kompege_tasks.json` и `files/`) "
    "в корень репозитория.\n\n"
    "## Как добавить/заменить задачу\n"
    "Проще всего — в `fetch_kompege.py`: добавьте номер в `NUMBERS` или измените\n"
    "регулярки `MAIN_WAVE` и `EXTRA_WAVE`, затем запустите скрипт и пересоберите сайт.\n"
    "Ручная задача добавляется прямо в `kompege_tasks.json` (поля `id`, `page`,\n"
    "`text`, `answer`, `type`, `hint`, `solve`, `source`, `comment`, `year`).\n"
    "`type`: `number` (число), `text` (строка), `set` (несколько строк/пар — "
    "порядок строк не важен).\n\n"
    "## Структура\n"
    "- `index.html` — главная\n"
    "- `theory.html` — учебная часть и шпаргалка\n"
    "- `practice.html` — тренажёр со всеми задачами\n"
    "- `task*.html` — страницы по заданиям\n"
    "- `templates/*.py` — готовые файлы для скачивания\n"
    "- `templates/*.ipynb` — блокноты для открытия в Colab\n"
    "- `kompege_tasks.json` — банк задач\n"
    "- `files/` — данные для задания 17\n"
    "- `style.css` — оформление\n\n"
    "Задачи: [kompege.ru](https://kompege.ru), основная волна 2023–2026, "
    "досрочная волна, апробация, пересдача и резервные дни.\n"
    "Ссылки «Открыть в Colab» формируются автоматически из адреса страницы.\n",
    encoding="utf-8")

print("Готово:", ROOT)
print("Файлов:", len(list(ROOT.glob('*.html'))) + len(list((ROOT / 'templates').glob('*.py'))))

# Задания 19–21. Игры с выигрышной стратегией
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
print('21, две кучи:', min(vals2) if vals2 else None)

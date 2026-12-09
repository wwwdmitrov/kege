# Задание 23. Исполнитель: сколько программ приводят к результату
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

print(g(41, 10) * g(10, 5))

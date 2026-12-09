# Задание 16. Рекурсия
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

print(f(2028) // f(2024))

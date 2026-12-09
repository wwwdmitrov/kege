# Задание 25. Шаблоны в числах + делители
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
        print(n, n // 1987)

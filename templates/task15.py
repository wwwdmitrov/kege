# Задание 15. Логическое выражение с параметром A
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
print(best)

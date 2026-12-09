# Задание 17. Тройки подряд в файле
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

print(len(ans), max(ans) if ans else 0)

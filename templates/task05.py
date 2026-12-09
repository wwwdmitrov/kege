# Задание 5. Системы счисления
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
        print(n)

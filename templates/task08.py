# Задание 8. Перебор слов / чисел / номер в списке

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
                            print(cnt, w)

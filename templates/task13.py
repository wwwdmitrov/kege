# Задание 13. IP-адреса и маски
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
    print(net, net.netmask)

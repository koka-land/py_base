a = 7**270 + 7**170 + 7**70
chm = 10**10
chx = 0

for x in range(1, 1000):
    b = a - x
    c = 0
    while b > 0:
        if (b % 7) % 2 == 0:
            c += 1
        b //= 7
    if c <= chm:
        chm = c
        chx = x

print(chx)
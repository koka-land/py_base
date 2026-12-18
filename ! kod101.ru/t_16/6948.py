sp = dict()
for n in range(1, 3):
    sp[n] = 2
for n in range(3, 2035):
    sp[n] = sp[n - 1] + sp[n - 2] + (-1)**n * n

print(sp[2034] - sp[2033] - sp[2031] - sp[2030])
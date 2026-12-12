def f(s, e):
    if s == e: return 1
    if s > e: return 0
    a = str(s)[-1]
    b = str(s)[-2]
    if b < a:
        c = int(f'1{a}{b}')
        return f(s + 1, e) + f(c, e)
    else:
        return f(s + 1, e)

print(f(100, 141))
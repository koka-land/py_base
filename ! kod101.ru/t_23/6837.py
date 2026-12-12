def f(s, e):
    if s == e: return 1
    if s > e or s == 20: return 0
    return f(s + 1, e) + f(s * 2, e) + f(s * 3, e)

def g(s, e):
    if s == e: return 1
    if s > e or s == 10: return 0
    return g(s + 1, e) + g(s * 2, e) + g(s * 3, e)

a = f(2, 10) * f(10, 30)
b = g(2, 20) * g(20, 30)
print(a + b)
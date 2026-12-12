from fnmatch import *

def f(x):
    sp = set()
    for i in range(1, int(x**0.5) + 1):
        if x % i == 0:
            sp.add(i)
            sp.add(x // i)
        if len(sp) > 4:
            break
    sp = sorted(list(sp))
    return sp

for i in range(2027, 10**9 + 1, 2027):
    if fnmatch(str(i), '5?2*37'):
        sp = f(i)
        if len(sp) == 4:
            print(i, sp[-2])
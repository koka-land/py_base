def game(s, t):
    if s <= 45 and t == 2: return 1
    if s > 45 and t == 2: return 0
    if s <= 45 and t < 2: return 0
    if t % 2 == 0:
        return game(s - 3, t + 1) and game(s // 2, t + 1)
    else:
        return game(s - 3, t + 1) or game(s // 2, t + 1)

for s in range(46, 2000):
    if game(s, 0) == 1:
        print(s)
        break
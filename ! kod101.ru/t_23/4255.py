def path(current, end_point):
    if current == end_point: return 1
    if current > end_point: return 0
    if '1' in str(current):
        return path(current + 1, end_point) + path(int(str(current).replace('1', '2')), end_point)
    else:
        return path(current + 1, end_point)

print(path(11, 92))
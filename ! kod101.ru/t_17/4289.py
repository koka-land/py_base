f = open('files/17_4289.txt')
sp = []
max_a = -100000
ans1 = 0
ans2 = []

for i in f:
    sp.append(int(i))
    if len(str(abs(sp[-1]))) == 4 and str(sp[-1])[-1] == '3':
        max_a = max(max_a, sp[-1])
print(max_a)

for i in range(len(sp) - 2):
    count4 = 0
    sum3 = 0
    for j in range(3):
        sum3 += sp[i + j]
        if len(str(abs(sp[i + j]))) == 4 and str(sp[i + j])[-1] == '3':
            count4 += 1
    if count4 == 2 and sum3 > max_a:
        ans1 += 1
        ans2.append(sum3)

print(ans1)
print(max(ans2))


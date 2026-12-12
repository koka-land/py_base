f = [int(i) for i in open('files/17_6841.txt')]
m4 = max(i for i in f if len(str(abs(i))) == 4 and str(i)[-2:] == '23')
a = [[f[i + j] for j in range(3)] for i in range(len(f) - 2)]
ans = []
for i in a:
    if sum(i) > m4 and sum(1 for j in i if len(str(abs(j))) == 4 and str(j)[-1] == '1') == 2:
        ans.append(sum(i))
print(len(ans), max(ans))

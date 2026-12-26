x = y = 0
r = []
for i, j in zip(*[map(int, open(0).read().split()[1:])] * 2):
    r += ((x := x + i) * x + (y := y + j) * y, x, y),
    r *= i != j or print(*max(r)[1:]) == 0

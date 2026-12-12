n, *x = map(int, open(0).read().split())
print(*min((abs(n - t), i, t)for i in x for t in range(0, n + i, i))[1:])

n, *a = map(int, open(0).read().split())
print(*min((i % x, x, abs(i - i % x))for i in [n, -n]for x in a)[1:])

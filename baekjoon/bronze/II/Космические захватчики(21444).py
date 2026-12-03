n, p, *a = map(int, open(0).read().split())
print(sum(a, n) + min(p - 2, n + ~p))

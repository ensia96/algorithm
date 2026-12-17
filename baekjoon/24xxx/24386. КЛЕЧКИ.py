a, b, c, d, e, f = map(int, open(0).read().split())
L = b - a, d - c, f - e
print(3 - (c <= b) - (e <= max(b, d)))
print(min(L), max(L))

k, w, h, t = map(int, open(0))
s = '*' * t
for c in (s + '.' * k) * h + s:
    print((s + c * k) * w + s)

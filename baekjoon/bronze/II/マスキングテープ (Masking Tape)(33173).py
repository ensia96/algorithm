(h, w, _), *q = [map(int, l.split())for l in open(0)]
a = [0] * h * w
for t, x, y, *c in q[::-1]:
    for j in 0, 1, w, w + 1:
        a[k] = t - 2 & a[k := x * w + y - j] or sum(c)
print(*a)

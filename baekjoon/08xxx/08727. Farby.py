*h, = map(int, open(0).read().split())
r = h[3:]
print(*[f'{(x := max(0, 2 * r[i] + r[i - 1] + r[i + 1] - 2 * h.pop(0))) // 2}' + x %
      2 * '.5'for i in (-2, 0, 2)])

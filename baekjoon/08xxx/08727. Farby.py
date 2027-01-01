*h, = map(int, open(0).read().split())
r = h[3:]
print(*['%g' % max(0, r[i] + (r[i - 1] + r[i + 1]) / 2 - h.pop(0))
      for i in (-2, 0, 2)])

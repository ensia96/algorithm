(h, w, n), *q = [[*map(int, l.split())]for l in open(0)]
R = range
for i in R(1, h + 1):
    print(bytes(max([46] + [k for k, (a, b, c, d) in enumerate(q, 97)
          if not min(i - a, c - i, j - b, d - j)])for j in R(1, w + 1)).decode())

h, *g, d = [[*map(int, l.split())]for l in open(0)]
print(-sum(sum(d[i - 1]for i in a) // -h[2]for _, *a in g))

_, *L = [[*map(int, l.split())]for l in open(0)]
s = max(L)[:2]
e = min(a[2:]for a in L)
print(['NE', 'TAIP\n%d %d %d %d' % (*s, *e)][s < e])

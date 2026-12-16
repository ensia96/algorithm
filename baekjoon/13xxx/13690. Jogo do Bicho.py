for l in [*open(0)][:-1]:
    v, n, m = map(float, l.split())
    d = n - m
    v *= 16 * ((n - 1) % 100 // 4 == (m - 1) % 100 // 4) + 34 * (d %
                                                                 100 < 1) + 450 * (d % 1e3 < 1) + 2500 * (d % 1e4 < 1)
    print("%.2f" % v)

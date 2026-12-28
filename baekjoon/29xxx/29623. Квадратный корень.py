from decimal import *
for l in [*open(0)][1:]:
    a, b, c, d = map(Decimal, l.split())
    x = a - c + b.sqrt() - d.sqrt()
    print(x and ['Less', 'Greater'][x > 0] or 'Equal')

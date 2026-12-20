from datetime import *
x, n, d, m, y = map(int, open(0).read().split())
print(f"{date(y, m, d) + timedelta(2 * x * n - n - 1):%-d %-m %Y}")

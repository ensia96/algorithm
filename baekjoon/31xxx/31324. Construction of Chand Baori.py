n, m = map(int, input().split())
k = 1
while n:
    k *= 2 * n
    n -= 1
print(['Harshat Mata', 'Nope'][k < m])

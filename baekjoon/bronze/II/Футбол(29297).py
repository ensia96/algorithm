for a, _, b, *_ in [*open(0, 'rb')][1:]:
    a -= b
    b -= 3 + a * (19 - abs(a)) // 2
    print(99 - b, b)

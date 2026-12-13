for s in input().split('.')[:-1]:
    print(*s.split()[::-1], end='. ')

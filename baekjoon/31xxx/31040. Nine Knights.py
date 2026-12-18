_, *t = open(0).read().split()
while t:
    s = ''.join(t[:5])
    t = t[5:]
    k = [j for j in range(25)if '.' < s[j]]
    print('in' * (len(k) != 9 or 2 in [abs((a // 5 - b // 5)
          * (a % 5 - b % 5))for a in k for b in k]) + 'valid')

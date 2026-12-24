s = ''.join('💪🦵😎'[-('rest' in l) or 'leg' in l]
            for l in [*open(0)][1:] * 31)[:31]
for i in '12345':
    print(i, s[:7])
    s = s[7:]

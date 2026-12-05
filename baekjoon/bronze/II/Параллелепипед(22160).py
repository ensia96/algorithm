while (s := sorted(map(int, input().split())))[0]:
    print('yneos'[s[::4] != s[3::4]::2])

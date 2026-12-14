t = input()
x = (int(t[:-6]) % 12 * 60 + int(t[-5:-3]) +
     720 * ('P' in t) - int(input())) % 1440
print(f"{x // 60 % 12 or 12}:{x % 60:02} {'AP'[x > 719]}M")

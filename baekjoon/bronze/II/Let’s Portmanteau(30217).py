from re import *
f = lambda s: match('.[^aeiou]*.', s)[0]
a = f(input() + 'o')
print(a[:-1] + f(input()[::-1] + a[-1])[::-1])


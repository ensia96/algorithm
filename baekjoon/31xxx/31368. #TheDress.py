_, *L = open(0)
for k in 2, 1, 0:
    print(sum(2 * ('blue' in l) * ('black' in l) + ('white' in l)
          * ('gold' in l) == k for l in L) * 100 / len(L))

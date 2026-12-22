print(min([int(i)for i in open(0).read().split()[1:]
      if sorted({*i}) in ([*i], [i[0]])] or ['NERASTA']))

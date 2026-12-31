exec("print('YNEOS'[all(map(str.__ne__,((input()+' ')*5)[2::2],(input()[::2]+' ')*4))::2]);" * int(input()))

from itertools import islice

def take_five(iterable): return list(islice(iterable, 5))

if __name__ == '__main__': print(take_five(range(100)))

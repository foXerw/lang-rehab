def filter_positive(lst):
    return list(filter(lambda x: x > 0, lst))

if __name__ == '__main__': print(filter_positive([-1, 2, 3]))

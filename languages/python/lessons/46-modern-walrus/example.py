def first_positive(lst):
    for x in lst:
        if x > 0: return x
    return None

if __name__ == '__main__': print(first_positive([-1, 3]))

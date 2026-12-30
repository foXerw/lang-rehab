def first_positive(lst):
    if (first := next((x for x in lst if x > 0), None)) is not None:
        return first
    return None

if __name__ == '__main__': print(first_positive([-1, 3]))

def first_positive(lst):
    # TODO: use walrus: if (n := next(...)) is not None
    for x in lst:
        if x > 0: return x
    return None

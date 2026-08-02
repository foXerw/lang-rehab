def unique_sorted(lst):
    return sorted(set(lst))

def common(a, b):
    return sorted(set(a) & set(b))


if __name__ == '__main__':
    print(unique_sorted([3, 1, 2, 3, 1]))
    print(common([1, 2, 3], [2, 3, 4]))

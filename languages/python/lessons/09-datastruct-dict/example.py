def merge_dicts(d1, d2):
    return {**d1, **d2}

def value_list(d):
    return sorted(d.values(), reverse=True)


if __name__ == '__main__':
    print(merge_dicts({'a': 1}, {'b': 2}))
    print(value_list({'x': 3, 'y': 1}))

def apply_twice(f, x):
    return f(f(x))


if __name__ == '__main__':
    print(apply_twice(lambda n: n + 1, 5))  # 7
    print(apply_twice(lambda s: s.upper(), "ab"))  # AB
    # lambda 常用于 sorted 的 key
    pairs = [(2, 'b'), (1, 'a')]
    print(sorted(pairs, key=lambda p: p[0]))  # [(1,'a'),(2,'b')]

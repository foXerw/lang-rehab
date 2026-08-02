def count_all(*args, **kwargs):
    return len(args) + len(kwargs)


if __name__ == '__main__':
    print(count_all(1, 2, 3))       # 3
    print(count_all(a=1, b=2))     # 2
    print(count_all(1, x=10))      # 2

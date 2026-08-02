def even_gen(n):
    for i in range(0, n, 2):
        yield i


if __name__ == '__main__':
    print(list(even_gen(6)))  # [0, 2, 4]
    # 生成器表达式
    print(sum(x for x in range(10) if x % 2 == 0))  # 20

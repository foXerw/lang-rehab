def make_adder(n):
    def adder(x):
        return x + n
    return adder


if __name__ == '__main__':
    add5 = make_adder(5)
    print(add5(10))  # 15

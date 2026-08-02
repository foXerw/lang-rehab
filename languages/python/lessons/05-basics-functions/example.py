# 完整可运行示例：照着读。
def power(base, exp=2):
    return base ** exp           # ** 是幂运算

def safe_divide(a, b):
    if b == 0: return None
    return a / b


if __name__ == "__main__":
    print(power(2, 3))      # 8
    print(power(5))         # 25（默认 exp=2）
    print(safe_divide(10, 2))  # 5.0
    print(safe_divide(10, 0))  # None

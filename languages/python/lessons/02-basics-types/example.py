# 完整可运行示例：照着读。
def type_name(value):
    t = type(value).__name__
    if t in ("int", "float", "str", "bool"):
        return t
    return "other"


if __name__ == "__main__":
    print(type_name(42))       # int
    print(type_name(3.14))     # float
    print(type_name("hello"))  # str
    print(type_name(True))     # bool

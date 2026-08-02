# 完整可运行示例：照着读。
def reverse_string(s):
    return s[::-1]   # 切片 [::-1] 反转

def shout(s):
    return s.upper() + "!"


if __name__ == "__main__":
    print(reverse_string("hello"))  # olleh
    print(shout("hi"))              # HI!

    # 字符串常用操作
    name = "Ada"
    print(name.upper())              # ADA
    print(name.lower())              # ada
    print(name * 3)                  # AdaAdaAda
    print(f"Hello, {name}!")         # Hello, Ada!
    print("a,b,c".split(","))        # ['a', 'b', 'c']

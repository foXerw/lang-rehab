# 完整可运行示例：照着读。
def format_temperature(celsius):
    f = celsius * 9 // 5 + 32
    return f"{celsius}°C = {f}°F"

def word_count(text):
    return len(text.split()) if text.strip() else 0


if __name__ == "__main__":
    print(format_temperature(0))     # 0°C = 32°F
    print(format_temperature(100))   # 100°C = 212°F
    print(word_count("hello world python"))  # 3

    # 文件读写（with 语句自动关闭）
    # with open("test.txt", "w") as f: f.write("hello")
    # with open("test.txt", "r") as f: print(f.read())

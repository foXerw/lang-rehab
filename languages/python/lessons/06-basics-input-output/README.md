# 输入与输出

## 学习目标
- 用 print 格式化输出（f-string / sep / end）。
- 用 input() 读用户输入。
- 用 with open() 读写文件。

## 精读

```python
print("Hello", "World", sep=", ")   # Hello, World
print("no newline", end="")         # 不换行
name = input("Name? ")              # 读一行
with open("f.txt", "w") as f: f.write("hi")   # 写文件
with open("f.txt", "r") as f: text = f.read() # 读文件
```

## 常见坑
- **input 返回 str**：`age = input()` → age 是字符串；要 int 用 `int(input())`。
- **with 自动关闭**：用 `with open(...)` 不用 `close()`——即使异常也关闭。
- **编码**：读写中文文件加 `encoding="utf-8"`。

## 动手
补完 `format_temperature`（f-string）和 `word_count`（`.split()`），然后 `track run --lang python 06-basics-input-output`。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/)
- 本节引入标准：py3.6
- 上一节：函数 def（）

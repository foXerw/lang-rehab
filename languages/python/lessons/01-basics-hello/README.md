# Hello, World 与 print

## 学习目标
- 写出第一个 Python 程序。
- 用 `print()` 输出文本。
- 理解 Python 基本语法：无分号、缩进、`def` 定义函数、f-string。

## 精读

**print**：Python 最常用的输出函数。

```python
print("Hello, World!")          # Hello, World!
print("Sum:", 1 + 2)            # Sum: 3
```

**定义函数**：用 `def`，缩进定义函数体（不用花括号）。

```python
def greet(name):
    return f"Hello, {name}!"    # f-string：用 {} 插入变量

greet("World")                  # "Hello, World!"
```

**f-string（Python 3.6+）**：在字符串前加 `f`，用 `{expr}` 插入表达式。

```python
name = "Ada"
f"Hello, {name}!"              # "Hello, Ada!"
f"{1 + 2}"                      # "3"
```

**脚本入口**：`if __name__ == "__main__":` 让文件既能被 import 又能直接运行。

## 常见坑
- **缩进不一致**：Python 用缩进定义块——Tab 和空格混用会报错。统一用 4 空格。
- **忘记冒号**：`def`/`if`/`for`/`while` 行末必须有 `:`。
- **f-string 需要 py3.6+**：老版本用 `"Hello, " + name` 或 `"Hello, %s" % name`。

## 动手
打开 `exercise.py`，按 `# TODO` 用 f-string 补完 `greet`，然后：

```bash
python rehab.py run --lang python 01-basics-hello
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/)
- 本节引入标准：py3.6
- 下一节：变量与基本类型

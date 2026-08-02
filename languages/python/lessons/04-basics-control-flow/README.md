# 控制流 if/for/while

## 学习目标
- 用 if/elif/else 分支、for/while 循环。
- 用 range、enumerate 遍历。
- 理解 break/continue。

## 精读

```python
for i in range(5): print(i)          # 0 1 2 3 4
for i, v in enumerate(["a","b"]):    # (0,'a') (1,'b')
if x > 0: ... elif x == 0: ... else: ...
while cond: ... break
```

## 常见坑
- **range 上界不含**：`range(5)` 是 0..4，不含 5。
- **for...else**：`else` 在循环正常结束（非 break）时执行——不常用但易混淆。

## 动手
补完 `fizzbuzz`（if/elif 链）和 `sum_evens`（for + if 或 sum 生成式），然后 `track run --lang python 04-basics-control-flow`。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/)
- 本节引入标准：py3.6
- 上一节：字符串与切片（）
- 下一节：函数 def（）

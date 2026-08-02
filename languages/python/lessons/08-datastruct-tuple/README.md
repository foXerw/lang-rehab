# tuple 元组

## 学习目标
- 理解不可变性、解包、多返回值。

## 精读
- a, b = (1, 2) 解包
- x, y = y, x 交换
- return (first, last) 多返回值

## 常见坑
- 单元素元组写 (42,) 不是 (42)。
- 元组不可变但元素可能可变。

## 动手
补完 swap_pair 和 first_last，然后 track run --lang python 08-datastruct-tuple。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/datastructures.html)
- 本节引入标准：py3.6
- 上一节：list 列表（）
- 下一节：dict 字典（）

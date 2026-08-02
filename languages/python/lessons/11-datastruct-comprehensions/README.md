# 推导式

## 学习目标
- 用 [expr for x in iter if cond] 列表推导、{k:v for ...} 字典推导。

## 精读
- [x**2 for x in range(5)] 列表推导
- [x for x in lst if x > 0] 带条件
- {c: s.count(c) for c in set(s)} 字典推导

## 常见坑
- 嵌套过深不如 for 循环。
- (x for x in ...) 生成器表达式是惰性的。

## 动手
补完 squares 和 char_counts，然后 track run --lang python 11-datastruct-comprehensions。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/datastructures.html)
- 本节引入标准：py3.6
- 上一节：set 集合（）
- 下一节：嵌套数据结构（）

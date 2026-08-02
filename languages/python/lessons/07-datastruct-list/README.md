# list 列表

## 学习目标
- 掌握 list 增删查、切片、排序。

## 精读
- `append/pop/insert/remove` 增删
- `sort()/reverse()` 排序
- `lst[1:3]` 切片
- `x in lst` 成员判断

## 常见坑
- **可变引用**：`b = a` 不是拷贝；用 `a.copy()`。
- **遍历时删除**：用推导式替代。

## 动手
补完 `sum_positive`（生成式 + sum）和 `evens`（列表推导），然后 `track run --lang python 07-datastruct-list`。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/datastructures.html)
- 本节引入标准：py3.6
- 下一节：tuple 元组（）

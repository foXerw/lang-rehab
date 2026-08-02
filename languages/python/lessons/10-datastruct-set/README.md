# set 集合

## 学习目标
- 用 set 去重、做集合运算 (|/\&/-)。

## 精读
- {1,2} | {2,3} 并集
- {1,2} & {2,3} 交集
- set(lst) 去重

## 常见坑
- set 无序；要排序用 sorted(set(x))。
- 元素须可哈希（list/dict 不行）。

## 动手
补完 unique_sorted 和 common，然后 track run --lang python 10-datastruct-set。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/datastructures.html)
- 本节引入标准：py3.6
- 上一节：dict 字典（）
- 下一节：推导式（）

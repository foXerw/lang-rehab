# dict 字典

## 学习目标
- 掌握增删查、get/items、合并。

## 精读
- d.get(key, default) 安全取值
- {**d1, **d2} 合并
- for k, v in d.items() 遍历

## 常见坑
- d[missing] 抛 KeyError；用 .get()。
- 遍历时修改 key 会报错。

## 动手
补完 merge_dicts 和 value_list，然后 track run --lang python 09-datastruct-dict。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/datastructures.html)
- 本节引入标准：py3.6
- 上一节：tuple 元组（）
- 下一节：set 集合（）

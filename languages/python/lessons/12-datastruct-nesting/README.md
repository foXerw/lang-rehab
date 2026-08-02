# 嵌套数据结构

## 学习目标
- 操作 list of dict、矩阵、嵌套遍历。

## 精读
- [p[name] for p in people] 提取嵌套值
- [x for row in matrix for x in row] 展平二维
- data[users][0][name] 深层访问

## 常见坑
- 浅拷贝只复制一层；嵌套用 copy.deepcopy()。
- 双重推导：外层 for 在前、内层 for 在后。

## 动手
补完 get_names 和 flatten，然后 track run --lang python 12-datastruct-nesting。

## 延伸阅读
- [Python 官方文档](https://docs.python.org/3/tutorial/datastructures.html)
- 本节引入标准：py3.6
- 上一节：推导式（）

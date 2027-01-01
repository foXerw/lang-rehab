# 原样打印参数

## 思路

双引号能避免字段拆分与路径名展开。把格式串固定，让用户内容只充当数据。

## 边界与练习

以减号开头的参数容易被 echo 解释成选项。再试带百分号的文本。

## 延伸阅读

[Bash 使用手册](https://www.gnu.org/software/bash/manual/bash.html)

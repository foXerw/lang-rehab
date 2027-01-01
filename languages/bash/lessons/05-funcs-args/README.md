# 逐个保留参数

## 思路

双引号内的 $@ 能将位置参数展开成独立的词。循环变量用 local 声明可避免污染外层。

## 边界与练习

对比 $* 的行为。把通配符作为实参时不应列出当前目录。

## 延伸阅读

[Bash 使用手册](https://www.gnu.org/software/bash/manual/bash.html)

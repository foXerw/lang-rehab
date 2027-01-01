# 累加整数参数

## 思路

用局部变量保存总和。算术展开的值可以赋给变量，无需调用外部工具。

## 边界与练习

单独执行算术命令时，结果为 0 的退出状态非零，容易触发 set -e。

## 延伸阅读

[Bash 使用手册](https://www.gnu.org/software/bash/manual/bash.html)

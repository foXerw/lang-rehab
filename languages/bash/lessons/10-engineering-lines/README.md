# 读取标准输入

## 思路

清空 IFS 可以保留首尾空白。read 的 -r 选项让反斜杠保持原义。

## 边界与练习

末行没有换行时 read 可能已读到数据却返回失败。把剩余内容也纳入循环条件。

## 延伸阅读

[Bash 使用手册](https://www.gnu.org/software/bash/manual/bash.html)

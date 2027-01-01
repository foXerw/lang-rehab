# 提取正则捕获组

## 思路

双中括号中用正则匹配并从 BASH_REMATCH 数组读取子表达式。匹配后先取值，再做其他匹配。

## 边界与练习

点号在正则中有特殊含义。用首尾锚点拒绝多余后缀。

## 延伸阅读

[Bash 使用手册](https://www.gnu.org/software/bash/manual/bash.html)

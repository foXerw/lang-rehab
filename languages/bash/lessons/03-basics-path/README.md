# 提取文件名

## 思路

用两个井号删除最长匹配前缀。这里的匹配使用 shell 模式语法。

## 边界与练习

只删除最短前缀会留下中间目录。测试带空格的路径和根目录。

## 延伸阅读

[Bash 使用手册](https://www.gnu.org/software/bash/manual/bash.html)

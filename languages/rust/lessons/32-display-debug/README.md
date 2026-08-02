# Display 与 Debug

## 学习目标
实现 Display/Debug trait。

## 精读

以下是本节的参考实现（`example.rs`），仔细阅读注释和代码结构：

```rs
impl std::fmt::Display for Money { fn fmt(&self, f: &mut std::fmt::Formatter) -> std::fmt::Result { write!(f, "${:.2}", self.0) } }
```

本节对应 Rust 版本：`rs2015`。理解上述代码后，在 `exercise.rs` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 注意 `test` 文件中的**边界断言**——空输入、零值、负数、单元素等情况。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.rs`，按 `TODO` 补完代码，然后：

```bash
track run --lang rust 32-display-debug
```

测试变绿即掌握。

## 延伸阅读
- [Rust 官方文档](https://doc.rust-lang.org)
- 本节引入版本：rs2015
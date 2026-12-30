# Builder 模式

## 学习目标
用 Builder 模式构建对象。

## 精读

先尝试练习，再对照参考实现（`example.rs`）检查自己的写法。

```rs
pub struct Config { pub host: String, pub port: u16 }
pub struct ConfigBuilder { host: Option<String>, port: Option<u16> }
impl ConfigBuilder {
    pub fn new() -> Self { ConfigBuilder { host: None, port: None } }
    pub fn host(mut self, h: &str) -> Self { self.host = Some(h.into()); self }
    pub fn port(mut self, p: u16) -> Self { self.port = Some(p); self }
    pub fn build(self) -> Config { Config { host: self.host.unwrap_or_else(|| "localhost".into()), port: self.port.unwrap_or(8080) } }
}
```

本节对应 Rust 版本：`rs2015`。理解上述代码后，在 `exercise.rs` 中按 `TODO` 提示实现相同功能。

## 常见坑

- 对照断言检查返回值和类型。再试一个用例没有覆盖的输入。
- 仔细看 `TODO` 注释的提示，不要改函数签名。
- 如果测试报错，先看错误信息定位问题，再修改 `exercise`。

## 动手

打开 `exercise.rs`，按 `TODO` 补完代码，然后：

```bash
python rehab.py run --lang rust 47-builder-pattern
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Rust 官方文档](https://doc.rust-lang.org)
- 本节引入版本：rs2015
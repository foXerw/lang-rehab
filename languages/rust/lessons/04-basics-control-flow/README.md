# 控制流

## 学习目标
用 if/match 控制流程。

## 精读

先尝试练习，再对照参考实现（`example.rs`）检查自己的写法。

```rs
pub fn fizzbuzz(n: i32) -> String {
    match (n%3, n%5) { (0,0)=>"FizzBuzz".into(), (0,_)=>"Fizz".into(), (_,0)=>"Buzz".into(), _=>n.to_string() }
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
python rehab.py run --lang rust 04-basics-control-flow
```

通过后，合上示例，试着解释一条断言为什么成立。下次复习时再从骨架写一遍。

## 延伸阅读
- [Rust 官方文档](https://doc.rust-lang.org)
- 本节引入版本：rs2015
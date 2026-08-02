# Python 课程库设计文档

- 日期：2026-08-02
- 状态：已通过头脑风暴，转入实现
- 仓库：<https://github.com/foXerw/lang-rehab>
- 范围：Python 全部 11 track / 53 节课程

## 1. 定位

lang-rehab 的**第二门语言**。复用 `track` CLI（多语言发现机制），适配 Python 的特点（解释型、pytest 测试、动态类型、版本演进 py3.6→3.12）。

## 2. 11 Track / 53 节

| Track | 主题 | 节数 | 代表课 |
|---|---|---|---|
| 1 基础 | 变量/类型/字符串/控制流/函数/IO | 6 | hello, types, strings, control-flow, functions, input-output |
| 2 数据结构 | list/tuple/dict/set/推导式/嵌套 | 6 | list, tuple, dict, set, comprehensions, nesting |
| 3 函数进阶 | lambda/args-kwargs/闭包/装饰器/生成器 | 5 | lambda, args-kwargs, closures, decorators, generators |
| 4 面向对象 | class/继承/魔法方法/property/dataclass | 6 | class-basics, inheritance, dunder-methods, properties, classmethod, dataclasses |
| 5 错误处理 | try-except/自定义异常/上下文管理器/assert | 4 | try-except, custom-exceptions, context-managers, assertions |
| 6 模块与包 | import/包结构/命名空间/venv | 4 | import-basics, packages, namespaces, virtual-env |
| 7 函数式与类型 | map-filter/itertools/functool/type-hints | 4 | map-filter, itertools, functools, typing-basics |
| 8 标准库精选 | pathlib/collections/datetime/json/os-sys | 5 | pathlib, collections, datetime, json, os-sys |
| 9 并发 | threading/multiprocessing/asyncio/concurrent | 4 | threading, multiprocessing, asyncio, concurrent-futures |
| 10 现代 Python | f-string/海象/match-case/泛型/py3.12 | 5 | f-strings, walrus, match-case, type-hints-advanced, py312 |
| 11 工程实践 | pytest/logging/packaging/best-practices | 4 | testing, logging, packaging, best-practices |

## 3. 5 文件契约（Python 版）

| 文件 | 内容 |
|---|---|
| `meta.toml` | id=`py/<track>/<topic>`、title、track、order、prerequisites、introduced（py3.6/3.8/3.10/3.12）、objective、tags |
| `README.md` | 学习目标 / 精读 / 常见坑 / 动手（`track run --lang python <dir>`） |
| `example.py` | 完整可运行参考示例 |
| `exercise.py` | 练习骨架（含 `# TODO`，shipped 为 RED） |
| `test.py` | pytest 测试：`from exercise import *` + `assert` 断言 |

## 4. track.toml（Python）

```toml
name = "Python"
std_default = "3.12"
test_cmd = "python -m pytest {lesson_dir}/test.py -q"
lesson_glob = "lessons/*/"
```

- 无 `build_cmd`（Python 不编译）。
- 无 `configure_cmd`（pytest 通过 `pip install -e ".[dev]"` 全局装）。
- `test_cmd` 直接跑 pytest（exit 0=通过、非 0=失败）。

## 5. 工具改动

`runner.py`：放宽 `build_cmd` 为**可选**——track.toml 无 `build_cmd` 时跳过构建步骤（`build()` 直接返回成功）。`configure_cmd` 已可选。

## 6. 站点

- `site/python.html`：复制 `_template.html`，填 Python 特性介绍（概述 + 53 条特性 + 学习路径）。
- `site/index.html`：加 Python 卡片。
- `track site --lang python`：重生成 `site/python/*.html` 详情页。

## 7. 实现顺序

1. 工具改动（build_cmd 可选）+ Python track.toml + 首课验证。
2. Track 1 全 6 节。
3. Python 站点页 + index 更新。
4. 后续 Track 2–11 逐批生产（同 C++ 节奏）。

## 8. 决策记录

1. 范围：全面（53 节 / 11 track，和 C++ 对等）。
2. 测试用 pytest（assert 断言）。
3. `introduced` 用 Python 版本号。
4. 工具改动：build_cmd 可选。

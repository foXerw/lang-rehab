# 课程结构与扩展

## 一节课

在 `languages/<语言>/lessons/NN-主题-知识点/` 放置以下文件。新目录使用数字、字母和连字符，便于跨平台构建。

| 文件 | 责任 |
| --- | --- |
| `meta.toml` | 课程 ID、名称、主题、全局序号、前置 ID、版本、标签、目标、题面 |
| `exercise.*` | 保留签名和能编译的占位实现，留出 TODO |
| `test.*` | 执行断言并给出失败信息，至少覆盖正常输入和一个边界 |
| `example.*` | 与测试兼容的参考实现。C++ 独立示例把 main 放在最后 |
| `README.md` | 中文笔记、常见错误、练习方法和延伸阅读 |

以 [Python 的闭包课](../languages/python/lessons/15-funcs-closures/meta.toml) 为例，`objective` 描述学习目标，`task` 直接交代要写的行为。题面不应泄露完整实现。ID 在所有语言间唯一，保持既有 ID 可以延续用户进度。前置 ID 属于同一语言，首课写空列表 `[]`。推荐顺序先满足依赖，再参考 `order`。

## 语言与运行器

每门语言的 `track.toml` 描述测试环境。可参考 [C++](../languages/cpp/track.toml) 和 [JavaScript](../languages/javascript/track.toml)。

- `requires` 列出运行命令，`files` 列出网页工作副本还需要复制的项目文件。
- `minimum` 按工具名填最低版本字符串，例如 `{ go = "1.22" }`。`setup` 提供中文安装建议。版本检查默认使用 `--version`，特殊参数和 Python 模块在 `tools/track/doctor.py` 中处理。网页和 CLI 共用 `diagnose`，完整检查直接复用首课参考答案和单课运行器。
- `configure_cmd`、`configure_marker`、`build_cmd` 用于需要准备依赖或编译的课程。新增练习必须重新配置时设 `configure_on_change = true`。
- `test_cmd` 只测试目标课。命令按参数拆分后直接启动，支持 `{lesson_dir}`、`{lesson_id}` 和平台可执行文件后缀 `{exe}`，不经过 shell。JavaScript 额外要求一行明确的 PASS，避免没有完成断言的异步任务静默退出。
- `diagnostic` 是按难度选择的摸底题 ID 列表，可省略。新语言可在 `site/assets/app.js` 的图标和主题表里加入显示名称。
- 命令行也可以用 Cargo 测试 Rust 全部课程。新增 Rust 课程时同步登记到 `languages/rust/src/lib.rs`。

## 完成检查

1. 在对应的 `site/<语言>.html` 阅读目录里登记特性。保留 `data-feature` 和 `data-status`，新语言可从 `site/_template.html` 起步。
2. 先用 `python rehab.py doctor --lang <语言> --full` 试运行首课，再在未填写答案的课程副本运行 `python rehab.py verify --lang <语言> <序号>`，确认骨架能运行且断言不通过，参考实现通过。
3. 运行 `python rehab.py site` 生成独立可读的详情页和离线数据，再运行 `python rehab.py catalog-check` 和 `python -m pytest -q`。
4. 重启本机服务，从课程库打开新课，确认前置、题面、代码和笔记链接。生成文件随课程一并提交，保留已有详情页链接。

历史设计笔记保存在 `docs/superpowers/`，当前行为以课程文件和测试为准。

# LangRehab · 编程语言复健

很久没写一门语言了？先试着补完一段短代码。卡住时看断言和笔记，能独立写出来以后隔几天再试。

这里有 **12 门语言、336 节练习**。每节包含中文题面、练习骨架、测试、参考实现和精读笔记。命令行和本地网页共用一份进度。

## 开始练习

需要 Python 3.11 或更新版本。在仓库根目录运行

```shell
python rehab.py doctor
python rehab.py
```

打开 [本机训练页](http://127.0.0.1:8765/)。Windows 也可以双击 `开始复健.cmd`，自动启动服务并打开浏览器。使用期间保留终端，按 Ctrl+C 停止。如果端口被占用，用 `python rehab.py serve --port 8769 --open`。

**编译和判题都在运行服务的电脑上完成。** 服务本身只依赖 Python 标准库，使用启动它的解释器和 PATH。只需准备想练的语言。安装或更新工具后，重新打开终端并启动服务。

## 环境检查

点击本机训练页右上角的 **环境检查**，可查看当前语言的工具版本、检查全部语言，或点某门语言旁的 **试运行**。版本通过只代表工具可以启动且版本达标。试运行会在独立临时目录里编译或执行首课参考答案，能发现编译器、链接器和依赖还原问题。检查不会执行草稿、改动课程或记入进度。

```shell
python rehab.py doctor
python rehab.py doctor --lang go
python rehab.py doctor --lang typescript --full
```

省略 `--lang` 会检查全部语言。发现缺失或异常时显示修复建议并返回非零退出码，其他语言仍可练习。检查不会自动安装工具链。首次构建可能需要下载依赖。

| 语言 | 课程数 | 测试环境 | 先试这组主题 |
| --- | ---: | --- | --- |
| C++ | 58 | CMake 3.20+、支持 C++20 的编译器，已附 doctest | 引用、闭包、智能指针 |
| Python | 53 | `python -m pip install pytest` | 推导式、装饰器、异步 |
| JavaScript | 42 | Node.js 18+，无需安装 npm 包 | 闭包、Promise、可选链 |
| Rust | 49 | Rust 1.85+，单课使用 rustc | 借用、模式匹配、Rc |
| C# | 50 | .NET 8 SDK 或更新 SDK 加 .NET 8 运行时，首次还原 NuGet 依赖 | 属性、泛型、LINQ |
| C | 12 | CMake 3.20+、支持 C17 的编译器 | 指针、缓冲区、动态内存 |
| Java | 12 | JDK 17+，需要 java 和 javac | 记录、集合、Stream、异步 |
| Go | 12 | Go 1.22+，仅用标准库 | 切片、接口、通道 |
| TypeScript | 12 | Node.js 18+、TypeScript 5+，可用 `npm install -g typescript` | 类型收窄、泛型、异步错误 |
| SQL | 12 | Python 自带 sqlite3，SQLite 3.25+，每组测试使用独立内存数据库 | 连接、分组、窗口函数 |
| Bash | 12 | Bash 4+，Windows 可用 Git for Windows 自带的 Bash | 引号、参数、标准输入 |
| PowerShell | 12 | PowerShell 7+，使用 `pwsh` | 对象管道、哈希表、JSON |

**只运行可信代码。** 本机服务仅绑定 127.0.0.1，提交后会以当前用户的系统权限执行代码。工作副本用于保护课程文件，不能隔离程序对本机的访问。请勿暴露端口或用于多人在线判题。

直接打开 [site/index.html](site/index.html) 可离线选课、写草稿、收藏和看示例。静态模式不执行代码、不判分。不同地址的浏览器存储相互独立，切换前可以用编辑器的复制按钮带走代码。

## 选一条路径

- **快速摸底**从每门语言选出 5 道代表题。能独立写出的直接通过，不熟的题可以先跳过。结果按每题最近一次判分汇总，显示值得回练的主题。
- **今日训练**先安排未通过的练习，再安排已到期的复习，余下的新课按前置关系和课程编号排序。首次通过后隔 1 天再练，后续间隔依次为 3、7、14、30 天，最长 30 天。提前重复通过不会推迟到期日。
- **课程库**按关键词、编号、标签、主题或状态找题。前置课程提供建议，允许直接跳到需要复习的内容。
- **复习清单**收集到期、失败和收藏的练习。重练默认显示初始骨架，可载入上次答案。补完 TODO 后按 Ctrl+Enter 或 ⌘+Enter 执行测试。

例如练 Python 时，试着从“闭包与作用域”写出两个互不干扰的加法器。如果测试没通过，先比对输入和返回值，再看参考示例。通过后关掉示例，解释为什么外层函数返回后增量仍然存在。

## 终端与编辑器

```shell
python rehab.py plan --lang python -n 3
python rehab.py list --lang python
python rehab.py run --lang python 15
python rehab.py run --lang python 15 --draft
python rehab.py next --lang python
python rehab.py progress
python rehab.py map
```

- `run` 默认测试 `languages/<语言>/lessons/<课程>/exercise.*`，适合直接用 IDE 编辑。课程参数支持序号、目录名、完整 ID。网页提交保存在 `.rehab/<语言>/lessons/<课程>/`，用 `--draft` 可以复跑该份代码。
- 单课测试通过或失败都会更新 `progress.json`，编译、配置、缺少工具或超时不改进度。个人进度、网页提交和导出的 `progress.md` 已从版本控制排除。未提交的草稿和收藏保存在当前浏览器。
- `python rehab.py validate --lang rust` 批量测试 IDE 版本，只补录新通过的题。尚未完成的骨架会失败并返回非零退出码，已有网页成绩不会被批量清零。
- 也可以安装 `python -m pip install -e ".[dev]"`，之后在仓库内使用 `track` 或 `python -m track` 代替 `python rehab.py`。

## 维护课程

```shell
python -m pip install -e ".[dev]"
python -m pytest -q
python rehab.py verify --lang javascript 13
python rehab.py catalog-check
python rehab.py site
```

`verify` 在单独的验证目录依次运行练习骨架与参考答案，要求骨架失败、参考答案通过。省略序号时检查整门语言。它不会写个人进度，适用于未填写过答案的课程源文件。

课程元数据和测试文件是训练页的数据来源。每次启动本机服务会读取最新内容。修改课程后，重新启动服务并运行 `site` 更新静态数据与详情页。生成的数据包含当前 `exercise.*` 内容，发布前请检查个人答案没有被带入。

参阅[课程结构与扩展说明](docs/roadmap.md)。

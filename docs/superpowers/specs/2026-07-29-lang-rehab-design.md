# lang-rehab 设计文档

- 日期：2026-07-29
- 状态：已通过头脑风暴，待用户复核 → 转入实现规划
- 仓库：<https://github.com/foXerw/lang-rehab>
- 首期目标语言：C++（架构自第一天起支持多语言扩展）

---

## 1. 项目定位

`lang-rehab` 是一个**以"语言特性"为基本单位的渐进式课程库**。

- 服务对象：曾经学过、但长期不用已生疏的开发者（"复健"），以及从零起步的新手。
- 核心循环：**读懂笔记 → 跑通示例 → 写完练习 → 测试变绿 = 掌握一个特性**。
- 内容与工具解耦：课程内容是结构化的目录与文件；一个轻量 CLI 负责校验测试、维护进度、生成学习地图。加一门新语言只需新增一个目录，工具代码不动。

一句话：**渐进式重学一门编程语言的所有特性，多语言可扩展，当前聚焦 C++。**

## 2. 目标与非目标

### 目标

1. **渐进式全覆盖**：以可学习的依赖顺序覆盖目标语言的全部主要特性。
2. **可验证的掌握**：每节课都有自动化测试，"测试变绿"是掌握的客观判据。
3. **进度可见**：工具自动维护进度，生成人可读的学习地图。
4. **多语言可扩展**：加一门语言零改工具代码，只加内容目录 + 一份语言配置。
5. **复健与新手兼顾**：笔记分层（目标 / 精读 / 常见坑 / 延伸），既有快速回溯也有深入讲解。

### 非目标（首期）

- 不做在线平台 / Web 界面 / 账号系统——纯本地、Git 友好。
- 不做自动判题服务端、不做题目提交与排行。
- 不覆盖 pre-C++11 的遗留写法（视为历史，不单独成课；遇到时在"常见坑"里点一下）。
- 不做完整 IDE 或编辑器集成（clangd/格式化是后期可选项）。

## 3. 架构概览

### 3.1 课程组织模型

采用**依赖图**模型：每节课在 `meta.toml` 中声明 `prerequisites`（前置课程的 id 列表），所有课构成一张可学习的有向无环图。

- CLI 默认把这张图**拓扑排序成一条推荐学习顺序**，但也允许跳着学。
- "已解锁"= 该课所有前置课的测试都已通过。
- 适合复健场景：可以按需跳读、回头补课，而非死板线性。

### 3.2 仓库骨架

```
lang-rehab/
├─ README.md
├─ docs/
│  ├─ roadmap.md              # 人读的学习路线 / 特性分类总览
│  └─ superpowers/specs/      # 设计文档（本文档所在）
├─ tools/
│  └─ track/                  # 轻量 CLI（Python，语言无关）
│     ├─ __main__.py          # 入口：track list / next / run / validate / progress / map
│     ├─ model.py             # 解析 languages/*/track.toml + 各 lesson meta.toml
│     ├─ runner.py            # 按各语言声明调用 build / test
│     └─ report.py            # 生成 progress.json + progress.md 学习地图
├─ languages/
│  └─ cpp/
│     ├─ track.toml           # 语言配置：编译/测试命令、特性目录、lesson glob、标准版本
│     ├─ CMakeLists.txt       # 本语言构建入口
│     └─ lessons/
│        └─ 01-basics-hello/  # 一节课 = 一个目录（见 §4）
│           ├─ meta.toml
│           ├─ README.md
│           ├─ example.cpp
│           ├─ exercise.cpp
│           └─ test.cpp
├─ progress.json              # 工具自动维护的进度状态（机读）
└─ progress.md                # 工具生成的可读进度地图（人读）
```

### 3.3 多语言扩展机制

工具完全由 `languages/<lang>/track.toml` 驱动，不硬编码任何语言。`track.toml` 声明：

```toml
name = "C++"
std_default = "c++20"
build_cmd   = "cmake --build build"
test_cmd    = "ctest --test-dir build -R '{lesson_id}' --output-on-failure"
lesson_glob = "lessons/*/"
```

- `{lesson_id}` 等占位符由 `runner.py` 在调用时替换。
- 加 Python 时：新增 `languages/python/track.toml`（声明 `python -m pytest` 之类）+ 一批 lesson 目录。`tools/` 一行不改。
- 工具枚举 `languages/*/track.toml` 自动发现已支持的语言。

## 4. 一节课的契约

每节课是一个目录 `NN-<track>-<topic>/`，**固定 5 个文件**：

| 文件 | 作用 | 读者 |
|---|---|---|
| `meta.toml` | 静态元数据（见下） | 工具 |
| `README.md` | 学习目标、为什么需要、精读讲解、常见坑、延伸阅读 | 人 |
| `example.cpp` | 完整可运行示例，配密集中文注释 | 照着读 |
| `exercise.cpp` | 练习骨架，含 `// TODO:` 占位和明确要求 | 动手做 |
| `test.cpp` | doctest 测试，`#include "exercise.cpp"` 后断言行为 | 验证掌握 |

### 4.1 `meta.toml`（静态，工具读，永不自动改写）

```toml
id            = "cpp/basics/hello"          # 稳定唯一 id：语言/track/名
title         = "Hello, World 与 main"
track         = "basics"                    # 所属 track（分组）
order         = 1                           # track 内顺序
prerequisites = []                          # 前置课 id 列表（构成依赖图）
introduced    = "cpp98"                     # 该特性由哪个标准引入
tags          = ["main", "io"]              # 自由标签
objective     = "能写出最小 C++ 程序并理解编译/运行流程"
```

### 4.2 测试组织

`test.cpp` 用 `#include "exercise.cpp"` 文本包含被测代码——每节课**自包含、零链接配置**，最省心。若后续需要正经分离编译，可作为进阶 track 的主题，不作为默认。

## 5. 进度模型（静态 / 动态分离）

**关键设计**：静态契约（`meta.toml`）与动态进度彻底分离，互不覆盖。

- `meta.toml` 只存静态信息，工具永不写它。
- **所有动态状态**集中在仓库根的 `progress.json`，按 lesson id 索引：

```json
{
  "cpp/basics/hello": {
    "tests_passed": true,
    "last_run": "2026-07-29T20:00:00Z",
    "manual": "done"
  }
}
```

- `manual` ∈ `todo | studying | done | skipped`。
- `tests_passed` 由 `track validate` 实际跑测试得出。
- 一节课的"完成"= `tests_passed == true && manual != "skipped"`。

## 6. 工具层 CLI（`track`）

`tools/track/` 用 Python 3 标准库实现，**零第三方依赖**；TOML 读取用 3.11+ 内置 `tomllib`。

| 命令 | 作用 |
|---|---|
| `track list [--lang cpp] [--track basics]` | 按推荐顺序列出课程，标出前置 / 已解锁状态 |
| `track next [--lang cpp]` | 推荐下一节（前置已 done、未完成、最靠前的） |
| `track run <lesson>` | 编译并跑该课测试，报通过 / 失败 |
| `track validate [lesson] [--lang cpp]` | 跑全部 / 指定课测试，回写 `progress.json` |
| `track progress [--lang cpp]` | 进度摘要（完成数 / 总数、各 track 完成率） |
| `track map` | 重新生成 `progress.md` 学习地图 |

`progress.md`（工具生成，纯 Markdown，Git 可看 diff）示例：

```markdown
# 🗺️ C++ 复健进度地图
总进度: ██░░░░░░░░░░░░ 2/58 (3%)

## Basics (2/6) ██████░░░░
- [x] 01 Hello, World 与 main          [cpp98] ✓
- [x] 02 值、变量、基本类型             [cpp98] ✓
- [ ] 03 控制流：if/for/while          [cpp98] ⏳ 前置: 02
```

## 7. C++ 技术栈默认值

| 维度 | 默认 | 理由 |
|---|---|---|
| 编译目标标准 | **C++20** | 2026 年 MSVC/GCC/Clang 均稳定支持，覆盖绝大多数现代特性 |
| 内容跨度 | **C++11 → C++23** | 每节课 `introduced` 标"哪个标准引入"，看演进 + 用现代写法 |
| 构建系统 | **CMake + Presets** | 事实标准，跨平台，抹平编译器差异 |
| 编译警告 | `-Wall -Wextra -Wpedantic` | 把"写干净代码"内建进每节课 |
| 测试框架 | **doctest** | 单头、编译最快、断言干净；每课自包含最省心 |
| 工具 CLI | **Python 3（仅标准库）** | 零依赖；`tomllib` 读 TOML |
| 格式化 / lint | clang-format + clang-tidy | 后期接入，不阻塞首期 |

## 8. 特性路线图（内容骨架）

约 **58 节 / 11 条 track**，按依赖渐进，每节标标准版本。骨架如下（完整清单在实现阶段落进 `docs/roadmap.md`）：

| Track | 节数 | 代表课 | 标准跨度 |
|---|---|---|---|
| 1 基础 | 6 | hello/main、类型与 `auto`、控制流、函数、作用域 | 98→11 |
| 2 指针/引用/内存 | 5 | 指针、引用、`const`/`constexpr`、new/delete、`string_view` | 98→17 |
| 3 复合类型 | 4 | struct/class、enum class、结构化绑定 | 98→17 |
| 4 函数进阶 | 4 | 重载、函数指针、lambda、泛型 lambda | 11→14 |
| 5 面向对象 | 5 | 封装、继承、virtual/多态、多继承、RTTI | 98 |
| 6 资源与移动语义 | 6 | RAII、右值/移动、完美转发、智能指针、异常、三五零法则 | 11 |
| 7 模板 | 6 | 函数/类模板、特化、可变参数、CTAD、**concepts** | 11→20 |
| 8 标准库 | 6 | 容器、迭代器、算法、**ranges**、optional/variant、正则 | 11→20 |
| 9 并发 | 5 | thread、mutex、async/future、原子与内存序、**协程** | 11→20 |
| 10 现代 C++ 精选 | 5 | `consteval`、`<=>`、**modules**、综合重写、C++23 亮点 | 17→23 |
| 11 进阶与工程 | 6 | 类型推导、SFINAE/`if constexpr`、type traits、**UB 与坑**、工具链、编译模型/ODR | 17 |

## 9. 测试策略

- 每节课 `test.cpp` 是该课"掌握"的唯一客观判据；`track validate` 全量跑测试。
- 示例与练习分离：`example.cpp` 是参考答案式的可读示例（不被测试直接断言），`exercise.cpp` 是被测对象。
- 测试默认断言"练习按要求实现后的正确行为"；TODO 未填完时测试自然失败，符合"渐进"语义。
- 未来可加 `clang-tidy` 作为额外质量门（非阻塞）。

## 10. 目录与命名约定

- 课目录名：`NN-<track>-<topic>/`，`NN` 为两位数序号，便于排序。
- lesson id：`<lang>/<track>/<topic-slug>`，跨语言全局唯一、稳定，作为依赖图节点和进度键。
- 多语言并存时，`--lang <lang>` 限定作用域。聚合类命令（`list`/`validate`/`progress`/`map`）不传时跨全部语言执行；`next`/`run` 必须明确语言或课程，否则报错提示。

## 11. 风险与取舍

- **风险：内容体量大（58 节）**。对策：先打通"工具 + 1～2 条 track 端到端"，再批量铺内容；内容是数据，铺起来快。
- **取舍：文本包含 `exercise.cpp`** 牺牲了正经分离编译教学，换取每课零配置。作为非目标项可接受，必要时单开一节讲分离编译。
- **风险：跨平台编译器差异**。对策：CMake + Presets 抹平；首期以 GCC/Clang 为主、MSVC 兼容测试。
- **取舍：依赖图 vs 线性**。依赖图略复杂但更贴合复健"跳读/补课"，值得。

## 12. 未来扩展（非首期）

- `track graph`：输出 Mermaid/dot 依赖图，可视化学习路径。
- clang-format / clang-tidy 自动接入。
- 更多语言：Python、Rust、Go……按 §3.3 机制新增即可。
- Web 进度看板（若需要）。

---

## 决策记录（来自头脑风暴）

1. 项目形态：**结构化特性课程库**（vs Koans 式 / 交互式 CLI）。
2. 工具层：**带轻量 Python 脚本/CLI**（vs 零工具 / 完整 TUI）。
3. 课程模型：**依赖图，默认渲染为推荐顺序**（vs 线性阶梯 / 扁平目录）。
4. 仓库名：**`lang-rehab`**。
5. 测试框架：**doctest**（vs Catch2 / GoogleTest）。
6. 编译目标：**C++20**，内容跨度 C++11→23。

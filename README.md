# lang-rehab

> 渐进式重学一门编程语言的所有特性。多语言可扩展，当前聚焦 **C++**。

`lang-rehab` 是一个以"语言特性"为基本单位的**渐进式课程库**，服务两类人：

- **复健者**：曾经学过、但长期不用已生疏，想系统性地把一门语言重新捡回来。
- **新手**：从零起步，按可学习的依赖顺序，逐步掌握目标语言的全部主要特性。

## 核心循环

```
读懂笔记  →  跑通示例  →  写完练习  →  测试变绿  =  掌握一个特性
```

每节课固定 5 个文件：精读笔记、可运行示例、动手练习、自动化测试、机器可读的元数据。一个轻量 CLI（`track`）负责校验测试、维护进度、生成学习地图。

## 状态

🚧 规划中 —— 设计文档见 [`docs/superpowers/specs/2026-07-29-lang-rehab-design.md`](docs/superpowers/specs/2026-07-29-lang-rehab-design.md)。

## 快速开始

需要：Python 3.11+、CMake ≥ 3.20、一个 C++20 编译器（GCC/Clang/MSVC）。

```bash
git clone https://github.com/foXerw/lang-rehab.git
cd lang-rehab
python -m pip install -e ".[dev]"          # 安装 track CLI（开发模式）

cd languages/cpp
cmake -S . -B build && cmake --build build --config Release  # 配置 + 构建 C++ 课程
cd ../..

python -m track next     --lang cpp   # 推荐下一节
python -m track run      --lang cpp 01-basics-hello   # 跑某一节测试（红=还没做）
python -m track list     --lang cpp   # 按推荐顺序列出课程
python -m track validate --lang cpp   # 跑全部测试，回写进度
python -m track map                   # 生成 progress.md 学习地图
```

> 用 `python -m track` 最省心（不依赖 PATH）。如果 Python 的 `Scripts/` 目录已在 PATH 上，也可以直接敲简写 `track ...`。

每节的练习以 `// TODO` 形式 shipped（测试为红）。把 TODO 补完、`python -m track run` 变绿即"掌握"。

## 如何新增一节课

一节课 = `languages/<lang>/lessons/NN-<track>-<topic>/` 下 5 个文件：

| 文件 | 作用 |
|---|---|
| `meta.toml` | 静态元数据：`id`(=语言/track/名)、`title`、`track`、`order`、`prerequisites`、`introduced` |
| `README.md` | 学习目标 / 精读 / 常见坑 / 延伸 |
| `example.cpp` | 完整可运行参考示例 |
| `exercise.cpp` | 练习骨架（含 `// TODO`，shipped 为红） |
| `test.cpp` | `#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN` + `#include "doctest.h"` + `#include "exercise.cpp"` + 断言 |

约束：目录名只能含 `[0-9A-Za-z-]`（它会被原样用作 CTest `-R` 模式）；`id` 全局唯一且稳定。

## 如何新增一门语言

新增 `languages/<新语言>/track.toml`（声明 `configure_cmd`/`build_cmd`/`test_cmd`/`lesson_glob`）+ 一批 lesson 目录即可，工具代码无需改动。

## 站点

每门语言一个**手写的静态特性介绍页**（语言概述 + 逐特性介绍 + 学习路径），位于 `site/`：

- `site/index.html` — 语言入口。
- `site/<key>.html` — 各语言目录页（当前 `cpp.html`）。
- 直接浏览器打开，或托管到 GitHub Pages。

页面以**特性介绍**为主；课程覆盖情况（`available` = 已有课程 / `planned` = 计划中）作为隐藏的 `data-status` 元数据保留，不在页面上直接展示。用一条命令校验其与实际课程一致：

```bash
python -m track catalog-check [--lang cpp]   # 不一致时退出码 1，可进 CI
```

每个特性另有**单独的详情页**（`site/<key>/<slug>.html`），由该课 `README.md` 渲染而成（无课程的特性显示"规划中"）。一次生成所有详情页：

```bash
python -m pip install -e ".[site]"     # 装可选依赖 markdown（仅站点生成需要）
python -m track site [--lang cpp]      # 渲染 README → site/cpp/*.html
```

课程 README 更新后重跑 `track site` 再提交生成的页面。`track catalog-check` 会校验每条特性都有详情页（缺失报 `missing_detail`）。

新增一门语言的目录页：复制 `site/_template.html` → `site/<key>.html`，照其中注释填内容，再在 `site/index.html` 加一张卡片。

## 多语言

工具与内容解耦：加一门新语言只需新增一个 `languages/<lang>/` 目录和一份语言配置，工具代码一行不改。

## License

MIT（待定）。

# 每语言特性目录静态页 设计文档

- 日期：2026-08-01
- 状态：已通过头脑风暴，待用户复核 → 转入实现规划
- 仓库：<https://github.com/foXerw/lang-rehab>
- 首期目标语言：C++（站点结构与命令自第一天起支持多语言扩展）

---

## 1. 背景与定位

`lang-rehab` 当前用 `docs/roadmap.md`（11 track / 58 特性的人读骨架）+ `track` CLI 生成的 `progress.md`（个人进度地图）来表达"这门语言有哪些特性、学到哪了"。缺一个**面向语言本身、可独立浏览**的入口：一个手工打磨的静态页，把一门语言的特性以**参考目录**的形式呈现。

本设计新增一个**手工静态站点**（每门语言一页），并新增一条 `track catalog-check` 命令，让手写的覆盖标记与实际课程状态保持一致。

一句话：**每门语言一个手写 HTML 特性目录页（概述 + 目录 + 学习路径），覆盖标记手工维护、由 `track catalog-check` 校验。**

## 2. 目标与非目标

### 目标

1. **每语言一页**：`site/<key>.html`，结构统一（概述 / 特性目录 / 学习路径）。
2. **手工打磨**：纯 HTML+CSS，无 JS、无构建，设计完全可控，`file://` 直开或 GitHub Pages 托管。
3. **特性参考目录**：按 track 分组列出该语言全部主要特性（C++ = 11 track / 58 特性），带标准徽标与一句话说明。
4. **覆盖可校验**：每条特性标 `available`（已有 lesson）/ `planned`（尚未），由 `track catalog-check` 比对实际 lesson 目录，防止页面与课程脱节。
5. **多语言可扩展**：加一门语言 = 复制模板页 + 填内容 + 入口加卡片，工具侧只复用现有发现机制。

### 非目标（本期）

- **不自动生成页面**：页面是手工编辑性产物，不走 CLI 生成路线（已明确否决；与 `progress.md` 的生成式定位互补）。
- **不注入个人学习进度**：页面只反映**课程覆盖**（available/planned）；**个人进度**仍归 `track` / `progress.md`。延续项目"静态元数据 vs 动态进度"分离原则。
- **不做其他语言**：当前仅 C++ 存在，本期只交付 C++ 页 + 多语言骨架约定。
- **不做站内搜索 / 交互**：纯静态只读。

## 3. 站点结构

```
site/
├─ index.html            # 入口：项目一句话 + 语言卡片列表（链到各语言页）
├─ assets/
│  └─ style.css          # 共享样式，所有页共用
├─ cpp.html              # C++ 特性目录页（本期完整交付）
└─ _template.html        # 新语言页骨架（注释标出可编辑区，复制即用）
```

- 纯 HTML+CSS，**无 JS、无构建步骤**。`file://` 直接打开，或丢 GitHub Pages。
- `site/` 置于仓库根，与 `languages/`、`docs/` 平级。
- 命名约定：**一门语言 = `site/<key>.html`**，`<key>` 与 `languages/<key>/` 的目录名一致（如 `cpp`）。
- 加新语言流程：复制 `_template.html` → `<key>.html` → 填三段内容 → `index.html` 加一张卡片。

## 4. 语言页内容契约

每页固定三段：

### 4.1 概述

2–4 句：语言定位、范式、主要应用域、为什么值得"复健"。配几个范式标签（C++ 示例：`系统级` / `多范式` / `静态类型` / `编译型`）。

### 4.2 特性目录

按 track 分组（C++ = 11 track）。每条特性含：

- 中文标题
- 标准徽标：`cpp98` / `cpp11` / `cpp14` / `cpp17` / `cpp20` / `cpp23` / `n/a`
- 一句话说明
- **覆盖标记**（机器可读，二态）：`available`（已有 lesson 目录）/ `planned`（roadmap 上、尚未建）
- 顶部汇总：课程覆盖 `N / 58`，每 track 小计 `n/m`

### 4.3 学习路径

按依赖渐进的推荐顺序，分阶段（呼应 `roadmap.md`：hello → types → control-flow → …）。可分组为"阶段一 打基础 / 阶段二 ……"。

### 4.4 HTML 数据契约（供 catalog-check 解析）

每个特性条目必须带 `data-feature="<id>"` 与 `data-status="<available|planned>"`：

```html
<li data-feature="cpp/basics/hello" data-status="available">
  <span class="badge" data-std="cpp98">cpp98</span>
  Hello, World 与 main
  <p class="desc">程序入口、main 签名、标准流。</p>
</li>
```

- `data-feature` 的值 = 该特性的全局唯一 id（与 `meta.toml` 的 `id`、`roadmap.md` 的 id 一致，形如 `cpp/basics/hello`）。
- **二态而非三态**：一门特性要么有 lesson 目录（`available`），要么没有（`planned`）。这是能从仓库**确定计算**的最小集合，校验才有意义。作者写作进度的中间态（"写了一半"）不进机器契约——视觉呈现可自由丰富，但 `data-status` 只认这两个值。

## 5. `track catalog-check` 命令

目的：让手写的覆盖标记与实际课程状态保持一致；可作为 CI 门禁。

| 项 | 说明 |
|---|---|
| 用法 | `track catalog-check [--lang cpp]`；默认检查**所有**语言，`--lang` 限定一种 |
| 输入 | 每语言 `site/<key>.html` |
| 解析 | stdlib `html.parser` 提取所有带 `data-feature` 的元素及其 `data-status`（**零新依赖**，不引入 BeautifulSoup） |
| 实际状态 | 复用 `discover_languages`：某 id 存在 lesson 目录 = `available`，否则 = `planned` |
| 比对规则 | 见下 |
| 退出码 | 任何不一致 → `1`（可进 CI）；全干净 → `0` |

**比对规则：**

1. **正向**：页面里每个 `data-feature`：
   - `data-status="available"` ⇔ 该 id **有** lesson 目录；若实际无 → 告警"页面标 available 但无 lesson"。
   - `data-status="planned"` ⇔ 该 id **无** lesson 目录；若实际有 → 告警"页面标 planned 但已有 lesson"。
   - `data-status` ∉ `{available, planned}` → 告警"非法状态值"。
2. **重复**：页面内同一 `data-feature` id 出现多次 → 告警"重复特性条目"。
3. **反向**：每个 lesson 目录的 id 都应出现在页面里；若有 lesson 但页面无对应 `data-feature` → 告警"lesson 存在但目录页未列"。

**实现：**

- 新模块 `tools/track/catalog.py`：`parse_catalog_page(path) -> dict[id, status]` + `check_language(lang, page_path) -> list[Issue]`。
- `__main__.py` 加 `cmd_catalog_check`，按现有子命令同构方式注册 `catalog-check` 子解析器。
- `--lang` 沿用现有 `lang_parent` 共享参数机制；不传时遍历所有语言（与 `map` 的"聚合类命令跨全部语言"约定一致）。

**边界：**

- `site/<key>.html` 不存在 → 友好报错（"未找到 X 的目录页"），不抛裸异常。
- 页面存在但无任何 `data-feature`（如刚复制的模板）→ 提示"页面无特性条目"，退出码 1。
- 解析器只关心 `data-feature` / `data-status` 属性，对标签层级、额外 class、视觉结构完全宽容。

## 6. 测试策略

- 新增 `tests/test_catalog.py`：
  - `parse_catalog_page`：样本 HTML → 期望 `{id: status}` 字典。
  - `check_language`：构造"页面与 lesson 状态一致 / 不一致 / 缺项 / 非法值 / 重复 id"等 fixture，断言告警正确。
  - 退出码：干净 → 0；有告警 → 1。
- 沿用 `tests/fixtures/repo` 套路，新增一个含 `data-feature` 的 fixture `site/` 页面。
- 现有 24 个测试保持不变（新命令是纯增量）。
- 人工验收：浏览器打开 `site/cpp.html` 与 `site/index.html`。

## 7. 视觉与前端

- 实现时遵循 `frontend-design`："不落俗套、有意图"——避免默认模板感。
- 用**真实渲染的 HTML** 迭代视觉（比 mockup 诚实）：先出 C++ 页骨架，再调配色/字体/卡片样式。
- 共享 `assets/style.css`；语义化 HTML（`<section>` / `<ul>` / 徽标用 class）；支持深浅色（`prefers-color-scheme`）。
- 中文排版：合理的行高、字号、字族栈（系统中文字体）。

## 8. 本期交付清单

1. `site/index.html` + `site/assets/style.css`
2. `site/cpp.html`（概述 + 11 track × 58 特性 + 学习路径；覆盖标记按现状：`cpp/basics/hello`、`cpp/basics/types` 为 `available`，其余 56 为 `planned`）
3. `site/_template.html`（带注释的新语言页骨架）
4. `tools/track/catalog.py` + `track catalog-check` 子命令
5. `tests/test_catalog.py`
6. README 新增「站点」小节（如何查看 / 如何加一门语言 / catalog-check 用法）
7. 提交（git commit）

## 9. 风险与取舍

- **风险：手写覆盖标记会过时。** 对策：`catalog-check` 校验 + 鼓励纳入 CI；新增/完成 lesson 时跑一次。残余风险：作者忘了加 `data-feature` 条目 → 由"反向规则"捕获告警。
- **取舍：手工站点 vs CLI 生成。** 选手工换取设计自由与编辑性内容（概述/学习路径是写给人读的）；代价是覆盖标记需维护。用校验命令把代价压到最低，不退回生成式。
- **取舍：二态覆盖标记。** 放弃"作者写作进度"中间态，换取可确定计算与可靠校验。视觉上仍可自由表达。
- **风险：HTML 解析用 stdlib `html.parser`。** 它对畸形 HTML 宽容但够用（只取两个属性）；不引入第三方依赖，与项目"零依赖 CLI"一致。

## 10. 未来扩展（非本期）

- 更多语言的目录页（Python / Rust / Go……按 §3 流程新增）。
- GitHub Pages 部署配置（`site/` 为发布源）。
- 页面内嵌由 `track` 生成的进度微数据（若将来想合并"课程覆盖"与"个人进度"）。
- `catalog-check` 增加 `--strict`：连"页面有但 roadmap 没规划的特性"也告警。

---

## 决策记录（来自头脑风暴）

1. 页面定位：**特性参考目录**（vs 语言展示/落地页、vs 课程导览/进度看板）。
2. 生产方式：**手工静态站点**（vs `track` CLI 生成、vs 混合）。
3. 页面内容：**概述 + 特性目录 + 学习路径**（最全三段）。
4. 覆盖标记：**二态 `available` / `planned`**，手工填、机器校验。
5. 一致性保障：**本期就做 `track catalog-check` 命令**（vs 延后）。
6. 站点位置：仓库根 `site/`。

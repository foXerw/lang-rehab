# 每语言特性目录静态页 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 为每门语言交付一个手写 HTML 特性目录页（概述 + 特性目录 + 学习路径），并新增 `track catalog-check` 命令校验页面覆盖标记与实际课程一致；本期完成 C++ 页 + 多语言骨架。

**Architecture:** 站点是纯 HTML/CSS 的手工产物（`site/<key>.html` + 共享 `site/assets/style.css`），无 JS、无构建。覆盖标记用二态 `data-status="available|planned"` 写在每条特性的 `data-feature` 元素上。新增 stdlib-only 的 `tools/track/catalog.py` 用 `html.parser` 解析页面、与 `discover_languages` 结果比对；`track catalog-check` 子命令汇报不一致并以退出码 1 失败（可进 CI）。

**Tech Stack:** Python 3.11+ 标准库（`html.parser`，零新依赖）；纯 HTML + CSS（系统字体栈、`prefers-color-scheme` 深浅色）。

## Global Constraints

- **CLI 零第三方依赖**：只用 Python 标准库；HTML 解析用内置 `html.parser`，不引入 BeautifulSoup。
- **页面纯静态**：无 JS、无构建步骤；所有页共享 `site/assets/style.css`。
- **`data-status` 取值集合**：仅 `available` | `planned`（其他值视为非法）。
- **本期覆盖标记事实**：`cpp/basics/hello`、`cpp/basics/types` 为 `available`（已有 lesson 目录）；其余 56 条为 `planned`。
- **站点位置与命名**：仓库根 `site/`；一门语言 = `site/<key>.html`，`<key>` 与 `languages/<key>/` 目录名一致。
- **lesson id 格式**：`<lang>/<track>/<topic>`（如 `cpp/basics/hello`），与 `meta.toml` 的 `id`、`docs/roadmap.md` 一致。
- **测试基线**：现有 24 个测试保持绿；新功能纯增量。每个 Task 末尾单独提交（约定式 commit message）。
- **运行命令**：测试用 `python -m pytest`；CLI 用 `python -m track ...`（PATH 无关）。

---

## File Structure

| 文件 | 责任 | 任务 |
|---|---|---|
| `tools/track/catalog.py` | 解析目录页 + 比对课程状态（`parse_catalog_page`、`Issue`、`check_language`） | Task 1, 2 |
| `tools/track/__main__.py` | 注册并实现 `catalog-check` 子命令 | Task 3 |
| `tests/test_catalog.py` | `parse_catalog_page` / `check_language` 单元测试 | Task 1, 2 |
| `tests/test_cli.py` | `catalog-check` CLI 集成测试（追加） | Task 3 |
| `tests/fixtures/repo/site/fake.html` | fake 语言的目录页 fixture（与现有 fake lesson 一致） | Task 3 |
| `site/assets/style.css` | 全站共享样式 | Task 4 |
| `site/cpp.html` | C++ 特性目录页（概述 + 11 track×58 特性 + 学习路径） | Task 4 |
| `site/index.html` | 入口页：项目简介 + 语言卡片列表 | Task 5 |
| `site/_template.html` | 新语言页骨架（带注释，复制即用） | Task 5 |
| `README.md` | 追加「站点」小节 | Task 6 |

---

## Task 1: `parse_catalog_page` — 解析目录页特性条目

**Files:**
- Create: `tools/track/catalog.py`
- Test: `tests/test_catalog.py`

**Interfaces:**
- Produces: `parse_catalog_page(path: Path) -> list[tuple[str, str]]` — 按文档顺序返回 `(feature_id, status)` 列表；`status` 为 `data-status` 原值（无该属性则空串）；无任何条目时返回空列表。只识别带 `data-feature` 属性的元素的开始标签，对标签名/嵌套层级/额外 class 完全宽容。

- [ ] **Step 1: Write the failing test**

Create `tests/test_catalog.py`:

```python
from track.catalog import parse_catalog_page


def test_parse_collects_features_in_order(tmp_path):
    page = tmp_path / "x.html"
    page.write_text(
        "<ul>"
        '<li data-feature="a/one" data-status="available">1</li>'
        '<div><span data-feature="a/two" data-status="planned">2</span></div>'
        '<li data-feature="a/three">3</li>'          # 缺 data-status
        "</ul>",
        encoding="utf-8",
    )
    assert parse_catalog_page(page) == [
        ("a/one", "available"),
        ("a/two", "planned"),
        ("a/three", ""),
    ]


def test_parse_no_features_returns_empty(tmp_path):
    page = tmp_path / "x.html"
    page.write_text("<html><body><h1>no features</h1></body></html>", encoding="utf-8")
    assert parse_catalog_page(page) == []
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_catalog.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'track.catalog'`

- [ ] **Step 3: Write minimal implementation**

Create `tools/track/catalog.py`:

```python
"""Catalog-page parsing and consistency checking."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path


class _FeatureParser(HTMLParser):
    """Collect (data-feature, data-status) pairs in document order."""

    def __init__(self) -> None:
        super().__init__()
        self.features: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_d = {key: (val or "") for key, val in attrs}
        if "data-feature" in attrs_d:
            self.features.append((attrs_d["data-feature"], attrs_d.get("data-status", "")))


def parse_catalog_page(path: Path) -> list[tuple[str, str]]:
    """Parse an HTML catalog page; return [(feature_id, status), ...] in document order."""
    parser = _FeatureParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.features
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_catalog.py -v`
Expected: PASS (2 tests)

- [ ] **Step 5: Commit**

```bash
git add tools/track/catalog.py tests/test_catalog.py
git commit -m "feat(tool): parse data-feature entries from catalog pages"
```

---

## Task 2: `check_language` + `Issue` — 比对页面与课程状态

**Files:**
- Modify: `tools/track/catalog.py`
- Test: `tests/test_catalog.py`

**Interfaces:**
- Consumes: `track.model.Language`（含 `.lessons`，每个 lesson 有 `.id`）；Task 1 的 `parse_catalog_page`。
- Produces:
  - `@dataclass Issue`：字段 `kind: str`（`no_page` | `no_features` | `duplicate` | `bad_status` | `missing_lesson` | `unexpected_lesson` | `unlisted_lesson`）、`feature: str | None`、`message: str`。
  - `check_language(lang: Language, page_path: Path) -> list[Issue]`。规则：
    1. 页面文件不存在 → `[Issue("no_page", None, "<Name> 目录页未找到：<filename>")]`。
    2. 无任何 `data-feature` → `[Issue("no_features", None, "<Name> 目录页无任何 data-feature 条目")]`。
    3. 同一 id 重复 → 每个重复一条 `duplicate`（首出现的 status 用于后续比对）。
    4. `data-status` ∉ `{available, planned}` → `bad_status`，且跳过该条的可得性比对。
    5. `available` 但该 id 无 lesson → `missing_lesson`；`planned` 但该 id 有 lesson → `unexpected_lesson`。
    6. 反向：某 lesson id 不在页面 → `unlisted_lesson`。
    7. 完全一致 → 空列表。

- [ ] **Step 1: Write the failing tests**

Append to `tests/test_catalog.py`:

```python
from track.catalog import Issue, check_language
from track.model import Language, Lesson


def _lang(lesson_ids):
    lessons = [
        Lesson(id=i, title=i, track="t", order=0, prerequisites=[], introduced="",
               objective="", tags=[], dir=i, lang="fake", path=None)
        for i in lesson_ids
    ]
    return Language(key="fake", name="Fake", config={}, root=None, lessons=lessons)


def _page(tmp_path, body):
    p = tmp_path / "fake.html"
    p.write_text(f"<ul>{body}</ul>", encoding="utf-8")
    return p


def test_check_consistent_returns_empty(tmp_path):
    lang = _lang(["a/one", "a/two"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/two" data-status="available">2</li>'
        '<li data-feature="a/three" data-status="planned">3</li>')
    assert check_language(lang, page) == []


def test_check_available_but_no_lesson(tmp_path):
    lang = _lang(["a/one"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/two" data-status="available">2</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "missing_lesson" and i.feature == "a/two" for i in issues)


def test_check_planned_but_has_lesson(tmp_path):
    lang = _lang(["a/one", "a/two"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/two" data-status="planned">2</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "unexpected_lesson" and i.feature == "a/two" for i in issues)


def test_check_bad_status(tmp_path):
    lang = _lang(["a/one"])
    page = _page(tmp_path, '<li data-feature="a/one" data-status="done">1</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "bad_status" and i.feature == "a/one" for i in issues)


def test_check_duplicate(tmp_path):
    lang = _lang(["a/one"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/one" data-status="available">1</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "duplicate" and i.feature == "a/one" for i in issues)


def test_check_lesson_not_listed(tmp_path):
    lang = _lang(["a/one", "a/two"])
    page = _page(tmp_path, '<li data-feature="a/one" data-status="available">1</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "unlisted_lesson" and i.feature == "a/two" for i in issues)


def test_check_no_page(tmp_path):
    lang = _lang(["a/one"])
    issues = check_language(lang, tmp_path / "missing.html")
    assert issues and issues[0].kind == "no_page"


def test_check_no_features(tmp_path):
    lang = _lang(["a/one"])
    page = tmp_path / "fake.html"
    page.write_text("<html><body><h1>none</h1></body></html>", encoding="utf-8")
    issues = check_language(lang, page)
    assert issues and issues[0].kind == "no_features"
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `python -m pytest tests/test_catalog.py -v`
Expected: FAIL — `ImportError: cannot import name 'Issue' / 'check_language'`

- [ ] **Step 3: Write minimal implementation**

Append to `tools/track/catalog.py`:

```python
from dataclasses import dataclass

from track.model import Language

_ALLOWED_STATUS = {"available", "planned"}


@dataclass
class Issue:
    kind: str            # no_page|no_features|duplicate|bad_status|missing_lesson|unexpected_lesson|unlisted_lesson
    feature: str | None
    message: str


def check_language(lang: Language, page_path: Path) -> list[Issue]:
    """Compare a hand-authored catalog page against the language's real lessons."""
    if not page_path.is_file():
        return [Issue("no_page", None, f"{lang.name} 目录页未找到：{page_path.name}")]

    raw = parse_catalog_page(page_path)
    if not raw:
        return [Issue("no_features", None, f"{lang.name} 目录页无任何 data-feature 条目")]

    issues: list[Issue] = []
    page_status: dict[str, str] = {}
    for fid, status in raw:
        if fid in page_status:
            issues.append(Issue("duplicate", fid, f"重复特性条目：{fid}"))
        else:
            page_status[fid] = status

    lesson_ids = {lesson.id for lesson in lang.lessons}

    for fid, status in page_status.items():
        if status not in _ALLOWED_STATUS:
            issues.append(Issue("bad_status", fid, f"{fid}：非法状态 {status!r}（应为 available/planned）"))
            continue
        has_lesson = fid in lesson_ids
        if status == "available" and not has_lesson:
            issues.append(Issue("missing_lesson", fid, f"{fid}：页面标 available 但无对应 lesson"))
        elif status == "planned" and has_lesson:
            issues.append(Issue("unexpected_lesson", fid, f"{fid}：页面标 planned 但已有 lesson"))

    for lid in sorted(lesson_ids):
        if lid not in page_status:
            issues.append(Issue("unlisted_lesson", lid, f"{lid}：lesson 存在但目录页未列出"))

    return issues
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `python -m pytest tests/test_catalog.py -v`
Expected: PASS (全部，含 Task 1 的 2 个 + 本 Task 的 8 个)

- [ ] **Step 5: Commit**

```bash
git add tools/track/catalog.py tests/test_catalog.py
git commit -m "feat(tool): check catalog page coverage vs lessons"
```

---

## Task 3: `track catalog-check` CLI 子命令

**Files:**
- Modify: `tools/track/__main__.py`
- Create: `tests/fixtures/repo/site/fake.html`
- Test: `tests/test_cli.py`（追加）

**Interfaces:**
- Consumes: Task 2 的 `check_language`；现有 `_resolve`、`find_repo_root`、`main` 框架。
- Produces: CLI 行为 —
  - `track catalog-check [--lang <key>]`：不传 `--lang` 时检查**所有**语言；传时只查该语言（未知 key 报错，沿用 `_resolve` 的错误信息）。
  - 每语言读 `site/<key>.html`，逐一汇报；有问题打印 `✗ <message>`，无问题打印 `<Name>: ✓ 目录页与课程一致`。
  - 退出码：任一语言有问题 → `1`；全干净 → `0`。

- [ ] **Step 1: Create the fixture page**

Create `tests/fixtures/repo/site/fake.html`（与 fake 语言的两个 lesson 一致，均 `available`）:

```html
<!DOCTYPE html>
<html lang="zh"><meta charset="utf-8"><title>Fake — lang-rehab</title>
<ul>
  <li data-feature="fake/alpha/one" data-status="available">Lesson One</li>
  <li data-feature="fake/alpha/two" data-status="available">Lesson Two</li>
</ul>
```

- [ ] **Step 2: Write the failing tests**

Append to `tests/test_cli.py`:

```python
def test_catalog_check_clean(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["catalog-check", "--lang", "fake"])
    assert rc == 0
    assert "一致" in capsys.readouterr().out


def test_catalog_check_all_langs_default(fixtures_repo, monkeypatch, capsys):
    # fixture repo only has the fake language → default (no --lang) checks it
    monkeypatch.chdir(fixtures_repo)
    rc = main(["catalog-check"])
    assert rc == 0


def test_catalog_check_detects_mismatch(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    (repo / "site" / "fake.html").write_text(
        "<ul>"
        '<li data-feature="fake/alpha/one" data-status="available">one</li>'
        '<li data-feature="fake/alpha/two" data-status="available">two</li>'
        '<li data-feature="fake/alpha/three" data-status="available">three</li>'
        "</ul>",
        encoding="utf-8",
    )
    monkeypatch.chdir(repo)
    rc = main(["catalog-check", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 1
    assert "fake/alpha/three" in out      # available 但无 lesson


def test_catalog_check_missing_page(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    (repo / "site" / "fake.html").unlink()
    monkeypatch.chdir(repo)
    rc = main(["catalog-check", "--lang", "fake"])
    assert rc == 1
    assert "未找到" in capsys.readouterr().out
```

- [ ] **Step 3: Run tests to verify they fail**

Run: `python -m pytest tests/test_cli.py -v`
Expected: FAIL — `catalog-check` 子命令未知（argparse 报 invalid choice）。

- [ ] **Step 4: Implement the command**

In `tools/track/__main__.py`:

4a. 更新 import（在现有 `from track.report import ...` 附近加）：

```python
from track.catalog import check_language
```

4b. 新增命令函数（放在 `cmd_map` 之后）：

```python
def cmd_catalog_check(root: Path, langs: list[Language]) -> int:
    total = 0
    for lang in langs:
        page = root / "site" / f"{lang.key}.html"
        issues = check_language(lang, page)
        if issues:
            total += len(issues)
            print(f"{lang.name} ({page.name}):")
            for iss in issues:
                print(f"  ✗ {iss.message}")
        else:
            print(f"{lang.name}: ✓ 目录页与课程一致")
    return 1 if total else 0
```

4c. 注册子解析器（在 `sub.add_parser("map", ...)` 那一行之后）：

```python
    sub.add_parser("catalog-check", parents=[lang_parent],
                   help="check site/<lang>.html coverage marks against lessons")
```

4d. 在 `main()` 派发处，紧跟 `if args.command == "map":` 块之后插入：

```python
    if args.command == "catalog-check":
        selected = langs if args.lang is None else [_resolve(langs, args.lang)]
        return cmd_catalog_check(root, selected)
```

- [ ] **Step 5: Run tests to verify they pass**

Run: `python -m pytest tests/test_cli.py tests/test_catalog.py -v`
Expected: PASS（含新增 4 个 CLI 测试）。

- [ ] **Step 6: Run full suite to confirm no regressions**

Run: `python -m pytest -q`
Expected: PASS（原 24 + 新增 ≈ 14，全绿）。

- [ ] **Step 7: Commit**

```bash
git add tools/track/__main__.py tests/test_cli.py tests/fixtures/repo/site/fake.html
git commit -m "feat(tool): add track catalog-check command"
```

---

## Task 4: `site/cpp.html` + `site/assets/style.css`（C++ 目录页 + 共享样式）

**Files:**
- Create: `site/assets/style.css`
- Create: `site/cpp.html`

**Note (内容来源):** 特性清单的**唯一权威来源是 `docs/roadmap.md`**（11 track / 58 条，含 id / 中文标题 / `[标准]` / 前置）。本任务把 roadmap 原样转写进 `site/cpp.html`，**不改 id、不改标题、不改标准**。覆盖标记按 Global Constraints：仅 `cpp/basics/hello`、`cpp/basics/types` 为 `available`，其余 56 条 `planned`。

**Interfaces / 契约:**
- 每条特性元素必须带 `data-feature="<id>"` 与 `data-status="available|planned"`，二者位于同一开始标签。
- 标准徽标用 `<span class="badge std-<std>">`（如 `std-cpp20`）；`n/a` 用 `std-na`。
- 页面引用共享样式 `<link rel="stylesheet" href="assets/style.css">`。

- [ ] **Step 1: Create the shared stylesheet**

Create `site/assets/style.css`（完整、可直接用；实现阶段可按 frontend-design 微调）:

```css
:root {
  --bg: #faf8f4;
  --fg: #1c1b19;
  --muted: #6b665e;
  --accent: #b8400f;          /* 赤陶，避开默认蓝 */
  --rule: #e2ddd2;
  --card: #ffffff;
  --available: #2f7d3a;
  --planned: #b08d57;
  --maxw: 880px;
  font-family: system-ui, "Segoe UI", "PingFang SC", "Microsoft YaHei", "Hiragino Sans GB", sans-serif;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #15171a;
    --fg: #e9e6e0;
    --muted: #9a948a;
    --rule: #2a2e33;
    --card: #1d2024;
    --available: #6ec06f;
    --planned: #c79a5a;
  }
}
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--fg); line-height: 1.65; }
.wrap { max-width: var(--maxw); margin: 0 auto; padding: 2.5rem 1.25rem 5rem; }
nav.top { border-bottom: 1px solid var(--rule); }
nav.top .wrap { display: flex; justify-content: space-between; align-items: baseline; padding-top: 1rem; padding-bottom: 1rem; }
nav.top a { color: var(--accent); text-decoration: none; }
h1 { font-size: 2.1rem; margin: 0.4rem 0; }
h2 { font-size: 1.3rem; margin: 2.5rem 0 0.75rem; border-bottom: 2px solid var(--accent); display: inline-block; padding-right: .5rem; }
h3 { font-size: 1.05rem; margin: 1.6rem 0 0.5rem; color: var(--muted); display: flex; justify-content: space-between; font-weight: 600; }
p.lead { color: var(--muted); font-size: 1.05rem; }
.tags { display: flex; gap: .5rem; flex-wrap: wrap; margin: .5rem 0 0; }
.tags span { font-size: .78rem; border: 1px solid var(--rule); border-radius: 999px; padding: .15rem .7rem; color: var(--muted); }
.totals { font-size: .9rem; color: var(--muted); }

ul.features { list-style: none; padding: 0; margin: 0; }
ul.features > li {
  display: grid; grid-template-columns: 1fr auto; align-items: center;
  gap: .75rem; padding: .5rem 0; border-bottom: 1px dashed var(--rule);
}
ul.features .desc { color: var(--muted); font-size: .92rem; margin: .1rem 0 0; }
.badge { font-size: .72rem; font-weight: 600; border-radius: 4px; padding: .1rem .45rem; margin-right: .5rem; color: #fff; }
.std-cpp98 { background: #6b7280; }
.std-cpp11 { background: #2563eb; }
.std-cpp14 { background: #0891b2; }
.std-cpp17 { background: #7c3aed; }
.std-cpp20 { background: #b8400f; }
.std-cpp23 { background: #be185d; }
.std-na { background: #6b7280; }
.status { font-size: .78rem; font-weight: 600; white-space: nowrap; }
.status.available { color: var(--available); }
.status.planned { color: var(--planned); }
footer { margin-top: 3rem; color: var(--muted); font-size: .82rem; }
a { color: var(--accent); }
```

- [ ] **Step 2: Create the C++ page skeleton + Track 1 (exemplar)**

Create `site/cpp.html`. 头部、概述、学习路径完整给出；特性目录中 **Track 1 完整给出**作为转写范本，**Track 2–11 按相同模式从 `docs/roadmap.md` 转写**（见 Step 3 规则）。

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>C++ · lang-rehab 特性目录</title>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
<nav class="top"><div class="wrap">
  <strong>lang-rehab · C++</strong>
  <a href="index.html">← 所有语言</a>
</div></nav>

<main class="wrap">
  <h1>C++</h1>
  <p class="lead">
    C++ 是一门系统级、多范式、静态类型的编译型语言，兼顾极致运行时性能与零开销抽象。
    自 C++11 起持续演进（14/17/20/23），现代 C++ 已与“带类的 C”判若两语——
    复健的重点，是把这套现代心智模型重新接回来。
  </p>
  <div class="tags">
    <span>系统级</span><span>多范式</span><span>静态类型</span><span>编译型</span><span>零开销抽象</span>
  </div>

  <h2>特性目录 <span class="totals">课程覆盖 2 / 58</span></h2>

  <section>
    <h3>Track 1 · 基础 <span>2/6</span></h3>
    <ul class="features">
      <li>
        <div>
          <span class="badge std-cpp98">cpp98</span>Hello, World 与 main
          <p class="desc">程序入口、main 签名、标准流。</p>
        </div>
        <span class="status available" data-feature="cpp/basics/hello" data-status="available">✓ available</span>
      </li>
      <li>
        <div>
          <span class="badge std-cpp11">cpp11</span>基本类型与 auto
          <p class="desc">内置类型、auto 类型推导。</p>
        </div>
        <span class="status available" data-feature="cpp/basics/types" data-status="available">✓ available</span>
      </li>
      <li>
        <div>
          <span class="badge std-cpp11">cpp11</span>控制流 if/for/while/range-for
          <p class="desc">分支、循环、range-for。</p>
        </div>
        <span class="status planned" data-feature="cpp/basics/control-flow" data-status="planned">○ planned</span>
      </li>
      <li>
        <div>
          <span class="badge std-cpp98">cpp98</span>函数、参数传递、默认参数
          <p class="desc">函数定义、值/引用传递、默认实参。</p>
        </div>
        <span class="status planned" data-feature="cpp/basics/functions" data-status="planned">○ planned</span>
      </li>
      <li>
        <div>
          <span class="badge std-cpp98">cpp98</span>作用域与生命周期
          <p class="desc">块作用域、对象生命周期。</p>
        </div>
        <span class="status planned" data-feature="cpp/basics/scope-lifetime" data-status="planned">○ planned</span>
      </li>
      <li>
        <div>
          <span class="badge std-cpp98">cpp98</span>运算符与表达式
          <p class="desc">算术/关系/逻辑运算符、表达式求值。</p>
        </div>
        <span class="status planned" data-feature="cpp/basics/arith-operators" data-status="planned">○ planned</span>
      </li>
    </ul>
  </section>

  <!-- ↓ Track 2–11：按 Step 3 规则从 docs/roadmap.md 转写 -->

  <h2>建议学习路径</h2>
  <p class="lead">按依赖渐进分阶段；每阶段尽量做完再进入下一阶段。</p>
  <ol>
    <li><strong>打基础</strong>：hello → types → control-flow → arith-operators → functions → scope-lifetime</li>
    <li><strong>内存与复合类型</strong>：pointers → references → const → new-delete → string-view → struct → enum → class-basics</li>
    <li><strong>函数进阶与 OOP</strong>：overloading → function-pointers → lambda → encapsulation → inheritance → polymorphism → rtti → multiple-inheritance</li>
    <li><strong>资源与移动语义</strong>：raii → move → perfect-forwarding → smart-pointers → exceptions → rule-of-5</li>
    <li><strong>模板</strong>：function-templates → class-templates → specialization → variadic → ctad → concepts</li>
    <li><strong>标准库与并发</strong>：containers → iterators → algorithms → ranges → optional-variant → string-regex → thread → mutex → async-future → atomics → coroutines</li>
    <li><strong>现代精选与进阶</strong>：constexpr → spaceship → modules → rewrite → cpp23 → type-deduction → sfinae → type-traits → ub → toolchain → compilation-model</li>
  </ol>

  <footer>覆盖标记手工维护；用 <code>python -m track catalog-check --lang cpp</code> 校验一致性。</footer>
</main>
</body>
</html>
```

- [ ] **Step 3: Transcribe Track 2–11 from `docs/roadmap.md`**

对 `docs/roadmap.md` 中 Track 2 到 Track 11 的**每一条**，在 `<!-- ↓ Track 2–11 ... -->` 注释处插入一个 `<section>`，结构严格照 Step 2 的 Track 1：

```html
  <section>
    <h3>Track N · &lt;track 名&gt; <span>&lt;available 数&gt;/&lt;总数&gt;</span></h3>
    <ul class="features">
      <li>
        <div>
          <span class="badge std-<std>">&lt;std&gt;</span>&lt;中文标题&gt;
          <p class="desc">&lt;一句话说明&gt;</p>
        </div>
        <span class="status planned" data-feature="&lt;id&gt;" data-status="planned">○ planned</span>
      </li>
      ...
    </ul>
  </section>
```

转写规则（逐条严格对应）：
- `<id>` = roadmap 该行反引号里的 id（如 `cpp/memory/pointers`）。
- `<std>` = roadmap 该行 `[cpp98]` / `[cpp11]` / `[cpp14]` / `[cpp17]` / `[cpp20]` / `[cpp23]` / `[n/a]`，去掉方括号；`class` 用 `std-<std>`（`n/a` → `std-na`）。注意 `[cpp14/20]` 这类取**首个**（`cpp14`）。
- `<中文标题>` = roadmap 该行 `—` 之后的中文标题（去掉末尾的 `[标准]` 与 `← 前置 ...`）。
- `<track 名>` 与 track 编号 = roadmap 的 `## Track N · <名>`。
- `<span>m/n</span>` 小计：`m` = 该 track 内 `available` 条数（本期仅 Track 1 有 2 条；其余 track 全为 0），`n` = roadmap 该 track 标题里的节数。
- `data-status` 与显示 class：仅 `cpp/basics/hello`、`cpp/basics/types` 用 `available`（已在 Track 1 给出），其余**全部** `planned`。
- `<一句话说明>`：据标题写一句简短说明（同 Track 1 的风格）。

11 条 track 的标题与节数（来自 roadmap，供核对）：T1 基础 6 / T2 指针·引用·内存 5 / T3 复合类型 4 / T4 函数进阶 4 / T5 面向对象 5 / T6 资源与移动语义 6 / T7 模板 6 / T8 标准库 6 / T9 并发 5 / T10 现代 C++ 精选 5 / T11 进阶与工程 6 = 58。

- [ ] **Step 4: Verify coverage marks are consistent**

Run: `python -m track catalog-check --lang cpp`
Expected: exit 0，输出 `C++: ✓ 目录页与课程一致`。若 exit 1，按告警修正 `data-feature`/`data-status`（常见：id 拼写与 roadmap 不符；漏列了 hello/types；误把 planned 标成 available）。

- [ ] **Step 5: Visual spot-check**

Open `site/cpp.html` in a browser（或在终端确认文件存在且结构良好）。确认：深浅色切换、徽标着色、Track 分组、学习路径渲染正常。

- [ ] **Step 6: Commit**

```bash
git add site/assets/style.css site/cpp.html
git commit -m "feat(site): C++ feature catalog page + shared style"
```

---

## Task 5: `site/index.html` + `site/_template.html`（入口页 + 新语言模板）

**Files:**
- Create: `site/index.html`
- Create: `site/_template.html`

- [ ] **Step 1: Create the index page**

Create `site/index.html`:

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>lang-rehab · 特性目录</title>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
<main class="wrap">
  <h1>lang-rehab</h1>
  <p class="lead">渐进式重学一门编程语言的所有特性。选一门语言，查看它的特性目录与学习路径。</p>

  <h2>语言</h2>
  <ul class="features">
    <li>
      <div>
        <span class="badge std-cpp20">C++</span>系统级 / 多范式 / 静态类型
        <p class="desc">11 条 track，58 个特性，自 C++98 至 C++23。</p>
      </div>
      <a href="cpp.html">查看目录 →</a>
    </li>
  </ul>

  <footer>每门语言一个手写特性目录页；用 <code>track catalog-check</code> 校验覆盖标记。</footer>
</main>
</body>
</html>
```

- [ ] **Step 2: Create the template page**

Create `site/_template.html`（复制为 `<key>.html` 后替换 `LANG_KEY`/`LANG_NAME` 等，并照 Task 4 模式填特性目录）:

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>LANG_NAME · lang-rehab 特性目录</title>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
<nav class="top"><div class="wrap">
  <strong>lang-rehab · LANG_NAME</strong>
  <a href="index.html">← 所有语言</a>
</div></nav>

<main class="wrap">
  <h1>LANG_NAME</h1>
  <p class="lead"><!-- 2–4 句语言概述：定位、范式、为什么值得复健。 --></p>
  <div class="tags"><!-- <span>范式标签</span> --></div>

  <h2>特性目录 <span class="totals">课程覆盖 N / M</span></h2>
  <!--
    每个 track 一个 <section>；每条特性用：
      <span class="status planned" data-feature="LANG_KEY/track/topic" data-status="planned">○ planned</span>
    有 lesson 目录的改 available。新增后跑：python -m track catalog-check --lang LANG_KEY
  -->
  <section>
    <h3>Track 1 · … <span>0/n</span></h3>
    <ul class="features">
      <li>
        <div><span class="badge std-…">…</span>特性标题<p class="desc">一句话说明。</p></div>
        <span class="status planned" data-feature="LANG_KEY/…/…" data-status="planned">○ planned</span>
      </li>
    </ul>
  </section>

  <h2>建议学习路径</h2>
  <ol><li><!-- 阶段顺序 --></li></ol>

  <footer>覆盖标记手工维护；用 <code>python -m track catalog-check --lang LANG_KEY</code> 校验。</footer>
</main>
</body>
</html>
```

- [ ] **Step 3: Verify links resolve & re-run catalog-check**

- 确认 `index.html` 里的 `cpp.html` 链接目标存在（Task 4 已建）。
- Run: `python -m track catalog-check --lang cpp`
- Expected: exit 0（index/template 不影响校验；仅确认未引入回归）。

- [ ] **Step 4: Commit**

```bash
git add site/index.html site/_template.html
git commit -m "feat(site): language index page + new-language template"
```

---

## Task 6: README「站点」小节 + 收尾

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Add the site section**

在 `README.md` 的「## 多语言」小节**之前**插入：

```markdown
## 站点

每门语言一个**手写的静态特性目录页**（概述 + 特性目录 + 学习路径），位于 `site/`：

- `site/index.html` — 语言入口。
- `site/<key>.html` — 各语言目录页（当前 `cpp.html`）。
- 直接浏览器打开，或托管到 GitHub Pages。

每条特性标 `available`（已有课程）/ `planned`（计划中）。这些标记手工维护，用一条命令校验与实际课程一致：

```bash
python -m track catalog-check [--lang cpp]   # 不一致时退出码 1，可进 CI
```

新增一门语言的目录页：复制 `site/_template.html` → `site/<key>.html`，照其中注释填内容，再在 `site/index.html` 加一张卡片。
```

- [ ] **Step 2: Full verification**

Run: `python -m pytest -q`
Expected: 全绿（原 24 + 新增 catalog 测试）。

Run: `python -m track catalog-check`
Expected: `C++: ✓ 目录页与课程一致`，退出码 0。

- [ ] **Step 3: Commit**

```bash
git add README.md
git commit -m "docs: site section + catalog-check usage in README"
```

---

## Self-Review（写完后已自查）

- **Spec 覆盖**：§3 站点结构 → Task 4/5；§4 页面契约 → Task 4；§5 catalog-check 全部规则（no_page/no_features/duplicate/bad_status/missing_lesson/unexpected_lesson/unlisted_lesson）→ Task 2 + Task 3 测试；§6 测试 → Task 1/2/3；§8 交付清单逐项 → Task 1–6。无遗漏。
- **占位符**：内容任务的"数据"指向权威源 `docs/roadmap.md` + 显式转写规则 + 完整范本（Track 1），非空泛 TODO。
- **类型/命名一致性**：`parse_catalog_page` / `Issue` / `check_language` / `cmd_catalog_check` 在各 Task 间签名一致；`Issue.kind` 枚举值在 Task 2 定义与 Task 2 测试逐一对齐。

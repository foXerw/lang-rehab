# 每特性详情页（生成式）Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `track site` 把每个特性的 lesson README 渲染成 `site/<key>/<slug>.html` 详情页（无 README 的生成"规划中" stub）；索引页标题链接到详情页；`catalog-check` 增加 `missing_detail` 校验。

**Architecture:** 生成式。`catalog.py` 新增 `slugify` / `CatalogEntry` / `parse_catalog_index`（从手写索引页取特性清单）。`sitegen.py`（新）惰性 import `markdown`（仅站点可选依赖）渲染 README，套 `_detail_template.html` 占位符模板输出。`__main__.py` 加 `site` 子命令。`catalog.py` 加 `check_detail_pages`，`cmd_catalog_check` 合并两项检查。

**Tech Stack:** Python 3.11+ 标准库 + `markdown`（仅 `[site]` extra）；HTML/CSS。

## Global Constraints

- **核心 `track` CLI 零第三方依赖**：只有 `sitegen.py` 惰性 import `markdown`；`model/graph/runner/report/catalog/__main__`（site 子命令除外）永不 import 它。
- **markdown 为可选依赖**：`pyproject.toml` `[project.optional-dependencies] site = ["markdown"]`；未装时 `track site` 报错 `pip install -e ".[site]"`。
- **索引页继续手写**：`site/<key>.html` 不改生成式，只把每个 `<h4>` 标题包成链接。
- **slug 规则**：`slugify(feature_id, lang_key)` = 去掉 `<lang_key>/` 前缀后 `/`→`-`（`cpp/basics/hello`→`basics-hello`）。
- **详情页路径**：`site/<key>/<slug>.html`；模板内相对路径 `../assets/style.css`、`../<key>.html`。
- **生成页入 git**：`site/cpp/*.html` 提交（同 `progress.md`）。
- **覆盖事实**：`cpp/basics/hello`、`cpp/basics/types` 有 README（深度页），其余 56 为 stub。
- **运行命令**：测试 `python -m pytest`；CLI `python -m track ...`。每个 Task 末尾单独提交。

---

## File Structure

| 文件 | 责任 | 任务 |
|---|---|---|
| `tools/track/catalog.py` | `slugify`、`CatalogEntry`、`parse_catalog_index`、`check_detail_pages` | 1, 6 |
| `tools/track/sitegen.py` | 详情页生成（渲染 README / stub + 套模板 + 写文件） | 2 |
| `tools/track/__main__.py` | `site` 子命令 + `cmd_site`；`catalog-check` 合并 detail 检查 | 3, 6 |
| `site/_detail_template.html` | 详情页外壳模板（占位符） | 2 |
| `site/assets/style.css` | 详情页正文/代码块/prose 样式 | 2 |
| `site/cpp/*.html` | 生成的 58 个详情页 | 4 |
| `site/cpp.html` | 索引页：标题加链接 | 5 |
| `tests/test_site.py` | sitegen + cmd_site + check_detail_pages 测试 | 2, 3, 6 |
| `tests/fixtures/repo/site/fake/*.html` | fake 语言详情页 fixture | 6 |
| `pyproject.toml` | `site` 可选依赖 | 2 |
| `README.md` | 站点工作流（生成命令 + 可选依赖） | 7 |

---

## Task 1: `catalog.py` — `slugify` + `CatalogEntry` + `parse_catalog_index`

**Files:**
- Modify: `tools/track/catalog.py`
- Test: `tests/test_site.py`（新建）

**Interfaces:**
- Produces:
  - `@dataclass CatalogEntry(id: str, title: str, std: str)`。
  - `slugify(feature_id: str, lang_key: str) -> str`：去 `<lang_key>/` 前缀，`/`→`-`；前缀不匹配则原样替换 `/`。
  - `parse_catalog_index(path: Path) -> list[CatalogEntry]`：按文档顺序，对每个 `data-feature` 元素产出条目；`title` = 同特性块内下一个 `<h4>` 文本；`std` = 同块内 `class` 含 `std-<X>` 的 `<X>`。无 `data-feature` 的元素忽略。

- [ ] **Step 1: Write the failing tests**

Create `tests/test_site.py`:

```python
import pytest

from track.catalog import CatalogEntry, parse_catalog_index, slugify


def test_slugify_strips_lang_prefix_and_slashes():
    assert slugify("cpp/basics/hello", "cpp") == "basics-hello"
    assert slugify("cpp/stdlib/optional-variant", "cpp") == "stdlib-optional-variant"
    assert slugify("py/std/pathlib", "py") == "std-pathlib"


def test_slugify_without_lang_prefix():
    # prefix mismatch: '/' still becomes '-'
    assert slugify("a/one", "fake") == "a-one"


def test_parse_catalog_index_collects_id_title_std(tmp_path):
    p = tmp_path / "cpp.html"
    p.write_text(
        '<ul class="features">'
        '<li data-feature="cpp/basics/hello" data-status="available">'
        '<div class="feat-head"><span class="badge std-cpp98">cpp98</span>'
        "<h4>Hello, World</h4></div>"
        '<p class="intro">intro</p></li>'
        '<li data-feature="cpp/basics/types" data-status="available">'
        '<div class="feat-head"><span class="badge std-cpp11">cpp11</span>'
        "<h4>类型与 auto</h4></div>"
        '<p class="intro">intro</p></li>'
        "</ul>",
        encoding="utf-8",
    )
    assert parse_catalog_index(p) == [
        CatalogEntry(id="cpp/basics/hello", title="Hello, World", std="cpp98"),
        CatalogEntry(id="cpp/basics/types", title="类型与 auto", std="cpp11"),
    ]


def test_parse_catalog_index_ignores_non_feature_elements(tmp_path):
    p = tmp_path / "x.html"
    p.write_text("<h1>C++</h1><p>概述</p>", encoding="utf-8")
    assert parse_catalog_index(p) == []
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_site.py -v`
Expected: FAIL — `ImportError: cannot import name 'CatalogEntry' / 'slugify' / 'parse_catalog_index'`.

- [ ] **Step 3: Write minimal implementation**

Append to `tools/track/catalog.py`（在 `parse_catalog_page` 之后、`_ALLOWED_STATUS` 之前插入）:

```python
def slugify(feature_id: str, lang_key: str) -> str:
    """Detail-page slug: drop the <lang_key>/ prefix (if present), then '/'->'-'."""
    prefix = f"{lang_key}/"
    rest = feature_id[len(prefix):] if feature_id.startswith(prefix) else feature_id
    return rest.replace("/", "-")


@dataclass
class CatalogEntry:
    id: str
    title: str
    std: str


class _IndexParser(HTMLParser):
    """Collect CatalogEntry(id, title, std) from a catalog index page.

    For each element carrying data-feature, records its id; the next <h4> text
    becomes the title and the next `std-<X>` class becomes the std.
    """

    def __init__(self) -> None:
        super().__init__()
        self.entries: list[CatalogEntry] = []
        self._cur: CatalogEntry | None = None
        self._in_h4 = False

    def _commit(self) -> None:
        if self._cur is not None:
            self.entries.append(self._cur)
            self._cur = None

    def _capture_std(self, attrs_d: dict) -> None:
        if self._cur is None or self._cur.std:
            return
        for cls in attrs_d.get("class", "").split():
            if cls.startswith("std-"):
                self._cur.std = cls[len("std-"):]
                return

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_d = {key: (val or "") for key, val in attrs}
        if "data-feature" in attrs_d:
            self._commit()
            self._cur = CatalogEntry(id=attrs_d["data-feature"], title="", std="")
            self._in_h4 = False
            self._capture_std(attrs_d)
            return
        if self._cur is not None:
            if tag == "h4":
                self._in_h4 = True
            self._capture_std(attrs_d)

    def handle_data(self, data: str) -> None:
        if self._in_h4 and self._cur is not None:
            self._cur.title += data

    def handle_endtag(self, tag: str) -> None:
        if tag == "h4":
            self._in_h4 = False

    def close(self) -> None:
        super().close()
        self._commit()


def parse_catalog_index(path: Path) -> list[CatalogEntry]:
    """Parse a catalog index page; return CatalogEntry list in document order."""
    parser = _IndexParser()
    parser.feed(path.read_text(encoding="utf-8"))
    parser.close()
    return parser.entries
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_site.py -v`
Expected: PASS (4 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/track/catalog.py tests/test_site.py
git commit -m "feat(tool): parse catalog index + slugify for detail pages"
```

---

## Task 2: `sitegen.py` + `_detail_template.html` + style.css + `site` 可选依赖

**Files:**
- Create: `tools/track/sitegen.py`
- Create: `site/_detail_template.html`
- Modify: `site/assets/style.css`
- Modify: `pyproject.toml`
- Test: `tests/test_site.py`（追加）

**Interfaces:**
- Consumes: Task 1 的 `CatalogEntry` / `parse_catalog_index` / `slugify`；`track.model.Language`（`.key`/`.name`/`.lessons`，`Lesson.path`）。
- Produces:
  - `render_detail(template: str, entry: CatalogEntry, body: str, lang: Language) -> str`：占位符替换（`{lang_key}`/`{lang_name}`/`{title}`/`{std}`/`{body}`）。
  - `generate_for_language(lang: Language, index_path: Path, site_root: Path) -> list[Path]`：读 `site_root/_detail_template.html`，对每条 `parse_catalog_index` 条目：有 lesson README → `_render_markdown` 渲染；否则 stub；写 `site_root/<lang.key>/<slug>.html`；返回写入路径列表。
  - `_render_markdown(text) -> str`：惰性 `import markdown`，失败 `SystemExit('详情页生成需要 markdown：pip install -e ".[site]"')`；`extensions=["fenced_code", "tables"]`。

- [ ] **Step 1: Create the detail-page template**

Create `site/_detail_template.html`:

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · {lang_name} · lang-rehab</title>
  <link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<nav class="top"><div class="wrap">
  <strong>lang-rehab · {lang_name}</strong>
  <a href="../{lang_key}.html">← 返回特性目录</a>
</div></nav>
<article class="wrap detail">
  <p class="badge-line"><span class="badge std-{std}">{std}</span></p>
  <h1>{title}</h1>
  {body}
</article>
</body>
</html>
```

- [ ] **Step 2: Add detail-page styles**

Append to `site/assets/style.css`（详情页正文：prose、代码块、stub）:

```css
.detail { max-width: 820px; }
.detail h1 { margin-top: 1rem; }
.detail h2 { margin-top: 2rem; }
.detail h3 { color: var(--fg); margin-top: 1.4rem; }
.detail p, .detail li { line-height: 1.75; }
.detail ul, .detail ol { padding-left: 1.4rem; }
.detail pre {
  background: var(--card); border: 1px solid var(--rule); border-radius: 6px;
  padding: .8rem 1rem; overflow-x: auto;
}
.detail pre code { background: none; padding: 0; font-size: .9rem; }
.detail code { background: var(--card); border: 1px solid var(--rule);
  border-radius: 3px; padding: .05rem .35rem; font-size: .88em;
  font-family: ui-monospace, "Cascadia Code", Consolas, monospace; }
.badge-line { margin: 0 0 .25rem; }
.planned { font-size: 1.05rem; color: var(--muted); }
```

- [ ] **Step 3: Add the `site` optional dependency**

In `pyproject.toml`，把 `[project.optional-dependencies]` 改为：

```toml
[project.optional-dependencies]
dev = ["pytest>=7"]
site = ["markdown"]
```

Then install it (markdown 在后续 Task 4 的真实生成中需要可用):

```bash
python -m pip install -e ".[site]"
```

- [ ] **Step 4: Write the failing tests**

Append to `tests/test_site.py`:

```python
from track.catalog import CatalogEntry
from track.model import Language, Lesson
from track.sitegen import _render_markdown, _stub_html, generate_for_language, render_detail


def _lang(lessons=()):
    return Language(key="cpp", name="C++", config={}, root=None, lessons=list(lessons))


def test_render_detail_fills_placeholders():
    tmpl = (
        "<title>{title} · {lang_name}</title>"
        '<span class="std-{std}">{std}</span>'
        "<h1>{title}</h1>{body}"
    )
    entry = CatalogEntry(id="cpp/basics/hello", title="Hello", std="cpp98")
    out = render_detail(tmpl, entry, "<p>BODY</p>", _lang())
    assert "<title>Hello · C++</title>" in out
    assert "<h1>Hello</h1>" in out
    assert 'class="std-cpp98"' in out and ">cpp98<" in out
    assert "<p>BODY</p>" in out


def test_render_markdown_renders_headings_and_code():
    html = _render_markdown("# Title\n\n```cpp\nint x = 1;\n```\n")
    assert "<h1>" in html and "Title" in html
    assert "<code>" in html and "int x" in html


def test_stub_html_has_back_link_and_marker():
    s = _stub_html("cpp")
    assert "规划中" in s
    assert 'href="../cpp.html"' in s


def test_render_markdown_missing_dep(monkeypatch):
    import builtins
    real_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "markdown":
            raise ImportError("no markdown")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    with pytest.raises(SystemExit) as exc:
        _render_markdown("# x\n")
    assert "pip install" in str(exc.value)


def _lesson_with_readme(tmp_path, lid, dirn):
    ldir = tmp_path / "lessons" / dirn
    ldir.mkdir(parents=True)
    (ldir / "README.md").write_text(f"# {lid}\n\nreadme body\n", encoding="utf-8")
    return Lesson(id=lid, title=lid, track="t", order=1, prerequisites=[],
                  introduced="cpp98", objective="", tags=[], dir=dirn, lang="cpp", path=ldir)


def test_generate_renders_readme_and_stub(tmp_path):
    site = tmp_path / "site"
    site.mkdir()
    (site / "_detail_template.html").write_text("{title}:{body}", encoding="utf-8")
    lesson = _lesson_with_readme(tmp_path, "cpp/basics/hello", "01-hello")
    lang = _lang([lesson])
    (site / "cpp.html").write_text(
        '<li data-feature="cpp/basics/hello">'
        '<span class="badge std-cpp98">cpp98</span><h4>Hello</h4></li>'
        '<li data-feature="cpp/basics/types">'
        '<span class="badge std-cpp11">cpp11</span><h4>Types</h4></li>',
        encoding="utf-8",
    )
    written = generate_for_language(lang, site / "cpp.html", site)
    assert sorted(p.name for p in written) == ["basics-hello.html", "basics-types.html"]
    hello = (site / "cpp" / "basics-hello.html").read_text(encoding="utf-8")
    assert "Hello" in hello and "readme body" in hello   # README rendered into body
    stub = (site / "cpp" / "basics-types.html").read_text(encoding="utf-8")
    assert "规划中" in stub
```

- [ ] **Step 5: Run test to verify it fails**

Run: `python -m pytest tests/test_site.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'track.sitegen'`.

- [ ] **Step 6: Write minimal implementation**

Create `tools/track/sitegen.py`:

```python
"""Generate per-feature detail pages from lesson READMEs."""
from __future__ import annotations

from pathlib import Path

from track.catalog import CatalogEntry, parse_catalog_index, slugify
from track.model import Language

_DETAIL_TEMPLATE = "_detail_template.html"


def _render_markdown(text: str) -> str:
    try:
        import markdown  # lazy: site-only optional dependency
    except ImportError as exc:
        raise SystemExit('详情页生成需要 markdown：pip install -e ".[site]"') from exc
    return markdown.markdown(text, extensions=["fenced_code", "tables"])


def _stub_html(lang_key: str) -> str:
    return (
        '<p class="planned">🔒 此特性尚未编写课程（规划中）。</p>'
        f'<p><a href="../{lang_key}.html">← 返回特性目录</a></p>'
    )


def render_detail(template: str, entry: CatalogEntry, body: str, lang: Language) -> str:
    """Fill the detail-page template with entry metadata and a rendered body."""
    return (
        template
        .replace("{lang_key}", lang.key)
        .replace("{lang_name}", lang.name)
        .replace("{title}", entry.title)
        .replace("{std}", entry.std)
        .replace("{body}", body)
    )


def generate_for_language(lang: Language, index_path: Path, site_root: Path) -> list[Path]:
    """Generate one detail page per catalog feature for a language."""
    template = (site_root / _DETAIL_TEMPLATE).read_text(encoding="utf-8")
    entries = parse_catalog_index(index_path)
    out_dir = site_root / lang.key
    out_dir.mkdir(parents=True, exist_ok=True)
    lessons_by_id = {lesson.id: lesson for lesson in lang.lessons}
    written: list[Path] = []
    for entry in entries:
        slug = slugify(entry.id, lang.key)
        lesson = lessons_by_id.get(entry.id)
        readme = lesson.path / "README.md" if lesson else None
        if readme and readme.is_file():
            body = _render_markdown(readme.read_text(encoding="utf-8"))
        else:
            body = _stub_html(lang.key)
        html = render_detail(template, entry, body, lang)
        out = out_dir / f"{slug}.html"
        out.write_text(html, encoding="utf-8")
        written.append(out)
    return written
```

- [ ] **Step 7: Run tests to verify they pass**

Run: `python -m pytest tests/test_site.py -v`
Expected: PASS (Task 1 的 4 个 + 本 Task 5 个 = 9)。

- [ ] **Step 8: Run full suite**

Run: `python -m pytest -q`
Expected: 全绿（无回归；markdown 已装）。

- [ ] **Step 9: Commit**

```bash
git add tools/track/sitegen.py site/_detail_template.html site/assets/style.css pyproject.toml tests/test_site.py
git commit -m "feat(tool): sitegen renders lesson README to detail pages"
```

---

## Task 3: `track site` CLI 子命令

**Files:**
- Modify: `tools/track/__main__.py`
- Test: `tests/test_site.py`（追加）

**Interfaces:**
- Consumes: Task 2 的 `generate_for_language`。
- Produces: `track site [--lang <key>]` — 对每个（或指定）语言读 `site/<key>.html`，调 `generate_for_language` 写 `site/<key>/*.html`；无索引页的语言跳过并提示。退出码 0。

- [ ] **Step 1: Write the failing test**

Append to `tests/test_site.py`:

```python
import shutil

from track.__main__ import main


def test_cmd_site_generates_detail_pages(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    # a README for fake/01-one so it renders; fake/02-two stays a stub
    (repo / "languages" / "fake" / "lessons" / "01-one" / "README.md").write_text(
        "# One\n\nreadme body\n", encoding="utf-8")
    (repo / "site" / "_detail_template.html").write_text("{title}:{body}", encoding="utf-8")
    # overwrite the minimal fixture index with one carrying <h4> + std badges
    (repo / "site" / "fake.html").write_text(
        '<li data-feature="fake/alpha/one">'
        '<span class="badge std-fake1">fake1</span><h4>One</h4></li>'
        '<li data-feature="fake/alpha/two">'
        '<span class="badge std-fake1">fake1</span><h4>Two</h4></li>',
        encoding="utf-8")
    monkeypatch.chdir(repo)
    rc = main(["site", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 0
    assert (repo / "site" / "fake" / "alpha-one.html").is_file()
    assert (repo / "site" / "fake" / "alpha-two.html").is_file()
    one = (repo / "site" / "fake" / "alpha-one.html").read_text(encoding="utf-8")
    assert "readme body" in one and "One" in one
    two = (repo / "site" / "fake" / "alpha-two.html").read_text(encoding="utf-8")
    assert "规划中" in two
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_site.py::test_cmd_site_generates_detail_pages -v`
Expected: FAIL — argparse `invalid choice: 'site'`.

- [ ] **Step 3: Implement the command**

In `tools/track/__main__.py`:

3a. 加 import（在 `from track.catalog import check_language` 附近）：

```python
from track.sitegen import generate_for_language
```

3b. 新增 `cmd_site`（放在 `cmd_catalog_check` 之后）：

```python
def cmd_site(root: Path, langs: list[Language]) -> int:
    for lang in langs:
        index = root / "site" / f"{lang.key}.html"
        if not index.is_file():
            print(f"跳过 {lang.name}：无索引页 site/{lang.key}.html")
            continue
        written = generate_for_language(lang, index, root / "site")
        print(f"{lang.name}: 生成 {len(written)} 个详情页 → site/{lang.key}/")
    return 0
```

3c. 注册子解析器（在 `catalog-check` 那行之后）：

```python
    sub.add_parser("site", parents=[lang_parent],
                   help="generate per-feature detail pages from lesson READMEs")
```

3d. 派发（在 `catalog-check` 派发分支之后）：

```python
    if args.command == "site":
        selected = langs if args.lang is None else [_resolve(langs, args.lang)]
        return cmd_site(root, selected)
```

- [ ] **Step 4: Run tests to verify pass**

Run: `python -m pytest tests/test_site.py -v`
Expected: PASS（含新 CLI 测试）。

- [ ] **Step 5: Run full suite**

Run: `python -m pytest -q`
Expected: 全绿。

- [ ] **Step 6: Commit**

```bash
git add tools/track/__main__.py tests/test_site.py
git commit -m "feat(tool): add track site command to generate detail pages"
```

---

## Task 4: 生成真实 C++ 详情页

**Files:**
- Create: `site/cpp/*.html`（58 个：2 深 + 56 stub）

**Note:** 依赖 Task 2 已 `pip install -e ".[site]"`（markdown 可用）。`site/cpp.html` 已有 `<h4>` 标题 + `std-` 徽标（前次特性介绍改造后的结构），`parse_catalog_index` 能正确取清单。

- [ ] **Step 1: Generate the pages**

Run: `python -m track site --lang cpp`
Expected: 输出 `C++: 生成 58 个详情页 → site/cpp/`，退出码 0。

- [ ] **Step 2: Verify output**

```bash
echo "detail pages: $(ls site/cpp/*.html | wc -l)"   # expect 58
echo "--- hello (has README) ---"; grep -c "学习目标\|精读\|main" site/cpp/basics-hello.html
echo "--- types (has README) ---"; grep -c "学习目标\|精读\|auto" site/cpp/basics-types.html
echo "--- a planned stub ---"; grep -c "规划中" site/cpp/basics-control-flow.html
```
Expected: 58 个文件；hello/types 页含 README 关键词（≥1）；control-flow 等含"规划中"。若 hello/types 没有 README 内容，检查 `languages/cpp/lessons/*/README.md` 是否存在 + `parse_catalog_index` 是否取到这些 id。

- [ ] **Step 3: Confirm catalog-check still green (coverage-only at this point)**

Run: `python -m track catalog-check --lang cpp`
Expected: exit 0（`missing_detail` 检查尚未接入，仅覆盖检查）。

- [ ] **Step 4: Commit**

```bash
git add site/cpp/
git commit -m "feat(site): generate 58 C++ feature detail pages"
```

---

## Task 5: 索引页标题链接到详情页

**Files:**
- Modify: `site/cpp.html`

**Contract:** 把每个特性的 `<h4>标题</h4>` 包成 `<a class="feat-link" href="cpp/<slug>.html"><h4>标题</h4></a>`。`slug` 由同 `<li>` 的 `data-feature` 派生（`slugify`）。58 处。介绍 `<p class="intro">`、`data-feature`/`data-status` 不变。

- [ ] **Step 1: Wrap each feature title in a link**

逐个 `<li data-feature="ID">`：取其 `<h4>TEXT</h4>`，替换为 `<a class="feat-link" href="cpp/SLUG.html"><h4>TEXT</h4></a>`，其中 `SLUG = slugify(ID, "cpp")`（`cpp/basics/hello`→`basics-hello`）。共 58 处。务必每条 `data-feature` 与对应 `<h4>` 一一匹配，不串行、不漏。

参考（Track 1 第一条改后）：
```html
<li data-feature="cpp/basics/hello" data-status="available">
  <div class="feat-head"><span class="badge std-cpp98">cpp98</span>
    <a class="feat-link" href="cpp/basics-hello.html"><h4>Hello, World 与 main</h4></a></div>
  <p class="intro">…</p>
</li>
```

- [ ] **Step 2: Add link styling**

在 `site/assets/style.css` 追加：

```css
a.feat-link { color: inherit; text-decoration: none; }
a.feat-link:hover h4, a.feat-link:focus h4 { color: var(--accent); }
```

- [ ] **Step 3: Verify**

```bash
echo "feat-link anchors: $(grep -c 'class=\"feat-link\"' site/cpp.html)"   # expect 58
```
抽查：`grep -o 'href="cpp/[a-z0-9-]*\.html"' site/cpp.html | sort -u | wc -l` 应为 58 个不同 slug。

Run: `python -m track catalog-check --lang cpp` → exit 0（链接不影响覆盖检查）。
Run: `python -m pytest -q` → 全绿。

- [ ] **Step 4: Commit**

```bash
git add site/cpp.html site/assets/style.css
git commit -m "feat(site): link catalog feature titles to detail pages"
```

---

## Task 6: `check_detail_pages` + 接入 `catalog-check` + fixture

**Files:**
- Modify: `tools/track/catalog.py`（加 `check_detail_pages`）
- Modify: `tools/track/__main__.py`（`cmd_catalog_check` 合并；import）
- Create: `tests/fixtures/repo/site/fake/alpha-one.html`, `alpha-two.html`
- Test: `tests/test_site.py`（追加）

**Interfaces:**
- Produces: `check_detail_pages(lang: Language, page_path: Path) -> list[Issue]`：对索引页每条 `data-feature`，期望 `page_path.parent / lang.key / f"{slugify(id, lang.key)}.html"` 存在；缺失 → `Issue("missing_detail", id, msg)`。页面不存在时返回 `[]`（`no_page` 由 `check_language` 报）。

> 注意：拆成独立函数（而非塞进 `check_language`），避免破坏现有 `check_language` 测试（它们构造的页面没有详情页文件）。`cmd_catalog_check` 合并 `check_language` + `check_detail_pages` 的结果。

- [ ] **Step 1: Create fixture detail pages**（让现有 `test_catalog_check_clean` 等在接入后仍 rc 0）

Create `tests/fixtures/repo/site/fake/alpha-one.html`:

```html
<!DOCTYPE html><html lang="zh"><meta charset="utf-8"><title>One</title>
<p>stub detail page for fake/alpha/one</p>
```

Create `tests/fixtures/repo/site/fake/alpha-two.html`:

```html
<!DOCTYPE html><html lang="zh"><meta charset="utf-8"><title>Two</title>
<p>stub detail page for fake/alpha/two</p>
```

（slug：`slugify("fake/alpha/one","fake")`=`alpha-one`，匹配。）

- [ ] **Step 2: Write the failing tests**

Append to `tests/test_site.py`:

```python
from track.catalog import check_detail_pages
from track.model import Language, Lesson


def _dl(lesson_ids):
    return Language(key="fake", name="Fake", config={}, root=None, lessons=[
        Lesson(id=i, title=i, track="t", order=0, prerequisites=[], introduced="",
               objective="", tags=[], dir=i, lang="fake", path=None) for i in lesson_ids])


def test_check_detail_pages_reports_missing(tmp_path):
    lang = _dl(["a/one"])
    page = tmp_path / "fake.html"
    page.write_text('<li data-feature="a/one" data-status="available">1</li>', encoding="utf-8")
    issues = check_detail_pages(lang, page)
    assert any(i.kind == "missing_detail" and i.feature == "a/one" for i in issues)


def test_check_detail_pages_clean_when_present(tmp_path):
    lang = _dl(["a/one"])
    page = tmp_path / "fake.html"
    page.write_text('<li data-feature="a/one" data-status="available">1</li>', encoding="utf-8")
    (tmp_path / "fake").mkdir()
    (tmp_path / "fake" / "a-one.html").write_text("x", encoding="utf-8")
    assert check_detail_pages(lang, page) == []


def test_check_detail_pages_no_page_returns_empty(tmp_path):
    lang = _dl(["a/one"])
    assert check_detail_pages(lang, tmp_path / "missing.html") == []


def test_catalog_check_now_validates_detail_pages(fixtures_repo, monkeypatch, tmp_path, capsys):
    # fixture has site/fake/alpha-{one,two}.html (Step 1) -> rc 0
    monkeypatch.chdir(fixtures_repo)
    rc = main(["catalog-check", "--lang", "fake"])  # main imported above
    assert rc == 0


def test_catalog_check_flags_missing_detail(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    (repo / "site" / "fake" / "alpha-one.html").unlink()   # remove one detail page
    monkeypatch.chdir(repo)
    rc = main(["catalog-check", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 1
    assert "alpha-one" in out
```

- [ ] **Step 3: Run tests to verify they fail**

Run: `python -m pytest tests/test_site.py -v`
Expected: FAIL — `check_detail_pages` 不存在；`test_catalog_check_now_validates_detail_pages` 可能因尚未接入而仍 rc 0（通过）但 `check_detail_pages` import 失败。

- [ ] **Step 4: Implement `check_detail_pages`**

Append to `tools/track/catalog.py`（更新 `Issue.kind` 注释加 `missing_detail`）：

```python
def check_detail_pages(lang: Language, page_path: Path) -> list[Issue]:
    """Verify every catalog feature has a generated detail page."""
    if not page_path.is_file():
        return []  # no_page is already reported by check_language
    detail_dir = page_path.parent / lang.key
    issues: list[Issue] = []
    for fid, _status in parse_catalog_page(page_path):
        slug = slugify(fid, lang.key)
        if not (detail_dir / f"{slug}.html").is_file():
            issues.append(Issue("missing_detail", fid,
                                f"{fid}：缺少详情页 site/{lang.key}/{slug}.html（跑 track site 生成）"))
    return issues
```

更新 `Issue` 的 `kind` 字段注释：`... | unlisted_lesson | missing_detail`。

- [ ] **Step 5: Wire into `cmd_catalog_check`**

In `tools/track/__main__.py`:

5a. import 改为：

```python
from track.catalog import check_detail_pages, check_language
```

5b. `cmd_catalog_check` 里把 `issues = check_language(lang, page)` 改为：

```python
        issues = check_language(lang, page) + check_detail_pages(lang, page)
```

- [ ] **Step 6: Run tests to verify pass**

Run: `python -m pytest tests/test_site.py tests/test_catalog.py tests/test_cli.py -v`
Expected: PASS（含新测试；现有 catalog-check CLI 测试因 fixture 详情页存在而仍 rc 0）。

- [ ] **Step 7: Run full suite + real-repo catalog-check**

Run: `python -m pytest -q` → 全绿。
Run: `python -m track catalog-check` → `C++: ✓ 目录页与课程一致`，exit 0（真实详情页 Task 4 已生成，无 missing_detail）。

- [ ] **Step 8: Commit**

```bash
git add tools/track/catalog.py tools/track/__main__.py tests/test_site.py tests/fixtures/repo/site/fake/
git commit -m "feat(tool): catalog-check verifies detail pages exist (missing_detail)"
```

---

## Task 7: README 站点工作流 + 收尾

**Files:**
- Modify: `README.md`

- [ ] **Step 1: Update the 站点 section**

把 README「## 站点」小节中，紧接现有 `catalog-check` 代码块之后，新增一段说明详情页生成（在"新增一门语言..."之前）：

```markdown
每个特性另有**单独的详情页**（`site/<key>/<slug>.html`），由该课 `README.md` 渲染而成（无课程的特性显示"规划中"）。一次生成所有详情页：

```bash
python -m pip install -e ".[site]"     # 装可选依赖 markdown（仅站点生成需要）
python -m track site [--lang cpp]      # 渲染 README → site/cpp/*.html
```

课程 README 更新后重跑 `track site` 再提交生成的页面。`track catalog-check` 会校验每条特性都有详情页（缺失报 `missing_detail`）。
```

- [ ] **Step 2: Final verification**

Run: `python -m pytest -q` → 全绿（Task 1–6 新增测试 + 原 39）。
Run: `python -m track catalog-check` → exit 0。
Run: `python -m track site --lang cpp` 再次生成 → 幂等（`git status` 应无变化，证明生成稳定）。

- [ ] **Step 3: Commit**

```bash
git add README.md
git commit -m "docs: detail-page generation workflow in README"
```

---

## Self-Review（写完后已自查）

- **Spec 覆盖**：§3 文件结构 → 各 Task；§4 生成命令 → Task 2+3；§5 模板 → Task 2；§6 markdown 隔离 → Task 2（惰性 import + pyproject + 测试）；§7 索引链接 → Task 5；§8 missing_detail → Task 6；§9 入 git → Task 4；§10 测试 → Task 1/2/3/6；§11 风险（相对路径、解析依赖索引结构）均有测试覆盖。无遗漏。
- **占位符**：Task 2 Step 4 有一处笔误已就地标注修正（`assert "readme body" in hello`）。其余为具体代码。
- **类型/命名一致**：`CatalogEntry(id,title,std)`、`slugify`、`parse_catalog_index`、`render_detail`、`generate_for_language`、`_render_markdown`、`_stub_html`、`check_detail_pages`、`cmd_site` 跨 Task 签名一致；`Issue.kind` 新增 `missing_detail` 在 Task 6 定义并被测试断言。
- **顺序**：markdown 在 Task 2 安装，Task 4 真实生成可用；详情页 Task 4 生成先于 Task 6 的 missing_detail 检查接入，故真实仓库 catalog-check 全程不红。

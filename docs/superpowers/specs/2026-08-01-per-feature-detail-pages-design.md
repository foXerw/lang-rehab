# 每特性详情页（生成式）设计文档

- 日期：2026-08-01
- 状态：已通过头脑风暴，待用户复核 → 转入实现规划
- 仓库：<https://github.com/foXerw/lang-rehab>
- 首期目标语言：C++（生成器自第一天起支持多语言扩展）
- 前序：`2026-08-01-language-catalog-pages-design.md`（索引页 `site/<key>.html` + `track catalog-check`）

---

## 1. 背景与定位

索引页 `site/<key>.html`（手写）已为每个特性给出 2–4 句介绍，但用户反馈"还是太简陋"——需要每个特性一个**单独的详细介绍页**。

关键事实：**每节落地课程的 `README.md`（学习目标 / 精读讲解 / 常见坑 / 延伸）本就是该特性最详细的讲解**。因此详情页不应另起炉灶手写，而应**复用 lesson README**——把 README 渲染成 HTML 详情页。已落地的特性立即有深度，未建的特性显示"规划中"stub，内容随课程自动丰富、单一来源、不重复。

一句话：**`track site` 读索引页拿到特性清单，对每条把 lesson README（markdown）渲染成 `site/<key>/<slug>.html` 详情页；无 README 的生成 stub。**

## 2. 目标与非目标

### 目标

1. **每特性一详情页**：索引页每个特性都有对应 `site/<key>/<slug>.html`。
2. **复用 README**：有 lesson README 的特性 → 渲染成深度详情页；无 → "规划中" stub。
3. **生成式**：`track site [--lang]` 命令生成；索引页继续手写（只加链接）。
4. **markdown 依赖隔离**：加 `markdown` 库为**仅站点生成**的可选依赖；核心 `track` CLI 保持零依赖。
5. **闭环校验**：`catalog-check` 扩展，校验每条特性都有详情页（`missing_detail`）。
6. **多语言可扩展**：加语言的详情页 = 该语言有索引页 + lesson README，生成器一行不改。

### 非目标（本期）

- **不手写 56 个 stub 的深度内容**：那是写 lesson README（项目主体待办）；stub 只是占位。
- **不改索引页为生成式**：`site/<key>.html` 仍手写，本期只把标题包成链接。
- **不做 CI 自动重生成**：本期本地生成 + 提交；CI 留作未来。
- **不引入模板引擎**（Jinja 等）：占位符替换足够。

## 3. 文件结构

```
site/
  _detail_template.html   # 新增：详情页外壳模板（占位符替换）
  assets/style.css        # 扩展：详情页正文 / 代码块 / prose 样式
  cpp.html                # 手写索引页；每个特性 h4 包成 <a> → 详情页
  cpp/                    # 新增：生成的详情页目录
    basics-hello.html     # 由 lessons/01-basics-hello/README.md 渲染
    basics-types.html     # 由 lessons/02-basics-types/README.md 渲染
    ... (56 个 stub)
tools/track/
  catalog.py              # 扩展：parse_catalog_index + slugify
  sitegen.py              # 新增：详情页生成（渲染 + 写文件）
  __main__.py             # 扩展：注册 `site` 子命令
tests/test_site.py        # 新增：生成器测试
pyproject.toml            # 扩展：[project.optional-dependencies] site = ["markdown"]
```

## 4. `track site [--lang <key>]` 生成命令

**特性清单来源 = 手写索引页** `site/<key>.html`（不引入新数据文件）：

- `parse_catalog_index(path) -> list[CatalogEntry]`（新增，位于 `catalog.py`）：解析索引页，按文档顺序对每个 `data-feature` 条目产出 `CatalogEntry(id, title, std)`：
  - `id` = `data-feature` 值。
  - `title` = 同一特性块内 `<h4>` 的文本。
  - `std` = 同一特性块内徽标 `<span class="badge std-XXX">` 的 `XXX`。
- `slugify(feature_id, lang_key) -> str`：`feature_id` 去掉 `<lang_key>/` 前缀，`/` 替换为 `-`。例：`slugify("cpp/basics/hello", "cpp")` = `basics-hello`。

**生成逻辑**（`sitegen.py`）：

```
for entry in parse_catalog_index(site/<key>.html):
    slug = slugify(entry.id, lang.key)
    out  = site/<key>/<slug>.html
    lesson = find lesson in discover_languages(lang) with id == entry.id
    if lesson and (lesson.path / "README.md").is_file():
        body = markdown.markdown(read(README), extensions=["fenced_code", "tables"])
    else:
        body = stub_html(entry)            # "🔒 此特性尚未编写（规划中）" + 返回链接
    write(out, render_detail_template(entry, body, lang))
```

- 默认所有语言；`--lang` 限定一种。
- 详情页输出路径 `site/<key>/<slug>.html`，因此相对索引页/样式为 `../<key>.html`、`../assets/style.css`（模板内写死这两条相对路径）。
- 生成是**幂等**的：重跑覆盖旧文件。

## 5. 详情页模板 `_detail_template.html`

统一外壳，占位符替换（生成器 `str.replace`）：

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

- `{body}` 是已渲染好的 HTML（markdown 输出或 stub），直接插入。
- stub_html：`<p class="planned">🔒 此特性尚未编写课程（规划中）。</p><p><a href="../{lang_key}.html">← 返回特性目录</a></p>`。

## 6. markdown 依赖（隔离）

- `pyproject.toml`：`[project.optional-dependencies] site = ["markdown"]`。
- 生成器在渲染函数内**惰性 import** `markdown`（`import markdown` 放在函数体里，不是模块顶）。
- 未安装 → 抛清晰错误：`详情页生成需要 markdown：pip install -e ".[site]"`（`SystemExit`，与现有命令的错误风格一致）。
- **核心 `track` CLI（model/graph/runner/report/catalog/__main__ 除 site 子命令外）永不 import `markdown`**，保持零依赖。
- 渲染用 `extensions=["fenced_code", "tables"]`（README 用代码围栏与表格）。

## 7. 索引页加链接（一次性机械编辑）

`site/cpp.html`：把每个特性的 `<h4>标题</h4>` 包成 `<a href="cpp/<slug>.html" class="feat-link">标题</a>`。slug 由同 `<li>` 的 `data-feature` 派生。58 处机械编辑。介绍 `<p class="intro">`、`data-feature`/`data-status` 不变。CSS 给 `.feat-link` 加悬停反馈。

## 8. catalog-check 扩展（`missing_detail`）

`check_language(lang, page_path)` 增加第四类检查：对索引页每条 `data-feature`，期望存在 `site/<key>/<slug>.html`；缺失则 `Issue(kind="missing_detail", feature=id, message="<id>：缺少详情页 site/<key>/<slug>.html（跑 track site 生成）")`。

- `catalog-check` 退出码规则不变（任何 issue → 1）。
- 生成页已提交，故正常 checkout 下 catalog-check 通过；只有"加了特性没重跑 `track site`"才告警。
- `Issue.kind` 新增 `missing_detail`；现有 7 种不变。

## 9. 生成页入 git

生成的 `site/<key>/*.html` **提交进 git**（静态站开箱即用 / GitHub Pages 无需构建），与 `progress.md` 同理。lesson README 变更后：跑 `track site` 重生成 → `catalog-check` 校验 → 提交。README 写明此工作流。

## 10. 测试策略 `tests/test_site.py`

沿用 `tests/fixtures/repo`（fake 语言）。新增 fixture：fake 索引页 `site/fake.html`（含 2 条 data-feature）、fake lesson README。用例：
- `slugify`：`cpp/basics/hello`→`basics-hello`；前缀匹配；多级 track。
- `parse_catalog_index`：返回 `(id, title, std)` 有序；忽略非 data-feature 元素。
- `generate`（有 README）：输出文件含 README 渲染后的 HTML（标题/代码块）；套了模板外壳；相对路径正确。
- `generate`（无 README）：输出 stub 文案。
- 惰性 import：monkeypatch 使 `import markdown` 失败 → 断言 `SystemExit` 且信息含 `pip install`。
- `check_language` 的 `missing_detail`：构造"索引有特性但无详情页文件"→ 命中。
- CLI：`main(["site", "--lang", "fake"])` 在 tmp 副本里生成详情页文件，rc 0。
- catalog-check CLI：缺详情页 → rc 1 且输出含详情页路径。

## 11. 风险与取舍

- **取舍：复用 README vs 手写百科。** 选复用：DRY、随课程自动丰富；代价是只有已落地特性有深度（本期 2 个），56 个是 stub。这是诚实的——深度靠写 lesson。
- **取舍：markdown 库 vs stdlib 手写渲染。** 选库（仅站点可选依赖）：渲染稳健、支持完整语法；代价是项目首次引入（可选）依赖。核心 CLI 仍零依赖，隔离干净。
- **取舍：生成页入 git vs 按需生成。** 选入 git：静态站开箱即用、diff 可读；代价是生成产物进版本库（可接受，同 progress.md）。
- **风险：parse_catalog_index 依赖索引页手写结构。** 索引页结构变化（如 h4 改成别的）会破坏解析。对策：`catalog-check` 的 `missing_detail` + 生成器测试会捕获；索引页模板 `_template.html` 注释里写明"特性条目须含 `<h4>` 标题 + `std-` 徽标"。
- **风险：详情页相对路径。** 详情页在 `site/<key>/` 子目录，模板须用 `../assets/style.css`、`../<key>.html`。对策：测试断言相对路径正确。

## 12. 未来扩展（非本期）

- CI（GitHub Actions）在 push 时自动跑 `track site` 重生成并提交。
- 56 stub 的深度内容（= 写 lesson README）。
- 详情页之间"上一节/下一节"导航、依赖图可视化。
- 索引页本身改为半生成（从数据 + 手写介绍合成），若手写维护成本变高。

---

## 决策记录（来自头脑风暴）

1. 内容来源：**复用 lesson README**（vs 独立手写百科、vs 混合）。
2. markdown 渲染：**加 markdown 库为仅站点可选依赖**（vs stdlib 手写最小渲染器）。
3. 生成范围：**全特性（有 README 渲染、无则 stub）**，复用索引页作清单。
4. 索引页：**继续手写**，仅标题加链接（不改为生成式）。
5. 闭环校验：**本期扩展 catalog-check 的 `missing_detail`**。
6. 生成页：**提交进 git**。
7. 模板：**占位符替换**（不引入 Jinja）。

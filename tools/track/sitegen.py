"""Generate per-feature detail pages from lesson READMEs."""
from __future__ import annotations

import html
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
    # Escape the raw text values that land in markup so titles like
    # "<algorithm>" or "<=>" don't get parsed as tags. {body} is already-
    # rendered HTML and {lang_key} is a filesystem-safe slug — both stay raw.
    return (
        template
        .replace("{lang_key}", lang.key)
        .replace("{lang_name}", html.escape(lang.name))
        .replace("{title}", html.escape(entry.title))
        .replace("{std}", html.escape(entry.std))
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
            text = readme.read_text(encoding="utf-8")
            # The template injects the authoritative <h1> from the catalog
            # title, so drop a leading level-1 ATX heading ("# ...") from the
            # README to avoid a duplicate <h1> in the rendered body.
            lines = text.splitlines()
            if lines and lines[0].lstrip().startswith("# "):
                text = "\n".join(lines[1:])
            body = _render_markdown(text)
        else:
            body = _stub_html(lang.key)
        practice = ""
        if lesson:
            url = f"../index.html#practice/{lang.key}/{lesson.dir}"
            practice = (
                f'<aside class="practice"><p>{html.escape(lesson.task or lesson.objective)}</p>'
                f'<a href="{html.escape(url)}">进入练习 →</a></aside>'
            )
        page = render_detail(template.replace("{practice}", practice), entry, body, lang)
        out = out_dir / f"{slug}.html"
        out.write_text(page, encoding="utf-8")
        written.append(out)
    return written

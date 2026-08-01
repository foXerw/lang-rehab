"""Catalog-page parsing and consistency checking."""
from __future__ import annotations

from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path

from track.model import Language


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


_ALLOWED_STATUS = {"available", "planned"}


@dataclass
class Issue:
    kind: str            # no_page|no_features|duplicate|bad_status|missing_lesson|unexpected_lesson|unlisted_lesson|missing_detail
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

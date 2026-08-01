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

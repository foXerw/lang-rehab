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

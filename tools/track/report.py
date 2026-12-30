"""Progress persistence and learning-map rendering."""
from __future__ import annotations

import json
from tempfile import NamedTemporaryFile
from pathlib import Path

from track.graph import recommended_order
from track.model import Language


class ProgressStore:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)
        self.data: dict[str, dict] = {}
        if self.path.is_file():
            self.data = json.loads(self.path.read_text(encoding="utf-8"))

    def record(self, lesson_id: str, passed: bool, last_run: str, manual: str | None = None) -> None:
        entry = self.data.get(lesson_id, {})
        entry["tests_passed"] = bool(passed)
        entry["last_run"] = last_run
        if manual is not None:
            entry["manual"] = manual
        elif "manual" not in entry:
            entry["manual"] = "todo"
        self.data[lesson_id] = entry

    def is_done(self, lesson_id: str) -> bool:
        entry = self.data.get(lesson_id, {})
        return bool(entry.get("tests_passed")) and entry.get("manual") != "skipped"

    def passed_ids(self) -> set[str]:
        return {lid for lid in self.data if self.is_done(lid)}

    def save(self) -> None:
        payload = json.dumps(self.data, indent=2, ensure_ascii=False)
        with NamedTemporaryFile("w", dir=self.path.parent, encoding="utf-8", delete=False) as tmp:
            tmp.write(payload)
        try:
            Path(tmp.name).replace(self.path)
        finally:
            Path(tmp.name).unlink(missing_ok=True)


def _bar(done: int, total: int, width: int = 14) -> str:
    if total == 0:
        return "░" * width
    filled = round(width * done / total)
    return "█" * filled + "░" * (width - filled)


def render_map(languages: list[Language], progress: ProgressStore) -> str:
    lines: list[str] = ["# 🗺️ 复健进度地图", ""]
    passed = progress.passed_ids()
    for lang in languages:
        lessons = lang.lessons
        total = len(lessons)
        done = sum(1 for l in lessons if l.id in passed)
        pct = round(100 * done / total) if total else 0
        lines.append(f"## {lang.name}  ({done}/{total}, {pct}%)  {_bar(done, total)}")
        lines.append("")
        # group by track in recommended order
        ordered = recommended_order(lessons)
        for lesson in ordered:
            box = "[x]" if lesson.id in passed else "[ ]"
            status = "✓" if lesson.id in passed else (
                "🔒" if any(p not in passed for p in lesson.prerequisites) else "⏳"
            )
            prereq = f"  前置: {', '.join(lesson.prerequisites)}" if lesson.prerequisites else ""
            lines.append(f"- {box} {lesson.dir} {lesson.title} [{lesson.introduced}] {status}{prereq}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

"""Execute a language's configured build/test commands."""
from __future__ import annotations

import subprocess
from pathlib import Path

from track.model import Language, Lesson

_PLACEHOLDERS = ("{lesson_dir}", "{lesson_id}")


def substitute(template: str, lesson: Lesson) -> str:
    return (
        template.replace("{lesson_dir}", lesson.dir)
        .replace("{lesson_id}", lesson.id)
        .strip()
    )


class Runner:
    def __init__(self, run=subprocess.run) -> None:
        self._run = run

    def _exec(self, cmd: str, cwd: Path) -> bool:
        if not cmd:
            return True
        proc = self._run(cmd, shell=True, cwd=str(cwd), capture_output=True, text=True)
        return getattr(proc, "returncode", 1) == 0

    def build(self, language: Language) -> bool:
        root = language.root
        build_dir = root / "build"
        if not build_dir.exists():
            if not self._exec(language.config.get("configure_cmd", ""), root):
                return False
        return self._exec(language.config.get("build_cmd", ""), root)

    def run_test(self, language: Language, lesson: Lesson) -> bool:
        cmd = substitute(language.config.get("test_cmd", ""), lesson)
        return self._exec(cmd, language.root)

    def validate(self, language: Language) -> dict[str, bool]:
        if not self.build(language):
            return {lesson.id: False for lesson in language.lessons}
        return {lesson.id: self.run_test(language, lesson) for lesson in language.lessons}

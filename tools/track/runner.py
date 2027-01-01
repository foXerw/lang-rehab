"""Run one lesson at a time. Only repository configuration supplies argv."""
from __future__ import annotations

import os
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass, replace
from importlib.util import find_spec
from pathlib import Path

from track.model import Language, Lesson


@dataclass(frozen=True)
class Result:
    phase: str
    ok: bool
    output: str = ""

    @property
    def graded(self) -> bool:
        return self.phase == "test"


def substitute(template: str, lesson: Lesson) -> str:
    return (template.replace("{lesson_dir}", lesson.dir)
            .replace("{lesson_id}", lesson.id)
            .replace("{exe}", ".exe" if os.name == "nt" else "")
            .strip())


def executable(name: str) -> str | None:
    if name == "python":
        return sys.executable
    path = shutil.which(name)
    if name == "bash" and os.name == "nt":
        # The legacy System32 launcher may open an interactive WSL installer.
        if path and Path(path).parent.name.lower() != "system32":
            return path
        git = shutil.which("git")
        if git:
            bash = Path(git).parent.parent / "bin" / "bash.exe"
            if bash.is_file():
                return str(bash)
        return None
    return path


def missing_tools(lang: Language) -> list[str]:
    missing = []
    for name in lang.config.get("requires", []):
        if name in {"pytest", "sqlite3"}:
            if find_spec(name) is None:
                missing.append("pytest (python -m pip install pytest)" if name == "pytest"
                               else "sqlite3 (请使用带 SQLite 支持的 Python)")
        elif not executable(name):
            missing.append(name)
    return missing


def stage_answer(lang: Language, lesson: Lesson, workspace: Path, code: str | None) -> Language:
    """Mirror only this lesson's inputs, never overwrite the course or an IDE edit."""
    root = workspace / lang.key
    dest = root / "lessons" / lesson.dir
    dest.mkdir(parents=True, exist_ok=True)
    source = next(lesson.path.glob("exercise.*"))
    answer = dest / source.name
    if code is not None:
        answer.write_text(code.replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    elif not answer.is_file():
        raise FileNotFoundError("没有网页提交记录，请先在训练页运行一次。")
    test = lesson.path / ("test" + source.suffix)
    refresh = not (dest / test.name).exists()
    for src in [test, *(lang.root / name for name in lang.config.get("files", []))]:
        target = root / src.relative_to(lang.root)
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists() or src.read_bytes() != target.read_bytes():
            shutil.copyfile(src, target)
            refresh |= src != test
    # New CMake targets must be discovered before the first build.
    config = {**lang.config, "reconfigure": refresh and lang.config.get("configure_on_change")}
    # Timestamps alone are insufficient for Python bytecode on rapid resubmits.
    for cache in dest.glob("__pycache__/exercise.*.pyc"):
        cache.unlink()
    return replace(lang, root=root, config=config)


class Runner:
    def __init__(self, run=subprocess.run) -> None:
        self._run = run

    def _exec(self, cmd: str, cwd: Path, phase: str, lesson: Lesson | None) -> Result:
        argv = shlex.split(cmd)
        if not argv:
            return Result(phase, True)
        if lesson:
            argv = [substitute(token, lesson) for token in argv]
        if argv[0].startswith("./"):
            argv[0] = str(cwd / argv[0])
        else:
            argv[0] = executable(argv[0]) or argv[0]
        try:
            proc = self._run(
                argv, cwd=str(cwd), capture_output=True, text=True, encoding="utf-8",
                errors="replace", timeout=60 if phase == "test" else 180,
                stdin=subprocess.DEVNULL,
                env={**os.environ, "PYTHONUTF8": "1", "DOTNET_CLI_UI_LANGUAGE": "en-US"},
            )
        except subprocess.TimeoutExpired:
            return Result("timeout", False, "执行超时，请检查循环、等待条件或依赖下载。")
        except OSError as exc:
            return Result("environment", False, f"无法启动 {argv[0]}：{exc}")
        output = (proc.stdout + "\n" + proc.stderr).strip()
        if len(output) > 12000:
            output = output[:1500] + "\n…\n" + output[-10500:]
        return Result(phase, proc.returncode == 0, output)

    def _build(self, lang: Language, lesson: Lesson | None) -> Result:
        cfg = lang.config
        if not cfg.get("build_cmd"):
            return Result("build", True)
        marker = lang.root / cfg.get("configure_marker", "build")
        inputs = (lang.root / name for name in cfg.get("files", []))
        if cfg.get("reconfigure") or not marker.exists() or any(
            src.stat().st_mtime > marker.stat().st_mtime for src in inputs
        ):
            result = self._exec(cfg.get("configure_cmd", ""), lang.root, "configure", lesson)
            if not result.ok:
                return result
        (lang.root / "build").mkdir(exist_ok=True)
        return self._exec(cfg["build_cmd"], lang.root, "build", lesson)

    def _test(self, lang: Language, lesson: Lesson) -> Result:
        cmd = lang.config.get("test_cmd", "")
        if not cmd.strip():
            raise SystemExit(f"language {lang.key}: test_cmd is not configured")
        result = self._exec(cmd, lang.root, "test", lesson)
        marker = lang.config.get("pass_marker")
        if result.ok and lang.key == "rust" and "running 0 tests" in result.output:
            return Result("environment", False, "没有运行任何 Rust 测试，请检查 test.rs。")
        if result.ok and marker and marker not in result.output.splitlines():
            return Result("test", False, "测试未报告完成，请检查异步任务和断言。")
        return result

    def check(self, lang: Language, lesson: Lesson) -> Result:
        if not lang.config.get("test_cmd", "").strip():
            return Result("environment", False, f"{lang.key} 缺少 test_cmd 配置。")
        missing = missing_tools(lang)
        if missing:
            return Result("environment", False, "缺少依赖：" + ", ".join(missing))
        build = self._build(lang, lesson)
        return self._test(lang, lesson) if build.ok else build

    def build(self, language: Language, lesson: Lesson | None = None) -> bool:
        if lesson is None and "{lesson_dir}" in language.config.get("build_cmd", ""):
            return all(self._build(language, item).ok for item in language.lessons)
        return self._build(language, lesson).ok

    def run_test(self, language: Language, lesson: Lesson) -> bool:
        return self._test(language, lesson).ok

    def validate(self, language: Language) -> dict[str, bool]:
        return {item.id: self.check(language, item).ok for item in language.lessons}

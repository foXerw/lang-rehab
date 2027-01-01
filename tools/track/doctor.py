"""Report the local toolchain, optionally exercising the real lesson pipeline."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from track.model import Language
from track.runner import Runner, executable, stage_answer
from track.workbench import lesson_data


def _version(name: str) -> str:
    if name == "python":
        return sys.version.split()[0]
    if name in {"pytest", "sqlite3"}:
        attr = "sqlite_version" if name == "sqlite3" else "__version__"
        argv = [sys.executable, "-c", f"import {name}; print({name}.{attr})"]
    else:
        path = executable(name)
        if not path:
            raise ValueError("未找到命令")
        flag = {"go": "version", "java": "-version", "javac": "-version"}.get(name, "--version")
        argv = [path, flag]

    def read(args: list[str]) -> str:
        proc = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                              encoding="utf-8", errors="replace", timeout=8)
        output = (proc.stdout + "\n" + proc.stderr).strip()
        if proc.returncode:
            detail = output.splitlines()[-1][:240] if output else "命令执行失败"
            raise ValueError(f"{detail}（退出码 {proc.returncode}）")
        return output

    output = read(argv)
    if name == "dotnet" and not re.search(r"^Microsoft\.NETCore\.App 8\.", read([path, "--list-runtimes"]), re.M):
        raise ValueError("未找到 .NET 8 运行时")
    match = re.search(r"\d+\.\d+(?:\.\d+)*", output)
    if not match:
        raise ValueError("无法识别版本")
    return match[0]


def diagnose(lang: Language, *, full: bool = False) -> dict:
    """Never run the learner's exercise or draft. Only use a shipped example."""
    versions, issues = [], []
    minimum = lang.config.get("minimum", {})
    for name in dict.fromkeys([*lang.config.get("requires", []), *minimum]):
        try:
            version = _version(name)
            versions.append(f"{name} {version}")
            required = minimum.get(name)
            if required and list(map(int, version.split("."))) < list(map(int, required.split("."))):
                issues.append(f"{name} 需要 {required} 或更新版本")
        except subprocess.TimeoutExpired:
            issues.append(f"{name} 检查超时")
        except (OSError, ValueError) as exc:
            issues.append(f"{name} · {exc}")

    if full and not issues:
        try:
            if not lang.lessons:
                raise ValueError("没有可用于试运行的课程")
            lesson = lang.lessons[0]
            example = lesson_data(lesson)["example"]
            work = lang.root.parents[1] / ".rehab"
            work.mkdir(exist_ok=True)
            with TemporaryDirectory(prefix="doctor-", dir=work) as tmp:
                project = stage_answer(lang, lesson, Path(tmp), example)
                result = Runner().check(project, lesson)
                if not result.ok:
                    issues.append(f"[{result.phase}] {result.output[-2000:] or '试运行未通过'}")
        except (OSError, ValueError) as exc:
            issues.append(str(exc))

    return dict(key=lang.key, ok=not issues, full=full, versions=versions,
                issues=issues, hint=lang.config.get("setup", "请检查依赖和 PATH。"))

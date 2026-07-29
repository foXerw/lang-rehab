# lang-rehab Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ship a working `track` CLI that lists/runs/validates/maps C++ lessons through a dependency graph, plus the C++ project skeleton (CMake + vendored doctest, C++20) and 2 real end-to-end lessons proving the whole loop, the full 58-lesson roadmap spine, and authoring docs.

**Architecture:** A Python CLI (`tools/track/`, stdlib-only) is driven entirely by per-language `track.toml` config — it discovers lessons, parses static `meta.toml`, builds a prerequisite graph, runs the language's build/test commands, and maintains dynamic `progress.json` / generates `progress.md`. The C++ side is one CMake project under `languages/cpp/` that turns each lesson directory into a CTest target.

**Tech Stack:** Python 3.11+ (`tomllib`, `argparse`, `subprocess`, `json`), pytest (dev-only), CMake ≥ 3.20, C++20, doctest 2.4.11 (vendored single header), CTest.

## Global Constraints

- Python **3.11+**, runtime tool uses **standard library only** (no third-party runtime deps; `pytest` is dev-only).
- C++ compile target **C++20** (`CMAKE_CXX_STANDARD 20`, `STANDARD_REQUIRED ON`, `EXTENSIONS OFF`).
- Compiler warnings **`-Wall -Wextra -Wpedantic`** on GCC/Clang (via CMake generator expression; MSVC tolerant).
- Test framework **doctest 2.4.11**, vendored as a single header at `languages/cpp/third_party/doctest/doctest.h` (offline builds; no FetchContent).
- Lesson directory names match **`[0-9A-Za-z-]+`** (no spaces, no regex metacharacters — they are used verbatim as CTest `-R` patterns and filesystem paths).
- Lesson id format **`<lang>/<track>/<slug>`** (stable, unique, the dependency-graph node and progress key).
- **Static/dynamic separation:** `meta.toml` is read-only to the tool (never auto-rewritten); all dynamic state lives in root `progress.json`.
- Commits: conventional-commit messages, end with `Co-Authored-By: Claude <noreply@anthropic.com>`.
- Repo root is `D:/code/20260729`; remote `origin` = `https://github.com/foXerw/lang-rehab.git`, default branch `main`.

## File Structure

```
lang-rehab/
├─ pyproject.toml                      # T1: package def, `track` console script, pytest config
├─ tools/
│  └─ track/
│     ├─ __init__.py                   # T1: version
│     ├─ __main__.py                   # T6: argparse CLI wiring
│     ├─ model.py                      # T2: Language/Lesson dataclasses, discovery
│     ├─ graph.py                      # T3: topo order, unlocked, next
│     ├─ runner.py                     # T4: substitute, build, validate
│     └─ report.py                     # T5: ProgressStore, render_map
├─ tests/
│  ├─ conftest.py                      # T2: fixtures path helper
│  ├─ fixtures/repo/                   # T2: miniature fake repo
│  │  └─ languages/fake/{track.toml, lessons/01-one/meta.toml, lessons/02-two/meta.toml}
│  ├─ test_model.py                    # T2
│  ├─ test_graph.py                    # T3
│  ├─ test_runner.py                   # T4
│  ├─ test_report.py                   # T5
│  └─ test_cli.py                      # T6
├─ languages/cpp/
│  ├─ track.toml                       # T7
│  ├─ CMakeLists.txt                   # T7
│  ├─ third_party/doctest/doctest.h    # T7: vendored
│  └─ lessons/
│     ├─ 01-basics-hello/{meta,README,example.cpp,exercise.cpp,test.cpp}   # T8
│     └─ 02-basics-types/{...}                                             # T9
├─ docs/
│  ├─ roadmap.md                       # T10: full 58-lesson spine
│  └─ superpowers/{plans,specs}/       # existing
├─ progress.json                       # T5/T8: tool-maintained
└─ progress.md                         # T5/T9: tool-generated
```

---

### Task 1: Python package + pytest harness

**Files:**
- Create: `pyproject.toml`
- Create: `tools/track/__init__.py`
- Create: `tools/track/__main__.py` (placeholder)
- Create: `tests/test_smoke.py`
- Test: `tests/test_smoke.py`

**Interfaces:**
- Produces: importable package `track`; console script `track`; `main(argv)` not yet implemented (T6).

- [ ] **Step 1: Write the failing test**

Create `tests/test_smoke.py`:

```python
import subprocess
import sys


def test_package_imports():
    import track
    assert track.__version__ == "0.1.0"


def test_console_help_exits_zero():
    # __main__ may not have subcommands yet; --help must still exit 0.
    proc = subprocess.run(
        [sys.executable, "-m", "track", "--help"], capture_output=True, text=True
    )
    assert proc.returncode == 0
    assert "usage" in proc.stdout.lower()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_smoke.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'track'` (package not created / not installed).

- [ ] **Step 3: Write minimal implementation**

Create `pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "lang-rehab-track"
version = "0.1.0"
description = "Progressive language-rehab curriculum runner"
requires-python = ">=3.11"

[project.scripts]
track = "track.__main__:main"

[project.optional-dependencies]
dev = ["pytest>=7"]

[tool.setuptools]
package-dir = { "" = "tools" }

[tool.setuptools.packages.find]
where = ["tools"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

Create `tools/track/__init__.py`:

```python
__version__ = "0.1.0"
```

Create `tools/track/__main__.py` (placeholder; full CLI wired in T6):

```python
import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="track",
        description="Progressive language-rehab curriculum runner.",
    )
    parser.parse_args(argv)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pip install -e ".[dev]"` then `python -m pytest tests/test_smoke.py -v`
Expected: PASS (both tests).

- [ ] **Step 5: Commit**

```bash
git add pyproject.toml tools/ tests/
git commit -m "feat(tool): python package skeleton with track console script

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 2: Model — discover languages and lessons

**Files:**
- Create: `tools/track/model.py`
- Create: `tests/conftest.py`
- Create: `tests/fixtures/repo/languages/fake/track.toml`
- Create: `tests/fixtures/repo/languages/fake/lessons/01-one/meta.toml`
- Create: `tests/fixtures/repo/languages/fake/lessons/02-two/meta.toml`
- Create: `tests/test_model.py`
- Test: `tests/test_model.py`

**Interfaces:**
- Produces:
  - `Language` dataclass: fields `key: str`, `name: str`, `config: dict`, `root: Path`, `lessons: list[Lesson]`
  - `Lesson` dataclass: fields `id, title, track: str`, `order: int`, `prerequisites: list[str]`, `introduced, objective: str`, `tags: list[str]`, `dir: str` (lesson dir basename), `lang: str`, `path: Path`
  - `find_repo_root(start: Path) -> Path` — walks up until a dir contains `languages/`
  - `discover_languages(root: Path) -> list[Language]` — one per `languages/*/track.toml`
  - `discover_lessons(language: Language) -> list[Lesson]` — glob `lesson_glob` (default `lessons/*/`) under the language root, parse each `meta.toml`
- Consumes: none (foundation).

- [ ] **Step 1: Create fixture files (test data)**

`tests/fixtures/repo/languages/fake/track.toml`:

```toml
name = "Fake"
configure_cmd = "python -c \"import sys; sys.exit(0)\""
build_cmd = "python -c \"import sys; sys.exit(0)\""
test_cmd = "python -c \"import sys; sys.exit(0)\""
lesson_glob = "lessons/*/"
```

`tests/fixtures/repo/languages/fake/lessons/01-one/meta.toml`:

```toml
id = "fake/alpha/one"
title = "Lesson One"
track = "alpha"
order = 1
prerequisites = []
introduced = "fake1"
tags = ["a"]
objective = "first lesson"
```

`tests/fixtures/repo/languages/fake/lessons/02-two/meta.toml`:

```toml
id = "fake/alpha/two"
title = "Lesson Two"
track = "alpha"
order = 2
prerequisites = ["fake/alpha/one"]
introduced = "fake1"
tags = ["b"]
objective = "second lesson, depends on one"
```

`tests/conftest.py`:

```python
from pathlib import Path

import pytest


@pytest.fixture
def fixtures_repo() -> Path:
    return Path(__file__).parent / "fixtures" / "repo"
```

- [ ] **Step 2: Write the failing test**

`tests/test_model.py`:

```python
from pathlib import Path

from track.model import (
    Language,
    Lesson,
    discover_languages,
    discover_lessons,
    find_repo_root,
)


def test_find_repo_root(fixtures_repo):
    start = fixtures_repo / "languages" / "fake" / "lessons" / "01-one"
    assert find_repo_root(start) == fixtures_repo


def test_discover_languages(fixtures_repo):
    langs = discover_languages(fixtures_repo)
    assert len(langs) == 1
    lang = langs[0]
    assert isinstance(lang, Language)
    assert lang.key == "fake"
    assert lang.name == "Fake"
    assert lang.config["build_cmd"].startswith("python")
    assert lang.root == fixtures_repo / "languages" / "fake"


def test_discover_lessons(fixtures_repo):
    lang = discover_languages(fixtures_repo)[0]
    lessons = discover_lessons(lang)
    assert len(lessons) == 2
    by_id = {l.id: l for l in lessons}
    one = by_id["fake/alpha/one"]
    assert isinstance(one, Lesson)
    assert one.title == "Lesson One"
    assert one.track == "alpha"
    assert one.order == 1
    assert one.prerequisites == []
    assert one.dir == "01-one"
    assert one.lang == "fake"
    assert one.introduced == "fake1"
    two = by_id["fake/alpha/two"]
    assert two.prerequisites == ["fake/alpha/one"]
    assert two.dir == "02-two"
```

- [ ] **Step 3: Run test to verify it fails**

Run: `python -m pytest tests/test_model.py -v`
Expected: FAIL — `ImportError: cannot import name 'Language' from 'track.model'` (module missing).

- [ ] **Step 4: Write minimal implementation**

`tools/track/model.py`:

```python
"""Discovery and parsing of languages and lessons."""
from __future__ import annotations

import tomllib
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Lesson:
    id: str
    title: str
    track: str
    order: int
    prerequisites: list[str]
    introduced: str
    objective: str
    tags: list[str]
    dir: str          # lesson directory basename, e.g. "01-basics-hello"
    lang: str         # language key, e.g. "cpp"
    path: Path        # absolute path to the lesson directory


@dataclass
class Language:
    key: str          # directory name under languages/, e.g. "cpp"
    name: str         # human-friendly name from track.toml
    config: dict      # parsed track.toml
    root: Path        # absolute path to languages/<key>
    lessons: list[Lesson] = field(default_factory=list)


def find_repo_root(start: Path) -> Path:
    """Walk up from `start` until a directory containing `languages/` is found."""
    start = Path(start).resolve()
    for candidate in [start, *start.parents]:
        if (candidate / "languages").is_dir():
            return candidate
    raise FileNotFoundError(f"No repo root (directory with languages/) above {start}")


def _read_toml(path: Path) -> dict:
    with open(path, "rb") as fh:
        return tomllib.load(fh)


def discover_lessons(language: Language) -> list[Lesson]:
    """Glob lessons under the language root and parse each meta.toml."""
    root = language.root
    glob_pat = language.config.get("lesson_glob", "lessons/*/")
    lessons: list[Lesson] = []
    for lesson_dir in sorted(root.glob(glob_pat)):
        meta_path = lesson_dir / "meta.toml"
        if not meta_path.is_file():
            continue
        meta = _read_toml(meta_path)
        lessons.append(
            Lesson(
                id=meta["id"],
                title=meta["title"],
                track=meta["track"],
                order=int(meta.get("order", 0)),
                prerequisites=list(meta.get("prerequisites", [])),
                introduced=meta.get("introduced", ""),
                objective=meta.get("objective", ""),
                tags=list(meta.get("tags", [])),
                dir=lesson_dir.name,
                lang=language.key,
                path=lesson_dir.resolve(),
            )
        )
    return lessons


def discover_languages(root: Path) -> list[Language]:
    """Discover one Language per languages/*/track.toml."""
    languages_root = Path(root) / "languages"
    if not languages_root.is_dir():
        return []
    langs: list[Language] = []
    for lang_dir in sorted(languages_root.iterdir()):
        if not lang_dir.is_dir():
            continue
        cfg_path = lang_dir / "track.toml"
        if not cfg_path.is_file():
            continue
        config = _read_toml(cfg_path)
        lang = Language(
            key=lang_dir.name,
            name=config.get("name", lang_dir.name),
            config=config,
            root=lang_dir.resolve(),
        )
        lang.lessons = discover_lessons(lang)
        langs.append(lang)
    return langs
```

- [ ] **Step 5: Run test to verify it passes**

Run: `python -m pytest tests/test_model.py -v`
Expected: PASS (3 tests).

- [ ] **Step 6: Commit**

```bash
git add tools/track/model.py tests/
git commit -m "feat(tool): language and lesson discovery model

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 3: Graph — order, unlock, next

**Files:**
- Create: `tools/track/graph.py`
- Create: `tests/test_graph.py`
- Test: `tests/test_graph.py`

**Interfaces:**
- Consumes: `Lesson` from T2.
- Produces:
  - `recommended_order(lessons: list[Lesson]) -> list[Lesson]` — topological sort by `prerequisites`, tie-broken by `(track, order, dir)`; raises `ValueError` on a prerequisite cycle or a missing prerequisite id.
  - `is_unlocked(lesson: Lesson, passed_ids: set[str]) -> bool` — all prerequisites are in `passed_ids`.
  - `next_lesson(lessons: list[Lesson], passed_ids: set[str]) -> Lesson | None` — first lesson in recommended order that is not passed and is unlocked.

- [ ] **Step 1: Write the failing test**

`tests/test_graph.py`:

```python
import pytest

from track.graph import is_unlocked, next_lesson, recommended_order
from track.model import Lesson


def L(id, prereqs=(), order=0, track="t", dir=None):
    return Lesson(
        id=id, title=id, track=track, order=order, prerequisites=list(prereqs),
        introduced="x", objective="", tags=[], dir=dir or id, lang="x", path=None,
    )


def test_recommended_order_respects_prereqs():
    a = L("a")
    b = L("b", prereqs=["a"])
    c = L("c", prereqs=["b"])
    ordered = [l.id for l in recommended_order([c, b, a])]
    assert ordered == ["a", "b", "c"]


def test_recommended_order_tiebreak():
    a = L("a", order=2, dir="02-a")
    b = L("b", order=1, dir="01-b")
    ordered = [l.id for l in recommended_order([a, b])]
    assert ordered == ["b", "a"]


def test_recommended_order_cycle_raises():
    a = L("a", prereqs=["b"])
    b = L("b", prereqs=["a"])
    with pytest.raises(ValueError):
        recommended_order([a, b])


def test_recommended_order_missing_prereq_raises():
    a = L("a", prereqs=["nope"])
    with pytest.raises(ValueError):
        recommended_order([a])


def test_is_unlocked():
    a = L("a")
    b = L("b", prereqs=["a"])
    assert is_unlocked(a, set()) is True
    assert is_unlocked(b, set()) is False
    assert is_unlocked(b, {"a"}) is True


def test_next_lesson_skips_locked_and_passed():
    a = L("a")
    b = L("b", prereqs=["a"])
    c = L("c", prereqs=["b"])
    # nothing passed -> next is a
    assert next_lesson([a, b, c], set()).id == "a"
    # a passed -> b unlocked, next is b
    assert next_lesson([a, b, c], {"a"}).id == "b"
    # a and b passed -> c
    assert next_lesson([a, b, c], {"a", "b"}).id == "c"
    # all passed -> None
    assert next_lesson([a, b, c], {"a", "b", "c"}) is None
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_graph.py -v`
Expected: FAIL — `ImportError: cannot import name 'recommended_order'`.

- [ ] **Step 3: Write minimal implementation**

`tools/track/graph.py`:

```python
"""Dependency-graph algorithms over lessons."""
from __future__ import annotations

from track.model import Lesson


def recommended_order(lessons: list[Lesson]) -> list[Lesson]:
    """Topologically sort lessons by prerequisites; tie-break by (track, order, dir)."""
    by_id = {l.id: l for l in lessons}
    # Validate prerequisite references.
    for lesson in lessons:
        for prereq in lesson.prerequisites:
            if prereq not in by_id:
                raise ValueError(f"{lesson.id}: unknown prerequisite {prereq!r}")

    visited: dict[str, int] = {}  # id -> 0 visiting, 1 done
    order: list[Lesson] = []

    def key(lesson: Lesson):
        return (lesson.track, lesson.order, lesson.dir)

    sorted_lessons = sorted(lessons, key=key)

    def visit(node: Lesson, stack: list[str]):
        state = visited.get(node.id)
        if state == 1:
            return
        if state == 0:
            cycle = " -> ".join(stack + [node.id])
            raise ValueError(f"prerequisite cycle: {cycle}")
        visited[node.id] = 0
        for prereq_id in node.prerequisites:
            visit(by_id[prereq_id], stack + [node.id])
        visited[node.id] = 1
        order.append(node)

    for lesson in sorted_lessons:
        visit(lesson, [])

    return order


def is_unlocked(lesson: Lesson, passed_ids: set[str]) -> bool:
    return all(p in passed_ids for p in lesson.prerequisites)


def next_lesson(lessons: list[Lesson], passed_ids: set[str]) -> Lesson | None:
    for lesson in recommended_order(lessons):
        if lesson.id not in passed_ids and is_unlocked(lesson, passed_ids):
            return lesson
    return None
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_graph.py -v`
Expected: PASS (6 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/track/graph.py tests/test_graph.py
git commit -m "feat(tool): prerequisite graph (order, unlock, next)

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 4: Runner — build and validate via configured commands

**Files:**
- Create: `tools/track/runner.py`
- Create: `tests/test_runner.py`
- Test: `tests/test_runner.py`

**Interfaces:**
- Consumes: `Language`, `Lesson` from T2; `track.toml` keys `configure_cmd`, `build_cmd`, `test_cmd` (each may contain `{lesson_dir}` and `{lesson_id}` placeholders).
- Produces:
  - `substitute(template: str, lesson: Lesson) -> str` — replace `{lesson_dir}` / `{lesson_id}`.
  - `class Runner` with `__init__(self, run=subprocess.run)` (injectable for tests):
    - `build(language: Language) -> bool` — if `languages/<key>/build/` absent, run `configure_cmd`; then run `build_cmd`. Returns True iff both exit 0.
    - `run_test(language: Language, lesson: Lesson) -> bool` — run substituted `test_cmd`, return exit code == 0.
    - `validate(language: Language) -> dict[str, bool]` — `build` once, then map each `lesson.id -> run_test(...)`.

- [ ] **Step 1: Write the failing test**

`tests/test_runner.py`:

```python
import subprocess
from types import SimpleNamespace

from track.model import discover_languages
from track.runner import Runner, substitute


def _fake_run(returncode=0):
    """Return a subprocess.run replacement that records invocations."""
    calls = []

    def run(cmd, **kwargs):
        calls.append(cmd)
        return SimpleNamespace(returncode=returncode, stdout="", stderr="")

    return run, calls


def _lang(fixtures_repo):
    return discover_languages(fixtures_repo)[0]


def test_substitute():
    from track.model import Lesson
    lesson = Lesson(
        id="cpp/basics/hello", title="t", track="basics", order=1,
        prerequisites=[], introduced="cpp98", objective="", tags=[],
        dir="01-basics-hello", lang="cpp", path=None,
    )
    assert substitute("ctest -R {lesson_dir}", lesson) == "ctest -R 01-basics-hello"
    assert substitute("echo {lesson_id}", lesson) == "echo cpp/basics/hello"


def test_build_runs_configure_then_build(fixtures_repo, tmp_path, monkeypatch):
    # point the language root into a tmp copy so build/ existence is controlled
    lang = _lang(fixtures_repo)
    lang.root = tmp_path  # no build/ dir yet -> configure must run
    run, calls = _fake_run(0)
    r = Runner(run=run)
    assert r.build(lang) is True
    assert len(calls) == 2
    assert "configure_cmd" not in calls[0]  # actual command text from track.toml
    assert calls[0].startswith("python") and calls[1].startswith("python")


def test_build_skips_configure_when_build_dir_exists(fixtures_repo, tmp_path):
    lang = _lang(fixtures_repo)
    lang.root = tmp_path
    (tmp_path / "build").mkdir()
    run, calls = _fake_run(0)
    r = Runner(run=run)
    assert r.build(lang) is True
    assert len(calls) == 1  # only build_cmd


def test_validate_maps_each_lesson(fixtures_repo, tmp_path):
    lang = _lang(fixtures_repo)
    lang.root = tmp_path
    (tmp_path / "build").mkdir()
    run, _ = _fake_run(0)
    r = Runner(run=run)
    result = r.validate(lang)
    assert set(result.keys()) == {l.id for l in lang.lessons}
    assert all(result.values())


def test_validate_propagates_failure(fixtures_repo, tmp_path):
    lang = _lang(fixtures_repo)
    lang.root = tmp_path
    (tmp_path / "build").mkdir()
    run, _ = _fake_run(1)  # every command fails
    r = Runner(run=run)
    result = r.validate(lang)
    assert not any(result.values())
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_runner.py -v`
Expected: FAIL — `ImportError: cannot import name 'Runner'`.

- [ ] **Step 3: Write minimal implementation**

`tools/track/runner.py`:

```python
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
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_runner.py -v`
Expected: PASS (5 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/track/runner.py tests/test_runner.py
git commit -m "feat(tool): build/test runner driven by track.toml

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 5: Report — progress store and learning map

**Files:**
- Create: `tools/track/report.py`
- Create: `tests/test_report.py`
- Test: `tests/test_report.py`

**Interfaces:**
- Consumes: `Language`, `Lesson` from T2; `recommended_order` from T3.
- Produces:
  - `class ProgressStore`:
    - `__init__(self, path: Path)`; loads existing JSON or `{}`.
    - `record(lesson_id: str, passed: bool, last_run: str, manual: str | None = None) -> None` — upsert entry; if `manual` is None keep existing.
    - `is_done(lesson_id: str) -> bool` — `tests_passed and manual != "skipped"`.
    - `passed_ids() -> set[str]`
    - `save() -> None`
  - `render_map(languages: list[Language], progress: ProgressStore) -> str` — Markdown learning map (totals bar + per-track sections with checkboxes, `[cppXX]`, ✓/⏳ and locked markers).

- [ ] **Step 1: Write the failing test**

`tests/test_report.py`:

```python
from track.model import Language, Lesson
from track.report import ProgressStore, render_map


def _lesson(id, track="basics", order=1, prereqs=(), introduced="cpp98", dir=None):
    return Lesson(
        id=id, title=id, track=track, order=order, prerequisites=list(prereqs),
        introduced=introduced, objective="", tags=[], dir=dir or id, lang="cpp", path=None,
    )


def _lang(lessons):
    return Language(key="cpp", name="C++", config={}, root=None, lessons=lessons)


def test_progress_roundtrip_and_done(tmp_path):
    p = ProgressStore(tmp_path / "progress.json")
    p.record("cpp/basics/hello", passed=True, last_run="2026-07-29T20:00:00Z")
    assert p.is_done("cpp/basics/hello") is True
    assert "cpp/basics/hello" in p.passed_ids()
    p.save()
    assert (tmp_path / "progress.json").is_file()

    p2 = ProgressStore(tmp_path / "progress.json")
    assert p2.is_done("cpp/basics/hello") is True


def test_not_done_when_failed_or_skipped(tmp_path):
    p = ProgressStore(tmp_path / "progress.json")
    p.record("a", passed=False, last_run="t")
    assert p.is_done("a") is False
    p.record("b", passed=True, last_run="t", manual="skipped")
    assert p.is_done("b") is False


def test_render_map_contains_totals_and_lessons(tmp_path):
    lessons = [
        _lesson("cpp/basics/hello", order=1, dir="01-hello"),
        _lesson("cpp/basics/types", order=2, prereqs=["cpp/basics/hello"], introduced="cpp11", dir="02-types"),
    ]
    lang = _lang(lessons)
    p = ProgressStore(tmp_path / "progress.json")
    p.record("cpp/basics/hello", passed=True, last_run="t")
    out = render_map([lang], p)
    assert "C++" in out
    assert "1/2" in out            # totals
    assert "01-hello" in out and "02-types" in out
    assert "[cpp98]" in out and "[cpp11]" in out
    assert "✓" in out              # hello done
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_report.py -v`
Expected: FAIL — `ImportError: cannot import name 'ProgressStore'`.

- [ ] **Step 3: Write minimal implementation**

`tools/track/report.py`:

```python
"""Progress persistence and learning-map rendering."""
from __future__ import annotations

import json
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
        self.path.write_text(json.dumps(self.data, indent=2, ensure_ascii=False), encoding="utf-8")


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
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_report.py -v`
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/track/report.py tests/test_report.py
git commit -m "feat(tool): progress store and learning-map renderer

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 6: CLI wiring — list / next / run / validate / progress / map

**Files:**
- Modify: `tools/track/__main__.py`
- Create: `tests/test_cli.py`
- Test: `tests/test_cli.py`

**Interfaces:**
- Consumes: `model` (T2), `graph` (T3), `runner.Runner` (T4), `report` (T5).
- Produces: `main(argv: list[str] | None = None) -> int` dispatching subcommands; `track` console script invokes it.
- Resolution rule: `--lang <key>` selects a language; if omitted and exactly one language exists it is inferred; otherwise commands error with a "specify --lang" message. `list`/`validate`/`progress`/`map` are aggregate (act on the resolved language); `next`/`run` require a resolved language.

- [ ] **Step 1: Write the failing test**

`tests/test_cli.py`:

```python
from track.__main__ import main


def test_list_outputs_lessons_in_order(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["list", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 0
    assert out.index("01-one") < out.index("02-two")
    assert "Lesson One" in out and "Lesson Two" in out


def test_next_picks_first_unlocked(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["next", "--lang", "fake"])
    assert rc == 0
    assert "01-one" in capsys.readouterr().out


def test_run_reports_result(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["run", "--lang", "fake", "01-one"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "PASS" in out or "FAIL" in out


def test_map_writes_progress_md(fixtures_repo, monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["map"])
    assert rc == 0
    assert (fixtures_repo / "progress.md").is_file()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m pytest tests/test_cli.py -v`
Expected: FAIL — `list` subcommand unknown (argparse error, rc != 0).

- [ ] **Step 3: Write minimal implementation**

Replace `tools/track/__main__.py`:

```python
"""track — progressive language-rehab curriculum runner."""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

from track.model import Language, discover_languages, find_repo_root
from track.graph import next_lesson, recommended_order
from track.report import ProgressStore, render_map
from track.runner import Runner


def _load(root: Path) -> list[Language]:
    return discover_languages(root)


def _resolve(langs: list[Language], key: str | None) -> Language:
    if key is not None:
        for lang in langs:
            if lang.key == key:
                return lang
        raise SystemExit(f"unknown language: {key!r}; have {[l.key for l in langs]}")
    if len(langs) == 1:
        return langs[0]
    raise SystemExit(f"specify --lang; available: {[l.key for l in langs]}")


def _find_lesson(lang: Language, query: str):
    for l in lang.lessons:
        if l.id == query or l.dir == query:
            return l
    raise SystemExit(f"unknown lesson: {query!r}")


def _now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def cmd_list(lang: Language, progress: ProgressStore) -> int:
    passed = progress.passed_ids()
    for lesson in recommended_order(lang.lessons):
        mark = "✓" if lesson.id in passed else ("🔒" if any(p not in passed for p in lesson.prerequisites) else "⏳")
        print(f"{mark} {lesson.dir}  {lesson.title}  [{lesson.introduced}]")
    return 0


def cmd_next(lang: Language, progress: ProgressStore) -> int:
    lesson = next_lesson(lang.lessons, progress.passed_ids())
    if lesson is None:
        print("🎉 全部完成！")
        return 0
    print(f"{lesson.dir}  {lesson.title}  [{lesson.introduced}]")
    print(f"   {lesson.objective}")
    return 0


def cmd_run(runner: Runner, lang: Language, query: str) -> int:
    lesson = _find_lesson(lang, query)
    runner.build(lang)
    ok = runner.run_test(lang, lesson)
    print(f"{'PASS' if ok else 'FAIL'}  {lesson.dir}  {lesson.title}")
    return 0 if ok else 1


def cmd_validate(runner: Runner, lang: Language, progress: ProgressStore) -> int:
    results = runner.validate(lang)
    for lesson in recommended_order(lang.lessons):
        ok = results.get(lesson.id, False)
        progress.record(lesson.id, ok, _now())
        print(f"{'PASS' if ok else 'FAIL'}  {lesson.dir}  {lesson.title}")
    progress.save()
    done = sum(1 for v in results.values() if v)
    print(f"\n{done}/{len(results)} passed")
    return 0


def cmd_progress(lang: Language, progress: ProgressStore) -> int:
    passed = progress.passed_ids()
    total = len(lang.lessons)
    done = sum(1 for l in lang.lessons if l.id in passed)
    print(f"{lang.name}: {done}/{total} ({round(100 * done / total) if total else 0}%)")
    return 0


def cmd_map(root: Path, langs: list[Language], progress: ProgressStore) -> int:
    text = render_map(langs, progress)
    (root / "progress.md").write_text(text, encoding="utf-8")
    print(str(root / "progress.md"))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="track", description="Language-rehab curriculum runner.")
    parser.add_argument("--lang", default=None, help="language key (e.g. cpp)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="list lessons in recommended order")
    sub.add_parser("next", help="show the next unlocked, unfinished lesson")
    p_run = sub.add_parser("run", help="build and run one lesson's tests")
    p_run.add_argument("lesson", help="lesson id or dir name")
    sub.add_parser("validate", help="run all tests and update progress.json")
    sub.add_parser("progress", help="show progress summary")
    sub.add_parser("map", help="regenerate progress.md")

    args = parser.parse_args(argv)
    root = find_repo_root(Path.cwd())
    langs = _load(root)
    progress = ProgressStore(root / "progress.json")
    runner = Runner()

    if args.command == "map":
        return cmd_map(root, langs, progress)

    lang = _resolve(langs, args.lang)
    if args.command == "list":
        return cmd_list(lang, progress)
    if args.command == "next":
        return cmd_next(lang, progress)
    if args.command == "run":
        return cmd_run(runner, lang, args.lesson)
    if args.command == "validate":
        return cmd_validate(runner, lang, progress)
    if args.command == "progress":
        return cmd_progress(lang, progress)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m pytest tests/test_cli.py -v`
Expected: PASS (4 tests). Then run the full suite: `python -m pytest -v` → all green.

- [ ] **Step 5: Commit**

```bash
git add tools/track/__main__.py tests/test_cli.py
git commit -m "feat(tool): wire track CLI (list/next/run/validate/progress/map)

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 7: C++ project skeleton — CMake + vendored doctest + track.toml

**Files:**
- Create: `languages/cpp/track.toml`
- Create: `languages/cpp/CMakeLists.txt`
- Create: `languages/cpp/third_party/doctest/doctest.h` (downloaded)
- Test: manual build verification (`cmake` configure + build succeed with zero lessons).

**Interfaces:**
- Produces: a CMake project that, for each `lessons/<dir>/` containing `test.cpp`, creates executable `<dir>_test` and registers CTest test named `<dir>`; for `example.cpp` creates `<dir>_example`. Compiled with C++20 and `-Wall -Wextra -Wpedantic` (GCC/Clang).
- `track.toml` declares `configure_cmd`/`build_cmd`/`test_cmd` (the last substitutes `{lesson_dir}` as a verbatim CTest `-R` pattern — see Global Constraints on dir naming).

- [ ] **Step 1: Download the doctest single header**

Run:

```bash
mkdir -p languages/cpp/third_party/doctest
curl -L -o languages/cpp/third_party/doctest/doctest.h \
  https://raw.githubusercontent.com/doctest/doctest/v2.4.11/doctest/doctest.h
```

Verify: `test -s languages/cpp/third_party/doctest/doctest.h && head -1 languages/cpp/third_party/doctest/doctest.h` should show the doctest header comment (a non-empty file ~7000+ lines). If offline, manually obtain doctest 2.4.11's `doctest.h` and place it at that path.

- [ ] **Step 2: Create `languages/cpp/track.toml`**

```toml
name = "C++"
std_default = "c++20"
configure_cmd = "cmake -S . -B build"
build_cmd = "cmake --build build"
test_cmd = "ctest --test-dir build -R {lesson_dir} --output-on-failure"
lesson_glob = "lessons/*/"
```

- [ ] **Step 3: Create `languages/cpp/CMakeLists.txt`**

```cmake
cmake_minimum_required(VERSION 3.20)
project(lang_rehab_cpp CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Vendored doctest single header (interface include dir).
add_library(doctest INTERFACE)
target_include_directories(doctest INTERFACE ${CMAKE_CURRENT_SOURCE_DIR}/third_party/doctest)

enable_testing()

# Warning flags for GCC/Clang only; MSVC ignores (tolerant).
set(LR_WARN $<$<CXX_COMPILER_ID:GNU,Clang>:-Wall;-Wextra;-Wpedantic>)

file(GLOB LR_LESSON_DIRS RELATIVE ${CMAKE_CURRENT_SOURCE_DIR} CONFIGURE_DEPENDS "lessons/*")
foreach(dir ${LR_LESSON_DIRS})
    set(src ${CMAKE_CURRENT_SOURCE_DIR}/${dir})
    if(EXISTS ${src}/test.cpp)
        add_executable(${dir}_test ${src}/test.cpp)
        target_include_directories(${dir}_test PRIVATE ${src})
        target_link_libraries(${dir}_test PRIVATE doctest)
        target_compile_options(${dir}_test PRIVATE ${LR_WARN})
        add_test(NAME ${dir} COMMAND ${dir}_test)
    endif()
    if(EXISTS ${src}/example.cpp)
        add_executable(${dir}_example ${src}/example.cpp)
        target_include_directories(${dir}_example PRIVATE ${src})
        target_compile_options(${dir}_example PRIVATE ${LR_WARN})
    endif()
endforeach()
```

- [ ] **Step 4: Verify configure + build succeed (no lessons yet)**

Run:

```bash
cd languages/cpp
cmake -S . -B build
cmake --build build
cd ../..
```

Expected: configure and build both exit 0 (zero targets; possibly "No tests defined" — fine). If the compiler is MSVC, ensure the C++20 standard is selected (CMake handles via `CMAKE_CXX_STANDARD`).

- [ ] **Step 5: Commit**

```bash
git add languages/cpp/track.toml languages/cpp/CMakeLists.txt languages/cpp/third_party/
git commit -m "feat(cpp): CMake skeleton with vendored doctest (C++20)

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 8: Lesson 01 — Hello / main (end-to-end, ships as unsolved)

**Files:**
- Create: `languages/cpp/lessons/01-basics-hello/meta.toml`
- Create: `languages/cpp/lessons/01-basics-hello/README.md`
- Create: `languages/cpp/lessons/01-basics-hello/example.cpp`
- Create: `languages/cpp/lessons/01-basics-hello/exercise.cpp`
- Create: `languages/cpp/lessons/01-basics-hello/test.cpp`
- Test: build + `track run` shows RED (unsolved, as shipped); fill answer → GREEN; restore TODO before commit.

**Interfaces:**
- Produces: first real lesson proving the full loop; id `cpp/basics/hello`, dir `01-basics-hello`, no prerequisites.
- Note: `exercise.cpp` is committed with `// TODO` so the shipped state is intentionally red (the learner's starting point). `example.cpp` is a complete, runnable reference.

- [ ] **Step 1: Create lesson files**

`languages/cpp/lessons/01-basics-hello/meta.toml`:

```toml
id = "cpp/basics/hello"
title = "Hello, World 与 main"
track = "basics"
order = 1
prerequisites = []
introduced = "cpp98"
tags = ["main", "iostream"]
objective = "理解最小 C++ 程序的结构，能写出一个返回 0 的 main 并通过测试。"
```

`languages/cpp/lessons/01-basics-hello/README.md`:

```markdown
# Hello, World 与 main

## 学习目标
- 理解一个 C++ 程序的入口：`int main()`。
- 理解返回值 0 表示"正常结束"。
- 会用 `std::cout` 输出文本。

## 精读
最小的 C++ 程序：
```cpp
int main() { return 0; }
```
`main` 是程序入口，返回 `int`；约定 `0` 表示成功。

输出文本用标准库的 `std::cout`（需要 `#include <iostream>`）：
```cpp
#include <iostream>
int main() {
    std::cout << "Hello, World!\n";
    return 0;
}
```

## 常见坑
- 忘记 `return 0;`：`main` 里可以省略（编译器隐式返回 0），但其他函数不行。
- `<<` 是"插入运算符"，把右边塞进左边的流。

## 动手
打开 `exercise.cpp`，按 `// TODO` 提示完成 `meaning_of_life()`，然后：
```bash
track run --lang cpp 01-basics-hello
```
测试变绿即掌握。
```

`languages/cpp/lessons/01-basics-hello/example.cpp` (complete reference):

```cpp
// 完整可运行示例：照着读。
#include <iostream>

// 返回一个经典的答案。
int meaning_of_life() {
    return 42;
}

int main() {
    std::cout << "Hello, World!\n";
    std::cout << "The answer is " << meaning_of_life() << "\n";
    return 0;
}
```

`languages/cpp/lessons/01-basics-hello/exercise.cpp` (shipped as TODO):

```cpp
// 动手练习：把下面的函数补完，让 test.cpp 的断言通过。
// 不要修改函数签名。

int meaning_of_life() {
    // TODO: 返回 42
    return 0;  // 占位：把这一行改成正确答案
}
```

`languages/cpp/lessons/01-basics-hello/test.cpp`:

```cpp
#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("meaning_of_life returns 42") {
    CHECK(meaning_of_life() == 42);
}
```

- [ ] **Step 2: Verify the tool reports RED (unsolved, as shipped)**

Run:

```bash
cd languages/cpp && cmake -S . -B build && cmake --build build && cd ../..
track run --lang cpp 01-basics-hello
```

Expected: prints `FAIL  01-basics-hello  Hello, World 与 main` (because `exercise.cpp` returns 0, not 42). This confirms the unsolved state is detected end-to-end.

- [ ] **Step 3: Sanity-check GREEN by filling the answer**

Temporarily edit `exercise.cpp` to `return 42;`, then:

```bash
track run --lang cpp 01-basics-hello
```

Expected: `PASS  01-basics-hello  Hello, World 与 main`. This proves the green path works.

- [ ] **Step 4: Restore the unsolved (TODO) state**

```bash
git checkout -- languages/cpp/lessons/01-basics-hello/exercise.cpp
```

Verify `exercise.cpp` again contains `return 0;  // 占位`.

- [ ] **Step 5: Commit (unsolved shipped state)**

```bash
git add languages/cpp/lessons/01-basics-hello/
git commit -m "feat(cpp): lesson 01 hello/main (end-to-end, ships unsolved)

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 9: Lesson 02 — Types / auto (proves dependency graph)

**Files:**
- Create: `languages/cpp/lessons/02-basics-types/meta.toml`
- Create: `languages/cpp/lessons/02-basics-types/README.md`
- Create: `languages/cpp/lessons/02-basics-types/example.cpp`
- Create: `languages/cpp/lessons/02-basics-types/exercise.cpp`
- Create: `languages/cpp/lessons/02-basics-types/test.cpp`
- Test: `track list` shows 02 locked until 01 done; `track next` recommends 01; `track map` renders both.

**Interfaces:**
- Produces: second lesson; id `cpp/basics/types`, `prerequisites = ["cpp/basics/hello"]`, `introduced = "cpp11"`. Demonstrates `auto` and arithmetic.

- [ ] **Step 1: Create lesson files**

`languages/cpp/lessons/02-basics-types/meta.toml`:

```toml
id = "cpp/basics/types"
title = "基本类型与 auto"
track = "basics"
order = 2
prerequisites = ["cpp/basics/hello"]
introduced = "cpp11"
tags = ["types", "auto"]
objective = "掌握基本算术类型，会用 auto 让编译器推导类型。"
```

`languages/cpp/lessons/02-basics-types/README.md`:

```markdown
# 基本类型与 auto

## 学习目标
- 认识 `int`、`double` 等基本算术类型。
- 学会用 `auto` 让编译器推导变量类型（C++11）。

## 精读
```cpp
int a = 3;          // 整数
double b = 1.5;     // 浮点
auto sum = a + 2;   // auto 推导为 int
auto avg = (a + 4.0) / 2;  // auto 推导为 double
```
`auto` 由右侧初始值推导类型，能减少重复、避免写错类型。

## 动手
在 `exercise.cpp` 完成 `add(a, b)`，然后：
```bash
track run --lang cpp 02-basics-types
```
```

`languages/cpp/lessons/02-basics-types/example.cpp`:

```cpp
// 完整可运行示例：照着读。
#include <iostream>

int add(int a, int b) {
    return a + b;
}

int main() {
    auto x = add(2, 3);          // auto 推导为 int
    std::cout << "2 + 3 = " << x << "\n";
    return 0;
}
```

`languages/cpp/lessons/02-basics-types/exercise.cpp`:

```cpp
// 动手练习：完成 add，让测试通过。

int add(int a, int b) {
    // TODO: 返回 a 与 b 的和
    return 0;  // 占位
}
```

`languages/cpp/lessons/02-basics-types/test.cpp`:

```cpp
#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN
#include "doctest.h"

#include "exercise.cpp"

TEST_CASE("add sums two ints") {
    CHECK(add(2, 3) == 5);
    CHECK(add(-1, 1) == 0);
}
```

- [ ] **Step 2: Verify the dependency graph end-to-end**

Run:

```bash
track list --lang cpp
```

Expected: lists `01-basics-hello` first (⏳ unlocked, unfinished), then `02-basics-types` (🔒 locked — prerequisite 01 not done).

```bash
track next --lang cpp
```

Expected: recommends `01-basics-hello` (not 02, which is locked).

- [ ] **Step 3: Generate and inspect the learning map**

```bash
track map
cat progress.md
```

Expected: `progress.md` shows C++ totals `0/2`, both lessons with `[cpp98]`/`[cpp11]` tags, 01 as ⏳ and 02 as 🔒 with `前置: cpp/basics/hello`.

- [ ] **Step 4: Commit**

```bash
git add languages/cpp/lessons/02-basics-types/ progress.md
git commit -m "feat(cpp): lesson 02 types/auto (proves dependency graph)

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 10: Full roadmap spine (docs/roadmap.md)

**Files:**
- Create: `docs/roadmap.md`
- Test: manual review — all 11 tracks present, lesson counts sum to 58, ids unique, prerequisites reference earlier lessons.

**Interfaces:**
- Produces: the human-readable curriculum spine listing all ~58 lessons with id / track / `introduced` / prerequisites, to be implemented by follow-up content plans.

- [ ] **Step 1: Write the roadmap**

`docs/roadmap.md`:

````markdown
# C++ 复健路线图

11 条 track / 58 节，按依赖渐进。每节标注 `introduced`（哪个标准引入）。打勾者为已落地。

## Track 1 · 基础 (6)
- [x] `cpp/basics/hello` — Hello, World 与 main `[cpp98]`
- [x] `cpp/basics/types` — 基本类型与 auto `[cpp11]`  ← 前置 hello
- [ ] `cpp/basics/control-flow` — 控制流 if/for/while/range-for `[cpp11]` ← 前置 types
- [ ] `cpp/basics/functions` — 函数、参数传递、默认参数 `[cpp98]` ← 前置 control-flow
- [ ] `cpp/basics/scope-lifetime` — 作用域与生命周期 `[cpp98]` ← 前置 functions
- [ ] `cpp/basics/arith-operators` — 运算符与表达式 `[cpp98]` ← 前置 types

## Track 2 · 指针/引用/内存 (5) ← 前置 basics
- [ ] `cpp/memory/pointers` — 指针与数组 `[cpp98]`
- [ ] `cpp/memory/references` — 引用 (lvalue ref) `[cpp98]` ← 前置 pointers
- [ ] `cpp/memory/const` — const 与 constexpr `[cpp11]` ← 前置 references
- [ ] `cpp/memory/new-delete` — 动态内存 new/delete `[cpp98]` ← 前置 pointers
- [ ] `cpp/memory/string-view` — string 与 string_view `[cpp17]` ← 前置 references

## Track 3 · 复合类型 (4) ← 前置 memory/references
- [ ] `cpp/composite/struct` — struct 与聚合 `[cpp98]`
- [ ] `cpp/composite/class-basics` — class、访问控制、构造/析构 `[cpp98]` ← 前置 struct
- [ ] `cpp/composite/enum` — enum / enum class `[cpp11]` ← 前置 basics
- [ ] `cpp/composite/structured-bindings` — 结构化绑定 `[cpp17]` ← 前置 struct

## Track 4 · 函数进阶 (4) ← 前置 functions
- [ ] `cpp/funcs/overloading` — 重载与 name lookup `[cpp98]`
- [ ] `cpp/funcs/function-pointers` — 函数指针与 std::function `[cpp98]` ← 前置 overloading
- [ ] `cpp/funcs/lambda` — lambda 表达式 `[cpp11]` ← 前置 function-pointers
- [ ] `cpp/funcs/generic-lambda` — 泛型 lambda `[cpp14]` ← 前置 lambda

## Track 5 · 面向对象 (5) ← 前置 class-basics
- [ ] `cpp/oop/encapsulation` — 封装与不变式 `[cpp98]`
- [ ] `cpp/oop/inheritance` — 继承 `[cpp98]` ← 前置 encapsulation
- [ ] `cpp/oop/polymorphism` — virtual 与多态 `[cpp98]` ← 前置 inheritance
- [ ] `cpp/oop/multiple-inheritance` — 多继承与虚继承 `[cpp98]` ← 前置 polymorphism
- [ ] `cpp/oop/rtti` — RTTI: dynamic_cast / typeid `[cpp98]` ← 前置 polymorphism

## Track 6 · 资源与移动语义 (6) ← 前置 polymorphism/references
- [ ] `cpp/resource/raii` — RAII `[cpp98]`
- [ ] `cpp/resource/move` — 右值引用与移动语义 `[cpp11]` ← 前置 references
- [ ] `cpp/resource/perfect-forwarding` — 完美转发 std::forward `[cpp11]` ← 前置 move
- [ ] `cpp/resource/smart-pointers` — unique_ptr / shared_ptr / weak_ptr `[cpp11]` ← 前置 raii
- [ ] `cpp/resource/exceptions` — 异常与异常安全等级 `[cpp98]` ← 前置 raii
- [ ] `cpp/resource/rule-of-5` — 三/五/零法则 `[cpp11]` ← 前置 move

## Track 7 · 模板 (6) ← 前置 functions
- [ ] `cpp/templates/function-templates` — 函数模板 `[cpp98]`
- [ ] `cpp/templates/class-templates` — 类模板 `[cpp98]` ← 前置 function-templates
- [ ] `cpp/templates/specialization` — 特化与偏特化 `[cpp98]` ← 前置 class-templates
- [ ] `cpp/templates/variadic` — 可变参数模板 `[cpp11]` ← 前置 class-templates
- [ ] `cpp/templates/ctad` — 类模板参数推导 CTAD `[cpp17]` ← 前置 class-templates
- [ ] `cpp/templates/concepts` — concepts 与约束 `[cpp20]` ← 前置 variadic

## Track 8 · 标准库 (6) ← 前置 basics
- [ ] `cpp/stdlib/containers` — 容器总览 (vector/map/unordered_map) `[cpp98]`
- [ ] `cpp/stdlib/iterators` — 迭代器 `[cpp98]` ← 前置 containers
- [ ] `cpp/stdlib/algorithms` — `<algorithm>` `[cpp98]` ← 前置 iterators
- [ ] `cpp/stdlib/ranges` — ranges `[cpp20]` ← 前置 algorithms
- [ ] `cpp/stdlib/optional-variant` — optional/variant/any/tuple `[cpp17]` ← 前置 class-basics
- [ ] `cpp/stdlib/string-regex` — string 与正则 `[cpp11]` ← 前置 string-view

## Track 9 · 并发 (5) ← 前置 smart-pointers/functions
- [ ] `cpp/concurrency/thread` — thread 基础 `[cpp11]`
- [ ] `cpp/concurrency/mutex` — mutex / lock_guard / lock `[cpp11]` ← 前置 thread
- [ ] `cpp/concurrency/async-future` — async / future / promise `[cpp11]` ← 前置 thread
- [ ] `cpp/concurrency/atomics` — 原子操作与内存序 `[cpp11]` ← 前置 thread
- [ ] `cpp/concurrency/coroutines` — 协程 coroutines `[cpp20]` ← 前置 async-future

## Track 10 · 现代 C++ 精选 (5) ← 前置 concepts/ranges
- [ ] `cpp/modern/constexpr` — constexpr/consteval/constinit `[cpp14/20]` ← 前置 const
- [ ] `cpp/modern/spaceship` — 三路比较 `<=>` `[cpp20]` ← 前置 basics
- [ ] `cpp/modern/modules` — modules `[cpp20]` ← 前置 basics
- [ ] `cpp/modern/rewrite` — 用 concept/ranges/模块综合重写一例 `[cpp20]` ← 前置 modules
- [ ] `cpp/modern/cpp23` — C++23 亮点 (expected/print/deducing this) `[cpp23]` ← 前置 modules

## Track 11 · 进阶与工程 (6) ← 前置 templates
- [ ] `cpp/advanced/type-deduction` — 类型推导深度 (decltype) `[cpp11]`
- [ ] `cpp/advanced/sfinae` — SFINAE 与 if constexpr `[cpp17]` ← 前置 type-deduction
- [ ] `cpp/advanced/type-traits` — type traits `[cpp11]` ← 前置 sfinae
- [ ] `cpp/advanced/ub` — 未定义行为 (UB) 与常见坑 `[cpp98]`
- [ ] `cpp/advanced/toolchain` — 工具链: CMake/clang-tidy/sanitizers/gdb `[n/a]`
- [ ] `cpp/advanced/compilation-model` — 编译模型 / ODR / 头文件 `[cpp98]`

> 完成情况随课程落地由工具的 `progress.md` 反映；本表是内容规划骨架。
````

- [ ] **Step 2: Verify counts**

Run (POSIX; Git Bash on Windows):

```bash
grep -c '^- \[x\]\|^- \[ \]' docs/roadmap.md
```

Expected: `58`.

- [ ] **Step 3: Commit**

```bash
git add docs/roadmap.md
git commit -m "docs: full C++ roadmap spine (11 tracks, 58 lessons)

Co-Authored-By: Claude <noreply@anthropic.com>"
```

---

### Task 11: README usage + lesson-authoring guide

**Files:**
- Modify: `README.md`
- Test: manual review — install/build/`track` usage and the 5-file authoring contract are documented.

**Interfaces:**
- Produces: user-facing usage section + contributor "how to author a lesson" section, so follow-up content and new languages follow the pattern.

- [ ] **Step 1: Update `README.md`**

Append (after the existing "## 状态" section, keeping the design-doc link) the following sections:

```markdown
## 快速开始

需要：Python 3.11+、CMake ≥ 3.20、一个 C++20 编译器（GCC/Clang/MSVC）。

```bash
git clone https://github.com/foXerw/lang-rehab.git
cd lang-rehab
python -m pip install -e ".[dev]"          # 安装 track CLI（开发模式）

cd languages/cpp
cmake -S . -B build && cmake --build build  # 配置 + 构建 C++ 课程
cd ../..

track next   --lang cpp     # 推荐下一节
track run    --lang cpp 01-basics-hello   # 跑某一节测试
track list   --lang cpp     # 按推荐顺序列出课程
track validate --lang cpp   # 跑全部测试，回写进度
track map                  # 生成 progress.md 学习地图
```

每节的练习以 `// TODO` 形式 shipped（测试为红）。把 TODO 补完、`track run` 变绿即"掌握"。

## 如何新增一节课

一节课 = `languages/<lang>/lessons/NN-<track>-<topic>/` 下 5 个文件：

| 文件 | 作用 |
|---|---|
| `meta.toml` | 静态元数据：`id`(=语言/track/名)、`title`、`track`、`order`、`prerequisites`、`introduced` |
| `README.md` | 学习目标 / 精读 / 常见坑 / 延伸 |
| `example.cpp` | 完整可运行参考示例 |
| `exercise.cpp` | 练习骨架（含 `// TODO`，shipped 为红） |
| `test.cpp` | `#define DOCTEST_CONFIG_IMPLEMENT_WITH_MAIN` + `#include "doctest.h"` + `#include "exercise.cpp"` + 断言 |

约束：目录名只能含 `[0-9A-Za-z-]`（它会被原样用作 CTest `-R` 模式）；`id` 全局唯一且稳定。

## 如何新增一门语言

新增 `languages/<新语言>/track.toml`（声明 `configure_cmd`/`build_cmd`/`test_cmd`/`lesson_glob`）+ 一批 lesson 目录即可，工具代码无需改动。
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "docs: usage guide and lesson-authoring instructions

Co-Authored-By: Claude <noreply@anthropic.com>"
```

- [ ] **Step 3: Push the whole foundation**

```bash
git push origin main
```

---

## Self-Review

**1. Spec coverage** — checked each spec section:
- §3.1 dependency-graph model → T3 (`graph.py`), exercised in T9.
- §3.2 repo skeleton → T1–T9 create exactly those paths.
- §3.3 multi-language via `track.toml` → T2 discovery, T4 runner driven by config, T7 `cpp/track.toml`, T11 authoring guide.
- §4 lesson contract (5 files, `meta.toml` static) → T8/T9 create the files; T2 parses `meta.toml` read-only.
- §4.2 `test.cpp` text-includes `exercise.cpp` → T8/T9 `test.cpp`.
- §5 static/dynamic separation, `progress.json` shape → T5 `ProgressStore` (`tests_passed`/`last_run`/`manual`).
- §6 CLI commands list/next/run/validate/progress/map → T6; `--lang` resolution rule → T6 `_resolve`.
- §7 C++20 / CMake+Presets / `-Wall -Wextra -Wpedantic` / doctest / Python stdlib → T1 (Python), T7 (CMake). *Presets:* the spec mentions "CMake + Presets"; the plan uses plain `cmake -S . -B build` configure commands in `track.toml` instead of a `CMakePresets.json`. This is equivalent functionality (configure/build) and keeps the runner's command model uniform across languages; a `CMakePresets.json` can be layered on later without changing the design. **Accepted deviation — noted.**
- §8 roadmap (58 lessons / 11 tracks) → T10.

**2. Placeholder scan** — no TBD/TODO/"handle edge cases"/"similar to Task N". Every code step contains full code. (Lesson `exercise.cpp` files intentionally contain `// TODO` as shipped learner content — that is product behavior, not a plan placeholder.)

**3. Type consistency** — `Lesson`/`Language` field names are identical across T2 (definition), T3/T4/T5 (consumers), T6 (CLI). `Runner(run=...)` injection point is consistent between T4 and T6. `ProgressStore.record/is_done/passed_ids/save` signatures match between T5 definition and T6 usage. `recommended_order`/`next_lesson`/`is_unlocked` names match T3→T5→T6. `main(argv)` signature consistent T1→T6. No mismatches found.

No gaps remain. Plan is complete.

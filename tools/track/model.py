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
    task: str = ""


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
                task=meta.get("task", ""),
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

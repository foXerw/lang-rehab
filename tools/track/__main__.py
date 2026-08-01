"""track — progressive language-rehab curriculum runner."""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

from track.model import Language, discover_languages, find_repo_root
from track.graph import next_lesson, recommended_order
from track.report import ProgressStore, render_map
from track.catalog import check_detail_pages, check_language
from track.sitegen import generate_for_language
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


def cmd_catalog_check(root: Path, langs: list[Language]) -> int:
    total = 0
    for lang in langs:
        page = root / "site" / f"{lang.key}.html"
        issues = check_language(lang, page) + check_detail_pages(lang, page)
        if issues:
            total += len(issues)
            print(f"{lang.name} ({page.name}):")
            for iss in issues:
                print(f"  ✗ {iss.message}")
        else:
            print(f"{lang.name}: ✓ 目录页与课程一致")
    return 1 if total else 0


def cmd_site(root: Path, langs: list[Language]) -> int:
    for lang in langs:
        index = root / "site" / f"{lang.key}.html"
        if not index.is_file():
            print(f"跳过 {lang.name}：无索引页 site/{lang.key}.html")
            continue
        written = generate_for_language(lang, index, root / "site")
        print(f"{lang.name}: 生成 {len(written)} 个详情页 → site/{lang.key}/")
    return 0


def main(argv: list[str] | None = None) -> int:
    # Ensure non-ASCII (e.g. Chinese) output works on default Windows consoles
    # (cp1252 cannot encode CJK). No-op on POSIX; guarded for any stream type.
    for _stream in (sys.stdout, sys.stderr):
        try:
            _stream.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass

    # Shared --lang flag attached to every subparser so it may appear before OR
    # after the subcommand. SUPPRESS keeps a subparser from clobbering a value
    # already parsed by the top-level parser (which keeps its own --lang).
    lang_parent = argparse.ArgumentParser(add_help=False)
    lang_parent.add_argument("--lang", default=argparse.SUPPRESS, help="language key (e.g. cpp)")

    parser = argparse.ArgumentParser(prog="track", description="Language-rehab curriculum runner.")
    parser.add_argument("--lang", default=None, help="language key (e.g. cpp)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", parents=[lang_parent], help="list lessons in recommended order")
    sub.add_parser("next", parents=[lang_parent], help="show the next unlocked, unfinished lesson")
    p_run = sub.add_parser("run", parents=[lang_parent], help="build and run one lesson's tests")
    p_run.add_argument("lesson", help="lesson id or dir name")
    sub.add_parser("validate", parents=[lang_parent], help="run all tests and update progress.json")
    sub.add_parser("progress", parents=[lang_parent], help="show progress summary")
    sub.add_parser("map", parents=[lang_parent], help="regenerate progress.md")
    sub.add_parser("catalog-check", parents=[lang_parent],
                   help="check site/<lang>.html coverage marks against lessons")
    sub.add_parser("site", parents=[lang_parent],
                   help="generate per-feature detail pages from lesson READMEs")

    args = parser.parse_args(argv)
    root = find_repo_root(Path.cwd())
    langs = _load(root)
    progress = ProgressStore(root / "progress.json")
    runner = Runner()

    if args.command == "map":
        return cmd_map(root, langs, progress)

    if args.command == "catalog-check":
        selected = langs if args.lang is None else [_resolve(langs, args.lang)]
        return cmd_catalog_check(root, selected)

    if args.command == "site":
        selected = langs if args.lang is None else [_resolve(langs, args.lang)]
        return cmd_site(root, selected)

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

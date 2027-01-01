"""CLI entry point. Both the browser and CLI grade with Runner and study."""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from track.catalog import check_detail_pages, check_language
from track.doctor import diagnose
from track.graph import is_unlocked, recommended_order
from track.model import Language, Lesson, discover_languages, find_repo_root
from track.report import ProgressStore, render_map
from track.runner import Runner, stage_answer
from track.sitegen import generate_for_language
from track.study import plan, record_result, status
from track.workbench import export_catalog, lesson_data

LABELS = {"retry": "再练", "review": "复习", "new": "新课", "passed": "通过"}


def find_lesson(lang: Language, query: str) -> Lesson:
    for item in lang.lessons:
        if query in (item.dir, item.id) or (query.isdigit() and int(query) == item.order):
            return item
    raise SystemExit(f"未找到课程 {query!r}，请用 list 查看编号。")


def show_plan(lang: Language, progress: ProgressStore, limit: int) -> int:
    today = date.today()
    queue = plan(lang, progress, today)
    if not queue:
        print("当前课程全部通过，暂无到期复习。")
    for item in queue[:limit]:
        print(f"[{LABELS[status(item, progress, today)]}] {item.dir}  {item.title}")
        print(f"  {item.task or item.objective}")
        print(f"  python rehab.py run --lang {lang.key} {item.dir}")
    return 0


def check_lessons(root: Path, lang: Language, items: list[Lesson], draft: bool, batch: bool) -> int:
    runner = Runner()
    count = 0
    for item in items:
        source = stage_answer(lang, item, root / ".rehab", None) if draft else lang
        result = runner.check(source, item)
        record_result(root / "progress.json", item, result, date.today(), batch=batch)
        print(f"{'PASS' if result.ok else 'FAIL'}  {item.dir}  {item.title}", flush=True)
        count += int(result.ok)
        if not result.ok and (not batch or not result.graded):
            print(f"[{result.phase}] {result.output}")
        if result.phase in ("environment", "configure"):
            return 2
    if batch:
        print(f"{count}/{len(items)} passed")
    elif count:
        show_plan(lang, ProgressStore(root / "progress.json"), 1)
    return 0 if count == len(items) else 1


def verify(root: Path, lang: Language, items: list[Lesson]) -> int:
    """Check both sides of each lesson contract without changing learner data."""
    runner = Runner()
    failures = 0
    for item in items:
        data = lesson_data(item)
        for kind, expected in (("starter", False), ("example", True)):
            project = stage_answer(lang, item, root / ".rehab" / "verify", data[kind])
            result = runner.check(project, item)
            if not result.graded or result.ok != expected:
                failures += 1
                print(f"FAIL  {item.dir} · {kind} · {result.phase}\n{result.output}")
                if not result.graded:
                    return 2
                break
        else:
            print(f"OK  {item.dir}", flush=True)
    print(f"{len(items) - failures}/{len(items)} 节通过双向检查")
    return int(bool(failures))


def catalog_check(root: Path, languages: list[Language]) -> int:
    errors = 0
    for lang in languages:
        page = root / "site" / f"{lang.key}.html"
        issues = check_language(lang, page) + check_detail_pages(lang, page)
        for issue in issues:
            print(f"{lang.name}: {issue.message}")
        errors += len(issues)
        if not issues:
            print(f"{lang.name}: 目录页与课程一致")
    return int(bool(errors))


def parser() -> argparse.ArgumentParser:
    flags = argparse.ArgumentParser(add_help=False)
    flags.add_argument("--lang", default=argparse.SUPPRESS, help="例如 cpp、python、rust")
    cli = argparse.ArgumentParser(prog="track", parents=[flags], description="编程语言复健训练")
    commands = cli.add_subparsers(dest="command", required=True)

    def command(name, help_text):
        return commands.add_parser(name, parents=[flags], help=help_text)

    web = command("serve", "启动仅本机可用的编程练习页")
    web.add_argument("--port", type=int, default=8765)
    web.add_argument("--open", action="store_true", help="在默认浏览器打开本机训练页")
    doctor = command("doctor", "检查本机工具版本与课程依赖图")
    doctor.add_argument("--full", action="store_true", help="在临时目录编译并测试每门语言的首课参考答案")
    command("list", "列出课程、前置关系和掌握状态")
    command("next", "推荐下一节")
    queue = command("plan", "列出复习与新课计划")
    queue.add_argument("-n", "--limit", type=int, default=3)
    run = command("run", "运行单课，显示断言并记录进度")
    run.add_argument("lesson", help="序号、目录名或完整 ID")
    run.add_argument("--draft", action="store_true", help="运行网页上次提交的答案")
    audit = command("verify", "校验练习骨架未通过且参考实现通过，不计入个人进度")
    audit.add_argument("lesson", nargs="?", help="可选课程编号，省略时检查整个语言")
    command("validate", "批量检测课程源文件，只补录通过记录")
    command("progress", "汇总学习进度")
    command("map", "导出个人进度地图")
    command("catalog-check", "核对课程目录与详情页")
    command("site", "更新静态课程数据和精读笔记")
    return cli


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    cli = parser()
    args = cli.parse_args(argv)
    cmd = args.command
    try:
        root = find_repo_root(Path.cwd())
        all_langs = discover_languages(root)
        key = getattr(args, "lang", None)
        langs = [lang for lang in all_langs if not key or lang.key == key]
        if not langs or (cmd in {"run", "next", "plan", "list", "validate", "verify"} and len(langs) != 1):
            cli.error("请用 --lang 指定语言，可选 " + ", ".join(l.key for l in all_langs))
        for lang in langs:
            recommended_order(lang.lessons)
        if cmd == "serve":
            ProgressStore(root / "progress.json")  # fail before starting if the file is invalid
            from track.server import serve
            return serve(root, langs, args.port, open_browser=args.open)
        if cmd == "catalog-check":
            return catalog_check(root, langs)
        if cmd == "site":
            for lang in langs:
                index = root / "site" / f"{lang.key}.html"
                if index.is_file():
                    pages = generate_for_language(lang, index, root / "site")
                    print(f"{lang.name} · {len(pages)} 篇笔记")
            if (root / "site" / "assets").is_dir():
                export_catalog(root, all_langs)
            return 0
        if cmd == "doctor":
            failed = False
            for lang in langs:
                report = diagnose(lang, full=args.full)
                failed |= not report["ok"]
                label = ("试运行通过" if args.full else "版本通过") if report["ok"] else "需要处理"
                print(f"{lang.name} · {len(lang.lessons)} 节 · {label}  " + " / ".join(report["versions"]), flush=True)
                if not report["ok"]:
                    print("  " + "\n  ".join([*report["issues"], report["hint"]]), flush=True)
            return int(failed)
        progress = ProgressStore(root / "progress.json")
        if cmd == "map":
            output = root / "progress.md"
            output.write_text(render_map(langs, progress), encoding="utf-8")
            print(output)
            return 0
        passed = progress.passed_ids()
        if cmd == "progress":
            for lang in langs:
                done = sum(l.id in passed for l in lang.lessons)
                due = sum(status(l, progress, date.today()) == "review" for l in lang.lessons)
                print(f"{lang.name}: {done}/{len(lang.lessons)} · 待复习 {due}")
            return 0
        lang = langs[0]
        if cmd == "verify":
            items = [find_lesson(lang, args.lesson)] if args.lesson else lang.lessons
            return verify(root, lang, items)
        if cmd == "list":
            for item in recommended_order(lang.lessons):
                state = LABELS[status(item, progress, date.today())]
                if state == "新课" and not is_unlocked(item, passed):
                    state = "前置 " + ", ".join(item.prerequisites)
                print(f"[{state}] {item.dir}  {item.title}  [{item.introduced}]")
            return 0
        if cmd in ("next", "plan"):
            return show_plan(lang, progress, max(1, getattr(args, "limit", 1)))
        if cmd == "run":
            return check_lessons(root, lang, [find_lesson(lang, args.lesson)], args.draft, False)
        return check_lessons(root, lang, recommended_order(lang.lessons), False, True)
    except (OSError, ValueError, OverflowError) as exc:
        print(f"无法完成操作：{exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

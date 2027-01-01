from datetime import date, timedelta
from pathlib import Path
from types import SimpleNamespace
import subprocess

import pytest

from track.graph import recommended_order
from track.model import discover_languages
from track.report import ProgressStore
from track.runner import Result, Runner, stage_answer
from track.study import plan, record_result, snapshot, status
from track.workbench import catalog

TODAY = date(2026, 12, 30)
ROOT = Path(__file__).parents[1]


@pytest.fixture
def lang(fixtures_repo):
    return discover_languages(fixtures_repo)[0]


def test_all_courses_are_addressable_and_have_tasks():
    languages = discover_languages(ROOT)
    data = catalog(languages)
    assert {c["key"] for c in data} >= {
        "cpp", "javascript", "python", "rust", "csharp", "c", "java", "go",
        "typescript", "sql", "bash", "powershell",
    }
    for lang in languages:
        assert all(l.task.strip() for l in lang.lessons)
        assert recommended_order(lang.lessons) == sorted(lang.lessons, key=lambda x: x.order)
    for course in data:
        assert len(course["diagnostic"]) == 5
        assert course["setup"].strip()
        for item in course["lessons"]:
            assert item["example"].strip() and item["test"].strip()
            article = (ROOT / "site" / item["notes"]).read_text(encoding="utf-8")
            assert f'#practice/{course["key"]}/{item["dir"]}' in article


def test_duplicate_lessons_are_rejected(lang):
    with pytest.raises(ValueError, match="duplicate"):
        recommended_order(lang.lessons * 2)


def test_retries_and_due_dates_across_year_boundary(tmp_path, lang):
    path = tmp_path / "progress.json"
    a, b = lang.lessons
    record_result(path, a, Result("test", True), TODAY)
    record_result(path, a, Result("test", True), TODAY)
    p = ProgressStore(path)
    assert p.data[a.id]["due"] == "2026-12-31"
    assert p.data[a.id]["attempts"] == 2
    assert plan(lang, p, TODAY) == [b]
    assert plan(lang, p, TODAY + timedelta(days=1)) == [a, b]
    record_result(path, a, Result("test", True), date(2026, 12, 31))
    assert ProgressStore(path).data[a.id]["due"] == "2027-01-03"
    record_result(path, b, Result("test", False), date(2027, 1, 3))
    p = ProgressStore(path)
    assert plan(lang, p, date(2027, 1, 3)) == [b, a]
    assert status(b, p, date(2027, 1, 3)) == "retry"
    record_result(path, a, Result("test", False), date(2027, 1, 4))
    record_result(path, a, Result("test", True), date(2027, 1, 4))
    assert ProgressStore(path).data[a.id]["due"] == "2027-01-05"


def test_intervals_saturate_and_early_rechecks_do_not_postpone(tmp_path, lang):
    path = tmp_path / "progress.json"
    item = lang.lessons[0]
    day = TODAY
    for gap in [1, 3, 7, 14, 30, 30]:
        record_result(path, item, Result("test", True), day)
        due = day + timedelta(days=gap)
        record_result(path, item, Result("test", True), due - timedelta(days=1))
        assert ProgressStore(path).data[item.id]["due"] == due.isoformat()
        day = due


def test_batch_does_not_flood_retry_queue_or_erase_progress(tmp_path, lang):
    path = tmp_path / "progress.json"
    a, b = lang.lessons
    record_result(path, a, Result("test", True), TODAY)
    before = path.read_bytes()
    for phase in ("build", "configure", "timeout", "environment"):
        record_result(path, a, Result(phase, False), TODAY)
    for item in (a, b):
        record_result(path, item, Result("test", False), TODAY, batch=True)
    record_result(path, a, Result("test", True), TODAY + timedelta(days=1), batch=True)
    assert path.read_bytes() == before
    record_result(path, b, Result("test", True), TODAY, batch=True)
    assert ProgressStore(path).passed_ids() == {a.id, b.id}


def test_legacy_progress_still_unlocks_lessons(tmp_path, lang):
    a, b = lang.lessons
    p = ProgressStore(tmp_path / "progress.json")
    p.record(a.id, True, "2026-01-15T03:04:05Z")
    view = snapshot([lang], p, TODAY)
    assert view["lessons"][b.id]["ready"]
    assert view["plans"][lang.key] == [b.id]


def test_failed_build_never_runs_a_stale_test(lang, tmp_path):
    calls = []
    def failing(argv, **kwargs):
        calls.append(argv)
        assert "shell" not in kwargs and isinstance(argv, list)
        return SimpleNamespace(returncode=1, stdout="", stderr="broken build")
    lang.root = tmp_path
    (tmp_path / "build").mkdir()
    result = Runner(run=failing).check(lang, lang.lessons[0])
    assert not result.graded and "broken build" in result.output
    assert len(calls) == 1


@pytest.mark.parametrize("error", [FileNotFoundError("missing"), subprocess.TimeoutExpired("test", 1)])
def test_runner_reports_tool_failures(lang, tmp_path, error):
    def broken(*args, **kwargs):
        raise error
    lang.root = tmp_path
    result = Runner(run=broken).check(lang, lang.lessons[0])
    assert not result.graded and not result.ok and result.output


def test_empty_js_run_is_not_success(lang):
    lang.config = {"test_cmd": "node test.js", "pass_marker": "PASS"}
    run = lambda *a, **kw: SimpleNamespace(returncode=0, stdout="", stderr="")
    assert not Runner(run=run).check(lang, lang.lessons[0]).ok


def test_staged_python_can_fail_then_pass_without_editing_original(tmp_path):
    python = next(lang for lang in discover_languages(ROOT) if lang.key == "python")
    lesson = python.lessons[0]
    original = (lesson.path / "exercise.py").read_bytes()
    runner = Runner()
    for expected, code in [(False, 'def greet(name): return "wrong"'),
                           (True, 'def greet(name): return f"Hello, {name}!"')]:
        result = runner.check(stage_answer(python, lesson, tmp_path, code), lesson)
        assert result.graded and result.ok == expected
    assert (lesson.path / "exercise.py").read_bytes() == original
    assert runner.check(stage_answer(python, lesson, tmp_path, None), lesson).ok

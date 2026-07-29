import subprocess
from types import SimpleNamespace

import pytest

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


def test_run_test_fails_when_test_cmd_missing(fixtures_repo, tmp_path):
    # A track.toml without test_cmd is a misconfiguration: run_test MUST NOT
    # silently report PASS. It should raise (clear error) rather than run nothing.
    lang = _lang(fixtures_repo)
    lang.root = tmp_path
    (tmp_path / "build").mkdir()
    lang.config.pop("test_cmd", None)  # simulate missing test_cmd
    run, calls = _fake_run(0)
    r = Runner(run=run)
    lesson = lang.lessons[0]
    with pytest.raises(SystemExit, match="test_cmd is not configured"):
        r.run_test(lang, lesson)
    # Nothing was executed — the failure is reported without invoking the runner.
    assert calls == []

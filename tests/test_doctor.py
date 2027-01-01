from pathlib import Path
import shutil
import subprocess
from types import SimpleNamespace

import pytest

from track import doctor
from track.__main__ import main
from track.model import discover_languages
from track.runner import Result


ROOT = Path(__file__).parents[1]


@pytest.fixture
def course(tmp_path):
    shutil.copytree(ROOT / "languages/sql", tmp_path / "languages/sql")
    return discover_languages(tmp_path)[0]


def test_full_check_preserves_source_draft_and_progress(course, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    draft = tmp_path / ".rehab/sql/lessons" / course.lessons[0].dir / "exercise.sql"
    draft.parent.mkdir(parents=True)
    original = course.lessons[0].path / "exercise.sql"
    progress = tmp_path / "progress.json"
    for path in (draft, original, progress):
        path.write_text("untouched", encoding="utf-8")
    assert main(["doctor", "--lang", "sql", "--full"]) == 0
    assert all(path.read_text(encoding="utf-8") == "untouched" for path in (draft, original, progress))
    assert list(draft.parents[3].iterdir()) == [tmp_path / ".rehab/sql"]


def test_quick_check_does_not_build(course, tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(doctor.Runner, "check", lambda *_: pytest.fail("unexpected build"))
    assert main(["doctor", "--lang", "sql"]) == 0
    assert "sqlite3 " in capsys.readouterr().out
    assert not (tmp_path / ".rehab").exists()


def test_versions_missing_old_and_timeout(course, monkeypatch):
    course.config = {"requires": ["node", "java", "go"], "minimum": {"node": "18"}}
    monkeypatch.setattr(doctor, "executable", lambda name: None if name == "java" else name)

    def run(argv, **kwargs):
        if argv == ["go", "version"]:
            raise subprocess.TimeoutExpired("go", 8)
        assert argv == ["node", "--version"]
        return SimpleNamespace(returncode=0, stdout="v9.10.0", stderr="")

    monkeypatch.setattr(doctor.subprocess, "run", run)
    monkeypatch.setattr(doctor.Runner, "check", lambda *_: pytest.fail("should skip"))
    result = doctor.diagnose(course, full=True)
    assert not result["ok"]
    assert result["versions"] == ["node 9.10.0"]
    assert result["issues"] == ["node 需要 18 或更新版本", "java · 未找到命令", "go 检查超时"]


def test_failed_probe_returns_actionable_error(course, tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(doctor.Runner, "check", lambda *_: Result("build", False, "broken compiler"))
    assert main(["doctor", "--lang", "sql", "--full"]) == 1
    output = capsys.readouterr().out
    assert "[build] broken compiler" in output and course.config["setup"] in output
    assert not (tmp_path / "progress.json").exists()


def test_dotnet_sdk_alone_does_not_suffice(monkeypatch):
    monkeypatch.setattr(doctor, "executable", lambda name: name)
    outputs = iter(["10.0.101", "Microsoft.NETCore.App 10.0.0 [dotnet]"])
    monkeypatch.setattr(doctor.subprocess, "run", lambda *a, **k: SimpleNamespace(
        returncode=0, stdout=next(outputs), stderr=""))
    with pytest.raises(ValueError, match="8 运行时"):
        doctor._version("dotnet")

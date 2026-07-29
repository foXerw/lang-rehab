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

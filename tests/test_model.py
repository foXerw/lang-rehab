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

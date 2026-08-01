from track.catalog import Issue, check_language, parse_catalog_page
from track.model import Language, Lesson


def test_parse_collects_features_in_order(tmp_path):
    page = tmp_path / "x.html"
    page.write_text(
        "<ul>"
        '<li data-feature="a/one" data-status="available">1</li>'
        '<div><span data-feature="a/two" data-status="planned">2</span></div>'
        '<li data-feature="a/three">3</li>'          # 缺 data-status
        "</ul>",
        encoding="utf-8",
    )
    assert parse_catalog_page(page) == [
        ("a/one", "available"),
        ("a/two", "planned"),
        ("a/three", ""),
    ]


def test_parse_no_features_returns_empty(tmp_path):
    page = tmp_path / "x.html"
    page.write_text("<html><body><h1>no features</h1></body></html>", encoding="utf-8")
    assert parse_catalog_page(page) == []


def _lang(lesson_ids):
    lessons = [
        Lesson(id=i, title=i, track="t", order=0, prerequisites=[], introduced="",
               objective="", tags=[], dir=i, lang="fake", path=None)
        for i in lesson_ids
    ]
    return Language(key="fake", name="Fake", config={}, root=None, lessons=lessons)


def _page(tmp_path, body):
    p = tmp_path / "fake.html"
    p.write_text(f"<ul>{body}</ul>", encoding="utf-8")
    return p


def test_check_consistent_returns_empty(tmp_path):
    lang = _lang(["a/one", "a/two"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/two" data-status="available">2</li>'
        '<li data-feature="a/three" data-status="planned">3</li>')
    assert check_language(lang, page) == []


def test_check_available_but_no_lesson(tmp_path):
    lang = _lang(["a/one"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/two" data-status="available">2</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "missing_lesson" and i.feature == "a/two" for i in issues)


def test_check_planned_but_has_lesson(tmp_path):
    lang = _lang(["a/one", "a/two"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/two" data-status="planned">2</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "unexpected_lesson" and i.feature == "a/two" for i in issues)


def test_check_bad_status(tmp_path):
    lang = _lang(["a/one"])
    page = _page(tmp_path, '<li data-feature="a/one" data-status="done">1</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "bad_status" and i.feature == "a/one" for i in issues)


def test_check_duplicate(tmp_path):
    lang = _lang(["a/one"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/one" data-status="available">1</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "duplicate" and i.feature == "a/one" for i in issues)


def test_check_duplicate_conflicting_status_first_wins(tmp_path):
    # same id twice with conflicting status: first occurrence wins for the
    # availability comparison; a duplicate issue is still raised.
    lang = _lang(["a/one"])
    page = _page(tmp_path,
        '<li data-feature="a/one" data-status="available">1</li>'
        '<li data-feature="a/one" data-status="planned">1</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "duplicate" and i.feature == "a/one" for i in issues)
    # first status (available) wins → lesson exists → NOT flagged unexpected_lesson
    assert not any(i.kind == "unexpected_lesson" for i in issues)


def test_check_lesson_not_listed(tmp_path):
    lang = _lang(["a/one", "a/two"])
    page = _page(tmp_path, '<li data-feature="a/one" data-status="available">1</li>')
    issues = check_language(lang, page)
    assert any(i.kind == "unlisted_lesson" and i.feature == "a/two" for i in issues)


def test_check_no_page(tmp_path):
    lang = _lang(["a/one"])
    issues = check_language(lang, tmp_path / "missing.html")
    assert issues and issues[0].kind == "no_page"


def test_check_no_features(tmp_path):
    lang = _lang(["a/one"])
    page = tmp_path / "fake.html"
    page.write_text("<html><body><h1>none</h1></body></html>", encoding="utf-8")
    issues = check_language(lang, page)
    assert issues and issues[0].kind == "no_features"

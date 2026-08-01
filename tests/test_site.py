import pytest

from track.catalog import CatalogEntry, parse_catalog_index, slugify


def test_slugify_strips_lang_prefix_and_slashes():
    assert slugify("cpp/basics/hello", "cpp") == "basics-hello"
    assert slugify("cpp/stdlib/optional-variant", "cpp") == "stdlib-optional-variant"
    assert slugify("py/std/pathlib", "py") == "std-pathlib"


def test_slugify_without_lang_prefix():
    # prefix mismatch: '/' still becomes '-'
    assert slugify("a/one", "fake") == "a-one"


def test_parse_catalog_index_collects_id_title_std(tmp_path):
    p = tmp_path / "cpp.html"
    p.write_text(
        '<ul class="features">'
        '<li data-feature="cpp/basics/hello" data-status="available">'
        '<div class="feat-head"><span class="badge std-cpp98">cpp98</span>'
        "<h4>Hello, World</h4></div>"
        '<p class="intro">intro</p></li>'
        '<li data-feature="cpp/basics/types" data-status="available">'
        '<div class="feat-head"><span class="badge std-cpp11">cpp11</span>'
        "<h4>类型与 auto</h4></div>"
        '<p class="intro">intro</p></li>'
        "</ul>",
        encoding="utf-8",
    )
    assert parse_catalog_index(p) == [
        CatalogEntry(id="cpp/basics/hello", title="Hello, World", std="cpp98"),
        CatalogEntry(id="cpp/basics/types", title="类型与 auto", std="cpp11"),
    ]


def test_parse_catalog_index_ignores_non_feature_elements(tmp_path):
    p = tmp_path / "x.html"
    p.write_text("<h1>C++</h1><p>概述</p>", encoding="utf-8")
    assert parse_catalog_index(p) == []


from track.catalog import CatalogEntry
from track.model import Language, Lesson
from track.sitegen import _render_markdown, _stub_html, generate_for_language, render_detail


def _lang(lessons=()):
    return Language(key="cpp", name="C++", config={}, root=None, lessons=list(lessons))


def test_render_detail_fills_placeholders():
    tmpl = (
        "<title>{title} · {lang_name}</title>"
        '<span class="std-{std}">{std}</span>'
        "<h1>{title}</h1>{body}"
    )
    entry = CatalogEntry(id="cpp/basics/hello", title="Hello", std="cpp98")
    out = render_detail(tmpl, entry, "<p>BODY</p>", _lang())
    assert "<title>Hello · C++</title>" in out
    assert "<h1>Hello</h1>" in out
    assert 'class="std-cpp98"' in out and ">cpp98<" in out
    assert "<p>BODY</p>" in out


def test_render_detail_escapes_html_in_title_and_std():
    # Titles parsed from the catalog's <h4> are raw text; when injected into the
    # <h1> markup they must be HTML-escaped so e.g. "<algorithm>" or "<=>" don't
    # get parsed as tags (which would render an empty heading). {body} stays raw.
    tmpl = "<h1>{title}</h1><span class='std-{std}'>{std}</span>{body}"
    entry = CatalogEntry(id="cpp/stdlib/algorithms", title="<algorithm>", std="cpp98")
    out = render_detail(tmpl, entry, "<p>BODY</p>", _lang())
    assert "<h1>&lt;algorithm&gt;</h1>" in out   # escaped
    assert "<algorithm>" not in out              # no raw tag in output
    assert "class='std-cpp98'" in out            # std escaped into attribute ok
    assert ">cpp98<" in out
    assert "<p>BODY</p>" in out                  # body untouched


def test_render_markdown_renders_headings_and_code():
    html = _render_markdown("# Title\n\n```cpp\nint x = 1;\n```\n")
    assert "<h1>" in html and "Title" in html
    assert "<code" in html and "int x" in html


def test_stub_html_has_back_link_and_marker():
    s = _stub_html("cpp")
    assert "规划中" in s
    assert 'href="../cpp.html"' in s


def test_render_markdown_missing_dep(monkeypatch):
    import builtins
    real_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "markdown":
            raise ImportError("no markdown")
        return real_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    with pytest.raises(SystemExit) as exc:
        _render_markdown("# x\n")
    assert "pip install" in str(exc.value)


def _lesson_with_readme(tmp_path, lid, dirn):
    ldir = tmp_path / "lessons" / dirn
    ldir.mkdir(parents=True)
    (ldir / "README.md").write_text(f"# {lid}\n\nreadme body\n", encoding="utf-8")
    return Lesson(id=lid, title=lid, track="t", order=1, prerequisites=[],
                  introduced="cpp98", objective="", tags=[], dir=dirn, lang="cpp", path=ldir)


def test_generate_renders_readme_and_stub(tmp_path):
    site = tmp_path / "site"
    site.mkdir()
    (site / "_detail_template.html").write_text("{title}:{body}", encoding="utf-8")
    lesson = _lesson_with_readme(tmp_path, "cpp/basics/hello", "01-hello")
    lang = _lang([lesson])
    (site / "cpp.html").write_text(
        '<li data-feature="cpp/basics/hello">'
        '<span class="badge std-cpp98">cpp98</span><h4>Hello</h4></li>'
        '<li data-feature="cpp/basics/types">'
        '<span class="badge std-cpp11">cpp11</span><h4>Types</h4></li>',
        encoding="utf-8",
    )
    written = generate_for_language(lang, site / "cpp.html", site)
    assert sorted(p.name for p in written) == ["basics-hello.html", "basics-types.html"]
    hello = (site / "cpp" / "basics-hello.html").read_text(encoding="utf-8")
    assert "Hello" in hello and "readme body" in hello   # README rendered into body
    stub = (site / "cpp" / "basics-types.html").read_text(encoding="utf-8")
    assert "规划中" in stub


def test_generate_strips_leading_h1_from_readme_body(tmp_path):
    # The detail template injects the authoritative <h1> from the catalog
    # title, so a README's own leading "# Title" must not become a second
    # <h1> in the rendered body. Use a body-only template to inspect exactly
    # what comes from the README.
    site = tmp_path / "site"
    site.mkdir()
    (site / "_detail_template.html").write_text("{body}", encoding="utf-8")
    lesson = _lesson_with_readme(tmp_path, "cpp/basics/hello", "01-hello")
    lang = _lang([lesson])
    (site / "cpp.html").write_text(
        '<li data-feature="cpp/basics/hello">'
        '<span class="badge std-cpp98">cpp98</span><h4>Hello</h4></li>',
        encoding="utf-8",
    )
    generate_for_language(lang, site / "cpp.html", site)
    body_html = (site / "cpp" / "basics-hello.html").read_text(encoding="utf-8")
    assert "<h1>" not in body_html          # leading "# " heading stripped
    assert "readme body" in body_html       # rest of README still rendered


import shutil

from track.__main__ import main


def test_cmd_site_generates_detail_pages(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    # a README for fake/01-one so it renders; fake/02-two stays a stub
    (repo / "languages" / "fake" / "lessons" / "01-one" / "README.md").write_text(
        "# One\n\nreadme body\n", encoding="utf-8")
    (repo / "site" / "_detail_template.html").write_text("{title}:{body}", encoding="utf-8")
    # overwrite the minimal fixture index with one carrying <h4> + std badges
    (repo / "site" / "fake.html").write_text(
        '<li data-feature="fake/alpha/one">'
        '<span class="badge std-fake1">fake1</span><h4>One</h4></li>'
        '<li data-feature="fake/alpha/two">'
        '<span class="badge std-fake1">fake1</span><h4>Two</h4></li>',
        encoding="utf-8")
    monkeypatch.chdir(repo)
    rc = main(["site", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 0
    assert (repo / "site" / "fake" / "alpha-one.html").is_file()
    assert (repo / "site" / "fake" / "alpha-two.html").is_file()
    one = (repo / "site" / "fake" / "alpha-one.html").read_text(encoding="utf-8")
    assert "readme body" in one and "One" in one
    two = (repo / "site" / "fake" / "alpha-two.html").read_text(encoding="utf-8")
    assert "规划中" in two


from track.catalog import check_detail_pages


def _dl(lesson_ids):
    return Language(key="fake", name="Fake", config={}, root=None, lessons=[
        Lesson(id=i, title=i, track="t", order=0, prerequisites=[], introduced="",
               objective="", tags=[], dir=i, lang="fake", path=None) for i in lesson_ids])


def test_check_detail_pages_reports_missing(tmp_path):
    lang = _dl(["a/one"])
    page = tmp_path / "fake.html"
    page.write_text('<li data-feature="a/one" data-status="available">1</li>', encoding="utf-8")
    issues = check_detail_pages(lang, page)
    assert any(i.kind == "missing_detail" and i.feature == "a/one" for i in issues)


def test_check_detail_pages_clean_when_present(tmp_path):
    lang = _dl(["a/one"])
    page = tmp_path / "fake.html"
    page.write_text('<li data-feature="a/one" data-status="available">1</li>', encoding="utf-8")
    (tmp_path / "fake").mkdir()
    (tmp_path / "fake" / "a-one.html").write_text("x", encoding="utf-8")
    assert check_detail_pages(lang, page) == []


def test_check_detail_pages_no_page_returns_empty(tmp_path):
    lang = _dl(["a/one"])
    assert check_detail_pages(lang, tmp_path / "missing.html") == []


def test_catalog_check_now_validates_detail_pages(fixtures_repo, monkeypatch, tmp_path, capsys):
    # fixture has site/fake/alpha-{one,two}.html (Step 1) -> rc 0
    monkeypatch.chdir(fixtures_repo)
    rc = main(["catalog-check", "--lang", "fake"])  # main imported above
    assert rc == 0


def test_catalog_check_flags_missing_detail(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    (repo / "site" / "fake" / "alpha-one.html").unlink()   # remove one detail page
    monkeypatch.chdir(repo)
    rc = main(["catalog-check", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 1
    assert "alpha-one" in out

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

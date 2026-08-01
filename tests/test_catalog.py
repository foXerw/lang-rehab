from track.catalog import parse_catalog_page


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

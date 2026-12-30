import shutil

from track.__main__ import main


def test_list_outputs_lessons_in_order(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["list", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 0
    assert out.index("01-one") < out.index("02-two")
    assert "Lesson One" in out and "Lesson Two" in out


def test_next_picks_first_unlocked(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["next", "--lang", "fake"])
    assert rc == 0
    assert "01-one" in capsys.readouterr().out


def test_run_reports_result(fixtures_repo, monkeypatch, capsys, tmp_path):
    monkeypatch.chdir(shutil.copytree(fixtures_repo, tmp_path / "repo"))
    rc = main(["run", "--lang", "fake", "01-one"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "PASS" in out or "FAIL" in out


def test_map_writes_progress_md(fixtures_repo, monkeypatch, tmp_path, capsys):
    # Run against an isolated copy so `map` writes progress.md into the temp
    # tree, not into the committed fixture repo (which would pollute git status).
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    monkeypatch.chdir(repo)
    rc = main(["map"])
    assert rc == 0
    assert (repo / "progress.md").is_file()


def test_catalog_check_clean(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["catalog-check", "--lang", "fake"])
    assert rc == 0
    assert "一致" in capsys.readouterr().out


def test_catalog_check_all_langs_default(fixtures_repo, monkeypatch, capsys):
    # fixture repo only has the fake language → default (no --lang) checks it
    monkeypatch.chdir(fixtures_repo)
    rc = main(["catalog-check"])
    assert rc == 0
    assert "一致" in capsys.readouterr().out


def test_catalog_check_detects_mismatch(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    (repo / "site" / "fake.html").write_text(
        "<ul>"
        '<li data-feature="fake/alpha/one" data-status="available">one</li>'
        '<li data-feature="fake/alpha/two" data-status="available">two</li>'
        '<li data-feature="fake/alpha/three" data-status="available">three</li>'
        "</ul>",
        encoding="utf-8",
    )
    monkeypatch.chdir(repo)
    rc = main(["catalog-check", "--lang", "fake"])
    out = capsys.readouterr().out
    assert rc == 1
    assert "fake/alpha/three" in out      # available 但无 lesson


def test_catalog_check_missing_page(fixtures_repo, monkeypatch, tmp_path, capsys):
    repo = tmp_path / "repo"
    shutil.copytree(fixtures_repo, repo)
    (repo / "site" / "fake.html").unlink()
    monkeypatch.chdir(repo)
    rc = main(["catalog-check", "--lang", "fake"])
    assert rc == 1
    assert "未找到" in capsys.readouterr().out

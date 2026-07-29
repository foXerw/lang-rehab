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


def test_run_reports_result(fixtures_repo, monkeypatch, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["run", "--lang", "fake", "01-one"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "PASS" in out or "FAIL" in out


def test_map_writes_progress_md(fixtures_repo, monkeypatch, tmp_path, capsys):
    monkeypatch.chdir(fixtures_repo)
    rc = main(["map"])
    assert rc == 0
    assert (fixtures_repo / "progress.md").is_file()

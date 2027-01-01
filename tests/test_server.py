from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
import json

import pytest

from track.__main__ import main
from track.model import discover_languages
from track.server import make_server

ROOT = Path(__file__).parents[1]


@pytest.fixture
def client(tmp_path):
    lang = next(lang for lang in discover_languages(ROOT) if lang.key == "python")
    site = tmp_path / "site"
    site.mkdir()
    (site / "index.html").write_text("workbench")
    (tmp_path / "other.html").write_text("private")
    with make_server(tmp_path, [lang], 0) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        host, port = server.server_address

        def request(path, body=None, **headers):
            conn = HTTPConnection(host, port, timeout=10)
            try:
                conn.request("GET" if body is None else "POST", path,
                             None if body is None else json.dumps(body), headers)
                resp = conn.getresponse()
                return resp.status, resp.read()
            finally:
                conn.close()

        try:
            yield request, f"http://{host}:{port}"
        finally:
            server.shutdown()
            thread.join()


def test_only_same_origin_graded_submissions(client, tmp_path):
    request, origin = client
    assert request("/") == (200, b"workbench")
    assert request("/../other.html")[0] == 404
    assert request("/", Host="other.example")[0] == 403
    assert request("/api/session")[0] == 403
    _, data = request("/api/session", **{"X-Rehab": "workbench"})
    session = json.loads(data)
    headers = {"Origin": origin, "Content-Type": "application/json", "X-Rehab": session["token"]}
    body = {"id": "py/basics/hello", "code": "def greet(name): return 'wrong'"}
    for bad in [{"Origin": "https://other.example"}, {"X-Rehab": "fake"}, {"Content-Type": "text/plain"}]:
        assert request("/api/run", body, **{**headers, **bad})[0] == 403
    large = {**body, "code": "x" * 64000}
    assert request("/api/run", large, **{**headers, "X-Rehab": "bad"})[0] == 403
    assert request("/api/run", {**body, "id": "../../x"}, **headers)[0] == 400
    assert not (tmp_path / "progress.json").exists()
    failed = json.loads(request("/api/run", body, **headers)[1])
    assert not failed["ok"] and "AssertionError" in failed["output"]
    assert failed["progress"]["lessons"][body["id"]]["state"] == "retry"
    body["code"] = 'def greet(name): return f"Hello, {name}!"'
    passed = json.loads(request("/api/run", body, **headers)[1])
    assert passed["ok"] and passed["progress"]["lessons"][body["id"]]["due"]
    assert passed["progress"]["plans"]["python"][0] == "py/basics/types"
    assert json.loads(request("/api/progress")[1]) == passed["progress"]


def test_cli_records_single_run_and_advances(fixtures_repo, tmp_path, monkeypatch, capsys):
    from shutil import copytree
    repo = copytree(fixtures_repo, tmp_path / "repo")
    monkeypatch.chdir(repo)
    assert main(["--lang", "fake", "run", "1"]) == 0
    assert json.loads((repo / "progress.json").read_text())["fake/alpha/one"]["attempts"] == 1
    capsys.readouterr()
    assert main(["plan", "--lang", "fake", "-n", "1"]) == 0
    output = capsys.readouterr().out
    assert "02-two" in output and "01-one" not in output


def test_doctor_is_same_origin_and_accepts_only_known_languages(client, tmp_path):
    request, origin = client
    session = json.loads(request("/api/session", **{"X-Rehab": "workbench"})[1])
    headers = {"Origin": origin, "Content-Type": "application/json", "X-Rehab": session["token"]}
    body = {"lang": "python"}
    for bad in [{"Origin": "https://other.example"}, {"X-Rehab": "bad"}, {"Content-Type": "text/plain"}]:
        assert request("/api/doctor", body, **{**headers, **bad})[0] == 403
    for invalid in [{"lang": "sql"}, {"lang": "../python"}, {"lang": "python", "full": "yes"}, {}]:
        assert request("/api/doctor", invalid, **headers)[0] == 400
    status, raw = request("/api/doctor", body, **headers)
    assert status == 200
    report = json.loads(raw)
    assert report["key"] == "python" and report["ok"] and not report["full"]
    assert not (tmp_path / "progress.json").exists()

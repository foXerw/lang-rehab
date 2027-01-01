"""Single-user, loopback-only UI. Submitted programs run with the user's permissions."""
from __future__ import annotations

import json
import mimetypes
import secrets
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Lock
from urllib.parse import urlsplit

from track.doctor import diagnose
from track.model import Language
from track.report import ProgressStore
from track.runner import Runner, stage_answer
from track.study import record_result, snapshot
from track.workbench import catalog


def make_server(root: Path, languages: list[Language], port: int) -> ThreadingHTTPServer:
    site = (root / "site").resolve()
    progress = root / "progress.json"
    lessons = {x.id: (lang, x) for lang in languages for x in lang.lessons}
    courses = catalog(languages)
    tracks = {lang.key: lang for lang in languages}
    token = secrets.token_urlsafe(32)
    runner = Runner()
    busy = Lock()

    def current():
        return snapshot(languages, ProgressStore(progress), date.today())

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def send(self, data, code=200, mime="application/json"):
            if not isinstance(data, bytes):
                data = json.dumps(data, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", mime + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Cross-Origin-Resource-Policy", "same-origin")
            self.send_header("Content-Security-Policy", "default-src 'self'; style-src 'self' 'unsafe-inline'; "
                             "object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'none'")
            self.end_headers()
            self.wfile.write(data)

        def allowed_host(self):
            return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

        def do_GET(self):
            if not self.allowed_host():
                return self.send_error(403)
            path = urlsplit(self.path).path
            if path == "/api/session":
                if self.headers.get("X-Rehab") != "workbench":
                    return self.send_error(403)
                return self.send(dict(token=token, progress=current(), courses=courses))
            if path == "/api/progress":
                return self.send(current())
            file = (site / (path.lstrip("/") or "index.html")).resolve()
            if not file.is_relative_to(site) or file.suffix not in {".html", ".js", ".svg", ".css"} or not file.is_file():
                return self.send_error(404)
            self.send(file.read_bytes(), mime=mimetypes.guess_type(file.name)[0] or "text/plain")

        def do_POST(self):
            try:
                size = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                return self.send_error(400)
            if not 0 < size <= 128 * 1024:
                return self.send({"error": "请将代码控制在 128 KB 以内。"}, 413)
            # Windows may reset a socket closed with unread request data. Drain only
            # the bounded body, and never parse or execute it before auth checks.
            self.connection.settimeout(10)
            raw = self.rfile.read(size)
            if (not self.allowed_host() or self.path not in {"/api/run", "/api/doctor"}
                    or self.headers.get("Origin") != f"http://{self.headers['Host']}"
                    or self.headers.get("Content-Type") != "application/json"
                    or self.headers.get("X-Rehab") != token):
                return self.send({"error": "请刷新本机训练页再试。"}, 403)
            try:
                data = json.loads(raw)
                if self.path == "/api/doctor":
                    lang = tracks[data["lang"]]
                    full = data.get("full", False)
                    if not isinstance(full, bool):
                        raise ValueError
                else:
                    lang, lesson = lessons[data["id"]]
                    code = data["code"]
                    if not isinstance(code, str) or not code.strip():
                        raise ValueError
            except (ValueError, KeyError, TypeError):
                return self.send({"error": "语言、练习编号或请求内容无效。"}, 400)
            if not busy.acquire(blocking=False):
                return self.send({"error": "正在运行练习或检查环境，请稍后再试。"}, 409)
            try:
                if self.path == "/api/doctor":
                    return self.send(diagnose(lang, full=full))
                staged = stage_answer(lang, lesson, root / ".rehab", code)
                result = runner.check(staged, lesson)
                record_result(progress, lesson, result, date.today())
                self.send(dict(ok=result.ok, phase=result.phase, output=result.output, progress=current()))
            except (OSError, ValueError) as exc:
                self.send({"error": str(exc)}, 500)
            finally:
                busy.release()

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(root: Path, languages: list[Language], port: int, *, open_browser: bool = False) -> int:
    with make_server(root, languages, port) as server:
        print("仅供个人本机使用。提交的代码将以当前用户权限运行，请只运行可信代码。")
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"{url}   Ctrl+C 停止", flush=True)
        if open_browser:
            import webbrowser
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0

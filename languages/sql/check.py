"""Run one query on each independent, in-memory fixture."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys


def check(folder: Path) -> None:
    query = (folder / "exercise.sql").read_text(encoding="utf-8")
    cases = (folder / "test.sql").read_text(encoding="utf-8").split("-- case\n")[1:]
    if not cases:
        raise ValueError("缺少测试数据")
    for index, case in enumerate(cases, 1):
        setup, expected = case.split("-- expected ")
        rows = json.loads(expected)
        with closing(sqlite3.connect(":memory:")) as db:
            db.executescript(setup)
            db.execute("PRAGMA query_only = ON")
            db.set_authorizer(lambda op, *_: sqlite3.SQLITE_OK if op in {
                sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION,
                sqlite3.SQLITE_RECURSIVE,
            } else sqlite3.SQLITE_DENY)
            cursor = db.execute(query)
            if not cursor.description:
                raise ValueError("请提交一条查询")
            actual = [list(row) for row in cursor.fetchmany(len(rows) + 1)]
            if actual != rows:
                raise ValueError(f"用例 {index} 期望 {rows}，实际 {actual}（最多展示多出的一行）")
    print("PASS")


if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]))
    except (sqlite3.Error, ValueError) as exc:
        sys.exit(str(exc))

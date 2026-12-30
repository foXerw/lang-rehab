import sys
from exercise import is_python_312_plus


def test_version_check(monkeypatch):
    for version, expected in [((3, 9), False), ((3, 11), False), ((3, 12), True), ((4, 0), True)]:
        monkeypatch.setattr(sys, "version_info", version)
        assert is_python_312_plus() is expected

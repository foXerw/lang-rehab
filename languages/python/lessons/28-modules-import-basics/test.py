import runpy
from pathlib import Path

from exercise import is_main


def test_import_vs_script():
    assert is_main() is False
    script = runpy.run_path(str(Path(__file__).with_name("exercise.py")), run_name="__main__")
    assert script["is_main"]() is True

import os
from pathlib import Path
import subprocess
import sys


def test_package_imports():
    import track
    assert track.__version__ == "0.1.0"


def test_console_help_exits_zero():
    # __main__ may not have subcommands yet; --help must still exit 0.
    proc = subprocess.run(
        [sys.executable, "-m", "track", "--help"], capture_output=True, text=True,
        env={**os.environ, "PYTHONPATH": str(Path(__file__).parents[1] / "tools")},
        encoding="utf-8"
    )
    assert proc.returncode == 0
    assert "usage" in proc.stdout.lower()

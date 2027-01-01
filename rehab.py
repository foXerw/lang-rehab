"""Run from a source checkout, without installing a global track command."""
import sys
from pathlib import Path

if sys.version_info < (3, 11):
    sys.exit("LangRehab 需要 Python 3.11 或更新版本，当前为 " + sys.version.split()[0])

sys.path.insert(0, str(Path(__file__).resolve().parent / "tools"))

from track.__main__ import main

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:] or ["serve"]))

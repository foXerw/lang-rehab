@echo off
cd /d "%~dp0"
python -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>&1
if not errorlevel 1 (
    python rehab.py serve --open
) else (
    py -3 -c "import sys; sys.exit(sys.version_info < (3, 11))" >nul 2>&1
    if errorlevel 1 (
        echo LangRehab requires Python 3.11+ on PATH. Please install Python and reopen this launcher.
        pause
        exit /b 1
    )
    py -3 rehab.py serve --open
)
if errorlevel 1 pause

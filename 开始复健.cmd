@echo off
cd /d "%~dp0"
python rehab.py serve --open
if errorlevel 1 pause

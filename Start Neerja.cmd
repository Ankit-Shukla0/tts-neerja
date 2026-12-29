@echo off
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" set "PATH=%CD%\.venv\Scripts;%PATH%"
python -c "import urllib.request; assert b'Loacal Volcal' in urllib.request.urlopen('http://127.0.0.1:18765/',timeout=2).read(500)" 2>nul
if not errorlevel 1 (
 start "" http://127.0.0.1:18765/
 exit /b
)
python Neerja.py
if errorlevel 1 pause


@echo off
setlocal
cd /d "%~dp0"
set "CMD="
where py >nul 2>&1
if not errorlevel 1 set "CMD=py -3"
if not defined CMD (
  where python >nul 2>&1
  if not errorlevel 1 set "CMD=python"
)
if not defined CMD (
  echo Python 3 is required for the local preview.
  echo Install Python 3 from https://www.python.org/downloads/windows/
  pause
  exit /b 1
)
echo Starting local-only HTTP preview at http://127.0.0.1:8765/
start "Portfolio V2 preview server" cmd /k "%CMD% -m http.server 8765 --bind 127.0.0.1"
timeout /t 2 /nobreak >nul
start "" "http://127.0.0.1:8765/"
echo Keep the server window open to use the preview.
endlocal

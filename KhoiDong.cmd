@echo off
setlocal
cd /d "%~dp0"
where ffmpeg >nul 2>&1 || goto need
where ffprobe >nul 2>&1 || goto need
if not exist .venv\Scripts\python.exe (
  py -3 -m venv .venv || python -m venv .venv || goto fail
)
.venv\Scripts\python.exe -c "import PIL" 2>nul || .venv\Scripts\python.exe -m pip install "Pillow>=10" || goto fail
start "" /b cmd /c "timeout /t 2 /nobreak >nul & start http://127.0.0.1:8765"
.venv\Scripts\python.exe studio.py
goto fail
:need
echo Can FFmpeg va FFprobe trong PATH. Cai bang winget install Gyan.FFmpeg
:fail
pause

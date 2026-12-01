@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
cd /d "%~dp0..\vcrm-final-main\Codigo"
echo.
echo   python -m src.app.main --source "%~dp0video_externo\video_teste.mp4" --weights models/fire_smoke_indoor.pt --show --no-telegram
echo.
"%~dp0..\.venv\Scripts\python.exe" -m src.app.main --source "%~dp0video_externo\video_teste.mp4" --weights models/fire_smoke_indoor.pt --show --no-telegram
pause

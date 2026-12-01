@echo off
chcp 65001 >nul
set PYTHONIOENCODING=utf-8
cd /d "%~dp0..\vcrm-final-main\Codigo"
set "VIDEO=%~1"
if "%VIDEO%"=="" set "VIDEO=%~dp0video_dataset_teste.mp4"
echo.
echo   python -m src.app.main --source "%VIDEO%" --show --no-telegram
echo.
"%~dp0..\.venv\Scripts\python.exe" -m src.app.main --source "%VIDEO%" --show --no-telegram
pause

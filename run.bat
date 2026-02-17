@echo off
echo UrbanFlow AI - Traffic Management System
echo.

if "%1"=="sumo" (
    echo Starting SUMO Traffic Controller...
    cd python_control
    call ..\\.venv\\Scripts\\python.exe sumo_controller.py
    pause
) else if "%1"=="dashboard" (
    echo Starting Streamlit Dashboard...
    cd dashboard
    call ..\\.venv\\Scripts\\streamlit run app.py
    pause
) else if "%1"=="both" (
    echo Starting both SUMO and Dashboard...
    echo Open this in one terminal for SUMO:
    echo   python_control\sumo_controller.py
    echo Open this in another terminal for Dashboard:
    echo   dashboard app.py
    pause
) else (
    echo Usage: run.bat [command]
    echo.
    echo Commands:
    echo   sumo       - Run SUMO traffic controller
    echo   dashboard  - Run Streamlit dashboard
    echo   both       - Instructions for running both
    echo.
    echo Example:
    echo   run.bat sumo
    pause
)

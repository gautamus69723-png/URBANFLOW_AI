@echo off
cd /d "%~dp0"
echo Starting UrbanFlow AI System...
start cmd /k python vehicle_counter.py
timeout /t 3
start cmd /k streamlit run dashboard.py

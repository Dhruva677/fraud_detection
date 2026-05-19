@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat
streamlit run src/dashboard.py --server.port=8501 --server.address=127.0.0.1 --logger.level=error
pause

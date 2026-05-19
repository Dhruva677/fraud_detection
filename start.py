#!/usr/bin/env python
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
venv_python = BASE_DIR / '.venv' / 'Scripts' / 'python.exe'
python_executable = str(venv_python) if venv_python.exists() else sys.executable

dashboard_script = BASE_DIR / 'src' / 'dashboard.py'

subprocess.run([
    python_executable,
    '-m', 'streamlit',
    'run',
    str(dashboard_script),
    '--server.port=8501',
    '--server.address=127.0.0.1'
], check=True)

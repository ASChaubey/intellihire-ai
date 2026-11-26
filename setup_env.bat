@echo off
TITLE Setup IntelliHire AI Environment
echo =====================================================================
echo Setting up IntelliHire AI - Smart Resume Screening System...
echo =====================================================================
cd /d "%~dp0"

echo Upgrading pip and installing requirements...
pip install -r requirements.txt

echo Running automated system verification tests...
python -m unittest discover -s . -p "test_intellihire.py"

echo =====================================================================
echo Setup Complete! Double-click 'run_app.bat' to launch the web dashboard.
echo =====================================================================
pause

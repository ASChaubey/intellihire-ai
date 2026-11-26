@echo off
TITLE IntelliHire AI - Smart Resume Screening System
echo =====================================================================
echo Starting IntelliHire AI - Smart Resume Screening System...
echo =====================================================================
cd /d "%~dp0"

set "PYTHON_EXE=%LOCALAPPDATA%\Programs\Python\Python313\python.exe"

IF EXIST "%PYTHON_EXE%" (
    echo [OK] Found Python at %PYTHON_EXE%
    "%PYTHON_EXE%" -m streamlit run app.py --server.port 8502 --browser.gatherUsageStats false
    goto END
)

where python >nul 2>&1
IF %ERRORLEVEL% EQU 0 (
    echo [OK] Using system python...
    python -m streamlit run app.py --server.port 8502 --browser.gatherUsageStats false
    goto END
)

where py >nul 2>&1
IF %ERRORLEVEL% EQU 0 (
    echo [OK] Using py launcher...
    py -m streamlit run app.py --server.port 8502 --browser.gatherUsageStats false
    goto END
)

echo.
echo [ERROR] Python not found! Please ensure Python 3.10+ is installed.
echo.

:END
pause

@echo off
chcp 65001 > nul
echo ========================================================
echo Запуск веб-калькулятора оценки земельного участка
echo ========================================================
py -3.12 -m streamlit run "%~dp0app_regression_streamlit.py"
if %errorlevel% neq 0 (
    echo.
    echo Ошибка при запуске через py -3.12, пробуем через python:
    python -m streamlit run "%~dp0app_regression_streamlit.py"
)
pause

@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

REM Проверяем, что переданы аргументы
if "%~1"=="" (
    echo Ошибка: Не указаны файлы для конвертации
    echo.
    echo Использование:
    echo   convert_png_to_jpg_simple.bat файл1.png [файл2.png] ...
    echo   convert_png_to_jpg_simple.bat --delete файл1.png [файл2.png] ...
    echo.
    pause
    exit /b 1
)

REM Получаем путь к Python скрипту
set "SCRIPT_PATH=%~dp0png_to_jpg_simple.py"

REM Проверяем существование скрипта
if not exist "%SCRIPT_PATH%" (
    echo Ошибка: Не найден файл png_to_jpg_simple.py
    echo Убедитесь, что он находится в той же папке, что и этот batch файл
    pause
    exit /b 1
)

REM Проверяем, установлен ли Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Ошибка: Python не установлен или не добавлен в PATH
    echo Установите Python с сайта https://python.org
    pause
    exit /b 1
)

REM Проверяем, установлена ли библиотека Pillow
python -c "from PIL import Image" >nul 2>&1
if errorlevel 1 (
    echo Устанавливаем необходимую библиотеку Pillow...
    python -m pip install Pillow
    if errorlevel 1 (
        echo Ошибка: Не удалось установить библиотеку Pillow
        pause
        exit /b 1
    )
)

REM Запускаем Python скрипт с переданными файлами
echo Запуск конвертера PNG в JPG...
echo.
python "%SCRIPT_PATH%" %*

REM Если скрипт завершился с ошибкой, показываем сообщение
if errorlevel 1 (
    echo.
    echo Произошла ошибка при выполнении скрипта
    pause
)

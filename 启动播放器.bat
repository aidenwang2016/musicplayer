@echo off
chcp 65001 >nul
title 本地音视频播放器

cd /d "%~dp0"

echo ========================================
echo 作者AIDEN
echo 正在检查 Python 环境...
echo ========================================

where python >nul 2>nul
if %errorlevel%==0 (
    python server.py
    goto end
)

where py >nul 2>nul
if %errorlevel%==0 (
    py server.py
    goto end
)

echo.
echo 没有找到 Python。
echo 请先安装 Python，安装时勾选 Add Python to PATH。
echo.
pause

:end

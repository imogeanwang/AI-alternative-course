@echo off
title Zotero PDF2ZH Server

cd /d "C:\Users\ZhuanZ\Downloads\zotero-pdf2zh-main\zotero-pdf2zh-main"

echo Starting Zotero PDF2ZH Server...
echo.

uv run --python 3.15 --default-index https://pypi.org/simple --with-requirements server/requirements.txt server/server.py

echo.
echo Server stopped.
pause

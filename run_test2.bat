@echo off
python -m venv .venv
call .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
if exist allure-results rmdir /s /q allure-results
behave -D headless=true
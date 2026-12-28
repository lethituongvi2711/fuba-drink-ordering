@echo off
cd /d "%~dp0"
start "Fuba Menu API (5002)" cmd /k "python backend/menu_api.py"
start "Fuba Order API (5001)" cmd /k "python backend/order_api.py"
start "Fuba Frontend (5500)" cmd /k "python -m http.server 5500 -d frontend"
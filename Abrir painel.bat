@echo off
title Painel de mercado (TV)
cd /d "%~dp0"

rem Fecha um servidor antigo que tenha ficado aberto
for /f "tokens=5" %%p in ('netstat -ano ^| findstr "127.0.0.1:8770" ^| findstr LISTENING') do taskkill /pid %%p /f >nul 2>&1

rem Com Python: liga o servidor (noticias em portugues). Sem Python: abre o arquivo direto.
set "ENDERECO=file:///%~dp0index.html"
set "ENDERECO=%ENDERECO:\=/%"
python -c "import sys" >nul 2>&1
if %errorlevel%==0 (
  start "Painel TV - servidor" /min python servidor.py
  timeout /t 3 /nobreak >nul
  set "ENDERECO=http://localhost:8770"
)

rem Abre em tela cheia (Chrome; se nao tiver, Edge). Para sair: Alt+F4.
set "CHROME=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
if not exist "%CHROME%" set "CHROME=%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"

if exist "%CHROME%" (
  start "" "%CHROME%" --kiosk --user-data-dir="%LOCALAPPDATA%\PainelTV" --no-first-run --noerrdialogs --disable-session-crashed-bubble --disable-infobars --autoplay-policy=no-user-gesture-required "%ENDERECO%"
) else (
  start "" msedge --kiosk "%ENDERECO%" --edge-kiosk-type=fullscreen --no-first-run
)

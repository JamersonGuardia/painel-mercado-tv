@echo off
rem Liga o servidor das noticias e abre o painel numa aba comum do navegador padrao,
rem para transmitir/espelhar na TV. Fechar esta janela preta desliga as noticias.
title Painel TV - servidor (pode minimizar)
cd /d "%~dp0"
for /f "tokens=5" %%p in ('netstat -ano ^| findstr "127.0.0.1:8770" ^| findstr LISTENING') do taskkill /pid %%p /f >nul 2>&1
start "" "http://localhost:8770"
python servidor.py

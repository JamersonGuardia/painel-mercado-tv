@echo off
rem Cria um atalho do "Abrir painel.bat" na Inicializacao do Windows deste usuario.
rem Para desfazer: Win+R, shell:startup, apague o atalho "Painel TV".
cd /d "%~dp0"
powershell -NoProfile -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Startup')+'\Painel TV.lnk'); $s.TargetPath='%~dp0Abrir painel.bat'; $s.WorkingDirectory='%~dp0'; $s.WindowStyle=7; $s.Save()"
echo.
echo Pronto: o painel vai abrir sozinho sempre que este PC ligar e entrar no Windows.
pause

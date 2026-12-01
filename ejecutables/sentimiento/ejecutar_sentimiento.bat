@echo off
rem SocialPulse 3.4.2 - doble clic para ejecutar todo el proceso
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0ejecutar_sentimiento.ps1" %*
pause

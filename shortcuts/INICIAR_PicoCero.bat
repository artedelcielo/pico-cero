@echo off
title PicoCero - Servidor Local
echo Iniciando PicoCero Gourmet...
cd /d "c:\Users\OctoPC\diamond-adsense-venture"
start /b npm run dev
timeout /t 5
start http://localhost:3000
echo Servidor iniciado en http://localhost:3000. No cierres esta ventana mientras trabajes.
pause

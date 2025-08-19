@echo off
echo 🚀 Démarrage du monitoring CryptoViz
echo ======================================

REM Vérifier que Docker est disponible
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker n'est pas installé ou non démarré
    pause
    exit /b 1
)

REM Vérifier que CryptoViz est démarré
echo 🔍 Vérification de CryptoViz...
for /f %%i in ('docker ps --filter "name=cryptoviz" --format "{{.Names}}" ^| find /c /v ""') do set CRYPTOVIZ_COUNT=%%i

if %CRYPTOVIZ_COUNT% EQU 0 (
    echo ⚠️  Aucun container CryptoViz détecté
    echo 💡 Démarrez d'abord CryptoViz avec : docker-compose up -d
    set /p CONTINUE="Continuer quand même ? (y/N) "
    if /i not "%CONTINUE%"=="y" (
        exit /b 1
    )
) else (
    echo ✅ CryptoViz détecté (%CRYPTOVIZ_COUNT% containers)
)

REM Démarrer le monitoring
echo 🚀 Démarrage des services de monitoring...
cd /d "%~dp0"
docker-compose up -d

REM Attendre que les services soient prêts
echo ⏳ Attente des services...
timeout /t 10 /nobreak >nul

REM Vérifier l'état
echo 📊 État des services :
docker-compose ps

echo.
echo ✅ Monitoring démarré !
echo 🌐 Accès Grafana : http://localhost:3000 (admin/cryptoviz123)
echo 📈 Accès Prometheus : http://localhost:9090
echo.
echo Pour arrêter : docker-compose down
pause

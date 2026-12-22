@echo off
rem Lance l'API (port 5000) et le site (port 3000), chacun dans sa fenetre.
rem Pour arreter : fermer les deux fenetres.
cd /d "%~dp0"

netstat -an | findstr /C:":5000 " | findstr "LISTENING" >nul && goto occupe
netstat -an | findstr /C:":3000 " | findstr "LISTENING" >nul && goto occupe

rem Premiere fois : installation des dependances de l'API
if exist "quiz-api\venv\Scripts\flask.exe" goto site
set "PY=python"
where py >nul 2>&1 && set "PY=py"
%PY% -m venv quiz-api\venv || goto erreur
quiz-api\venv\Scripts\python.exe -m pip install -r quiz-api\requirements.txt || goto erreur

:site
rem Premiere fois : installation des dependances du site
if exist "frontend\node_modules\.bin\vite.cmd" goto lancer
cd frontend
call npm.cmd ci || goto erreur
cd ..

:lancer
start "Quiz - API" cmd /k quiz-api\venv\Scripts\python.exe -m flask --app quiz-api\app.py run --debug
cd frontend
start "Quiz - Site" cmd /k npm.cmd run dev -- --strictPort --open
exit /b 0

:occupe
echo Le port 5000 ou 3000 est deja utilise : ferme d'abord l'ancien serveur ou le container Docker.
pause
exit /b 1

:erreur
echo L'installation a echoue. Verifie que Python et Node sont installes et que le reseau fonctionne.
pause
exit /b 1

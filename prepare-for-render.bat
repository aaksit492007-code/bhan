@echo off
echo ========================================
echo  Render Deployment Preparation Script
echo ========================================
echo.

echo Checking if Git is installed...
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from: https://git-scm.com/download/win
    pause
    exit /b 1
)

echo Git is installed!
echo.

echo Checking if you have a .env file...
if exist .env (
    echo WARNING: .env file exists - make sure it's in .gitignore!
) else (
    echo No .env file found - that's OK, you'll set variables in Render.
)
echo.

echo Checking required files...
set MISSING=0

if not exist bot.py (
    echo [X] bot.py - MISSING!
    set MISSING=1
) else (
    echo [OK] bot.py
)

if not exist config.py (
    echo [X] config.py - MISSING!
    set MISSING=1
) else (
    echo [OK] config.py
)

if not exist requirements.txt (
    echo [X] requirements.txt - MISSING!
    set MISSING=1
) else (
    echo [OK] requirements.txt
)

if not exist render.yaml (
    echo [X] render.yaml - MISSING!
    set MISSING=1
) else (
    echo [OK] render.yaml
)

if not exist Procfile (
    echo [X] Procfile - MISSING!
    set MISSING=1
) else (
    echo [OK] Procfile
)

echo.

if %MISSING%==1 (
    echo ERROR: Some required files are missing!
    echo Please make sure all files are present.
    pause
    exit /b 1
)

echo All required files are present!
echo.

echo Checking if .gitignore exists...
if not exist .gitignore (
    echo WARNING: .gitignore not found - creating it...
    echo __pycache__/ > .gitignore
    echo *.pyc >> .gitignore
    echo .env >> .gitignore
    echo *.log >> .gitignore
    echo .gitignore created!
) else (
    echo [OK] .gitignore exists
)
echo.

echo ========================================
echo  Ready for GitHub Push!
echo ========================================
echo.
echo Next steps:
echo 1. Create a GitHub repository (if you don't have one)
echo 2. Run these commands:
echo.
echo    git init
echo    git add .
echo    git commit -m "Ready for Render deployment"
echo    git branch -M main
echo    git remote add origin YOUR_GITHUB_REPO_URL
echo    git push -u origin main
echo.
echo 3. Then follow RENDER_DEPLOY.md guide
echo.
echo ========================================
pause


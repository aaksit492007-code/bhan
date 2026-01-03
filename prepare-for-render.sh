#!/bin/bash

echo "========================================"
echo " Render Deployment Preparation Script"
echo "========================================"
echo ""

echo "Checking if Git is installed..."
if ! command -v git &> /dev/null; then
    echo "ERROR: Git is not installed!"
    echo "Please install Git from: https://git-scm.com/downloads"
    exit 1
fi

echo "Git is installed!"
echo ""

echo "Checking if you have a .env file..."
if [ -f .env ]; then
    echo "WARNING: .env file exists - make sure it's in .gitignore!"
else
    echo "No .env file found - that's OK, you'll set variables in Render."
fi
echo ""

echo "Checking required files..."
MISSING=0

if [ ! -f bot.py ]; then
    echo "[X] bot.py - MISSING!"
    MISSING=1
else
    echo "[OK] bot.py"
fi

if [ ! -f config.py ]; then
    echo "[X] config.py - MISSING!"
    MISSING=1
else
    echo "[OK] config.py"
fi

if [ ! -f requirements.txt ]; then
    echo "[X] requirements.txt - MISSING!"
    MISSING=1
else
    echo "[OK] requirements.txt"
fi

if [ ! -f render.yaml ]; then
    echo "[X] render.yaml - MISSING!"
    MISSING=1
else
    echo "[OK] render.yaml"
fi

if [ ! -f Procfile ]; then
    echo "[X] Procfile - MISSING!"
    MISSING=1
else
    echo "[OK] Procfile"
fi

echo ""

if [ $MISSING -eq 1 ]; then
    echo "ERROR: Some required files are missing!"
    echo "Please make sure all files are present."
    exit 1
fi

echo "All required files are present!"
echo ""

echo "Checking if .gitignore exists..."
if [ ! -f .gitignore ]; then
    echo "WARNING: .gitignore not found - creating it..."
    cat > .gitignore << EOF
__pycache__/
*.pyc
.env
*.log
EOF
    echo ".gitignore created!"
else
    echo "[OK] .gitignore exists"
fi
echo ""

echo "========================================"
echo " Ready for GitHub Push!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Create a GitHub repository (if you don't have one)"
echo "2. Run these commands:"
echo ""
echo "   git init"
echo "   git add ."
echo "   git commit -m 'Ready for Render deployment'"
echo "   git branch -M main"
echo "   git remote add origin YOUR_GITHUB_REPO_URL"
echo "   git push -u origin main"
echo ""
echo "3. Then follow RENDER_DEPLOY.md guide"
echo ""
echo "========================================"


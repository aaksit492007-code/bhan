#!/bin/bash

echo "========================================"
echo " Push to GitHub Repository"
echo "========================================"
echo ""
echo "Repository: https://github.com/aaksit492007-code/bhan.git"
echo ""

echo "Step 1: Initializing Git (if not already done)..."
if [ ! -d .git ]; then
    git init
    echo "Git initialized!"
else
    echo "Git already initialized."
fi
echo ""

echo "Step 2: Adding all files..."
git add .
echo "Files added!"
echo ""

echo "Step 3: Committing changes..."
git commit -m "Initial commit - Telegram Key Redemption Bot ready for Render"
echo "Committed!"
echo ""

echo "Step 4: Setting branch to main..."
git branch -M main
echo "Branch set to main!"
echo ""

echo "Step 5: Adding remote repository..."
git remote remove origin 2>/dev/null
git remote add origin https://github.com/aaksit492007-code/bhan.git
echo "Remote added!"
echo ""

echo "Step 6: Pushing to GitHub..."
echo ""
echo "IMPORTANT: You may be prompted for GitHub credentials."
echo "If asked for username: aaksit492007-code"
echo "If asked for password: Use a Personal Access Token (not your password)"
echo ""
echo "To create a token:"
echo "1. Go to: https://github.com/settings/tokens"
echo "2. Click 'Generate new token (classic)'"
echo "3. Select 'repo' scope"
echo "4. Copy the token and use it as password"
echo ""
read -p "Press Enter to continue..."

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "========================================"
    echo " SUCCESS! Code pushed to GitHub!"
    echo "========================================"
    echo ""
    echo "Your code is now at:"
    echo "https://github.com/aaksit492007-code/bhan"
    echo ""
    echo "Next step: Deploy on Render!"
    echo "See RENDER_DEPLOY.md for instructions."
    echo ""
else
    echo ""
    echo "========================================"
    echo " ERROR: Push failed!"
    echo "========================================"
    echo ""
    echo "Possible reasons:"
    echo "1. Authentication failed - use Personal Access Token"
    echo "2. Repository doesn't exist or you don't have access"
    echo "3. Network issues"
    echo ""
    echo "Try manually:"
    echo "  git push -u origin main"
    echo ""
fi


# 🚀 START HERE - Deploy to Render in 5 Minutes!

Welcome! This guide will help you deploy your Telegram bot to Render **completely free** and **automatically**.

## 📖 Which Guide Should I Follow?

### 🎯 **For Step-by-Step Instructions**
👉 **Read: [RENDER_DEPLOY.md](RENDER_DEPLOY.md)**
- Detailed instructions with explanations
- Perfect for first-time deployment
- Includes troubleshooting tips

### ✅ **For Quick Checklist**
👉 **Use: [RENDER_CHECKLIST.md](RENDER_CHECKLIST.md)**
- Simple checklist format
- Check off items as you go
- Great for following along

## 🛠️ Quick Start (3 Steps)

### 1️⃣ Prepare Your Files
**Windows**: Double-click `prepare-for-render.bat`  
**Mac/Linux**: Run `bash prepare-for-render.sh`

This checks that all files are ready!

### 2️⃣ Push to GitHub
```bash
git init
git add .
git commit -m "Ready for Render"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_URL
git push -u origin main
```

### 3️⃣ Deploy on Render
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Click "New +" → "Background Worker"
4. Connect your repo
5. Set:
   - Build: `pip install -r requirements.txt`
   - Start: `python bot.py`
6. Add environment variables:
   - `TELEGRAM_BOT_TOKEN` = your token
   - `HARDCODED_EMAIL` = your email
7. Click "Create Background Worker"

**Done!** 🎉

## 📚 Full Guides

- **[RENDER_DEPLOY.md](RENDER_DEPLOY.md)** - Complete step-by-step guide
- **[RENDER_CHECKLIST.md](RENDER_CHECKLIST.md)** - Quick checklist
- **[HOSTING_GUIDE.md](HOSTING_GUIDE.md)** - All hosting options
- **[QUICK_DEPLOY.md](QUICK_DEPLOY.md)** - Multiple platforms

## ⚡ Need Help?

1. **Check the logs** in Render dashboard
2. **Read RENDER_DEPLOY.md** for detailed instructions
3. **Verify environment variables** are set correctly
4. **Test your bot token** with @BotFather

## 🎯 What You Need

Before starting, make sure you have:
- ✅ Telegram bot token (from [@BotFather](https://t.me/BotFather))
- ✅ Email address for redemptions
- ✅ GitHub account (free at github.com)

---

**Ready?** Open [RENDER_DEPLOY.md](RENDER_DEPLOY.md) and follow along! 🚀


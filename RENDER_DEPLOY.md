# 🚀 Automatic Render Deployment Guide

Follow these steps **exactly** to deploy your bot to Render in under 5 minutes!

## ✅ Pre-Deployment Checklist

Before starting, make sure you have:
- [ ] Your Telegram bot token (from [@BotFather](https://t.me/BotFather))
- [ ] Your email address for redemptions
- [ ] A GitHub account (free)
- [ ] Your code is ready (all files in this folder)

---

## Step 1: Push Code to GitHub (2 minutes)

### Option A: If you already have a GitHub repo

```bash
git add .
git commit -m "Ready for Render deployment"
git push
```

### Option B: If you need to create a new GitHub repo

1. **Go to [github.com](https://github.com)** and sign in
2. **Click the "+" icon** (top right) → **New repository**
3. **Name it**: `telegram-key-bot` (or any name you like)
4. **Make it Private** (recommended) or Public
5. **DON'T** initialize with README (we already have files)
6. **Click "Create repository"**

7. **In your project folder, run these commands** (Windows PowerShell or Command Prompt):

```bash
git init
git add .
git commit -m "Initial commit - Ready for Render"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

**Replace**:
- `YOUR_USERNAME` = your GitHub username
- `YOUR_REPO_NAME` = the repo name you created

**Example**:
```bash
git remote add origin https://github.com/johnsmith/telegram-key-bot.git
```

---

## Step 2: Deploy on Render (3 minutes)

### 2.1 Sign Up / Log In

1. **Go to [render.com](https://render.com)**
2. **Click "Get Started for Free"** (or "Log In" if you have an account)
3. **Click "Sign up with GitHub"**
4. **Authorize Render** to access your GitHub account
5. **Complete your profile** (just enter email and name)

### 2.2 Create Background Worker

1. **Click the blue "New +" button** (top right)
2. **Select "Background Worker"**

### 2.3 Connect Your Repository

1. **Under "Connect a repository"**, you'll see your GitHub repos
2. **Click "Connect"** next to your repository (the one you just pushed)
3. **If you don't see it**, click "Configure account" and make sure Render has access

### 2.4 Configure the Service

Fill in these settings:

- **Name**: `telegram-bot` (or any name)
- **Region**: Choose closest to you (e.g., `Oregon (US West)` or `Frankfurt (EU)`)
- **Branch**: `main` (should be auto-selected)
- **Root Directory**: Leave empty (or `.` if needed)
- **Runtime**: `Python 3` (auto-detected)
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python bot.py`

### 2.5 Add Environment Variables

**IMPORTANT**: You MUST add these or the bot won't work!

1. **Scroll down to "Environment Variables"** section
2. **Click "Add Environment Variable"**
3. **Add first variable**:
   - **Key**: `TELEGRAM_BOT_TOKEN`
   - **Value**: Paste your bot token from @BotFather
   - **Click "Save"**
4. **Click "Add Environment Variable" again**
5. **Add second variable**:
   - **Key**: `HARDCODED_EMAIL`
   - **Value**: Your email address (e.g., `yourname@gmail.com`)
   - **Click "Save"**

### 2.6 Deploy!

1. **Scroll to the bottom**
2. **Click "Create Background Worker"**
3. **Wait 2-3 minutes** for deployment to complete
4. **Watch the logs** - you should see:
   ```
   Installing dependencies...
   Starting bot...
   Bot is running... Press Ctrl+C to stop
   ```

### 2.7 Verify It's Working

1. **Check the logs** in Render dashboard (should show "Bot is running...")
2. **Open Telegram** and find your bot
3. **Send `/start`** - you should get a welcome message!
4. **Try redeeming a key** to test

**✅ Your bot is now live on Render!**

---

## Step 3: Keep It Alive (Prevent Sleep) - 2 minutes

Render free tier spins down after 15 minutes of inactivity. Let's prevent that!

### 3.1 Set Up UptimeRobot (Free)

1. **Go to [uptimerobot.com](https://uptimerobot.com)**
2. **Click "Sign Up"** (free forever)
3. **Create account** (email + password)
4. **Verify your email**

### 3.2 Add Monitor

1. **Click "Add New Monitor"**
2. **Monitor Type**: Select **"HTTP(s)"**
3. **Friendly Name**: `Telegram Bot Keep-Alive`
4. **URL**: 
   - Go back to Render dashboard
   - Copy your service URL (looks like: `https://telegram-bot-xxxx.onrender.com`)
   - Paste it here
5. **Monitoring Interval**: Select **"Every 5 minutes"**
6. **Click "Create Monitor"**

**Done!** UptimeRobot will ping your bot every 5 minutes to keep it awake.

---

## 🎉 Success!

Your bot is now:
- ✅ Deployed on Render (free)
- ✅ Running 24/7 (with UptimeRobot)
- ✅ Ready to redeem keys!

---

## 📋 Quick Reference

### View Logs
- Go to Render dashboard → Your service → "Logs" tab

### Update Bot
1. Make changes to your code
2. Push to GitHub: `git add . && git commit -m "Update" && git push`
3. Render auto-deploys (or click "Manual Deploy" in dashboard)

### Restart Bot
- Render dashboard → Your service → "Manual Deploy" → "Clear build cache & deploy"

### Check Status
- Render dashboard shows service status (green = running)

---

## ❓ Troubleshooting

### Bot not responding?
1. **Check Render logs** - Look for errors
2. **Verify environment variables** are set correctly
3. **Check bot token** is valid in @BotFather

### Bot keeps stopping?
- Make sure UptimeRobot is monitoring your service
- Check UptimeRobot dashboard - monitor should be green

### Deployment fails?
- Check logs in Render for error messages
- Verify `requirements.txt` is correct
- Make sure all files are pushed to GitHub

### "Module not found" error?
- Check `requirements.txt` has all dependencies
- Look at build logs in Render

---

## 🔗 Important Links

- **Render Dashboard**: [dashboard.render.com](https://dashboard.render.com)
- **UptimeRobot**: [uptimerobot.com](https://uptimerobot.com)
- **GitHub**: [github.com](https://github.com)
- **BotFather**: [@BotFather](https://t.me/BotFather) on Telegram

---

## 💡 Pro Tips

1. **Bookmark Render dashboard** for easy access
2. **Check logs regularly** to monitor bot health
3. **Keep UptimeRobot running** to prevent sleep
4. **Update code** by pushing to GitHub (auto-deploys)

---

**Need help?** Check the logs first - they usually tell you what's wrong!

**Your bot is ready to go! 🚀**


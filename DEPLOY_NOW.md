# 🚀 Deploy Your Bot NOW - Quick Guide

Your GitHub repository is ready: **https://github.com/aaksit492007-code/bhan.git**

## Step 1: Push Code to GitHub (2 minutes)

### Windows:
1. **Double-click `push-to-github.bat`**
2. Follow the prompts
3. If asked for password, use a **Personal Access Token** (see below)

### Mac/Linux:
1. **Run**: `bash push-to-github.sh`
2. Follow the prompts

### Manual Method (if scripts don't work):
```bash
git init
git add .
git commit -m "Initial commit - Ready for Render"
git branch -M main
git remote add origin https://github.com/aaksit492007-code/bhan.git
git push -u origin main
```

### 🔑 GitHub Personal Access Token

If Git asks for a password, you need a token:

1. Go to: **https://github.com/settings/tokens**
2. Click **"Generate new token (classic)"**
3. Name it: `Render Deployment`
4. Select scope: **`repo`** (check the box)
5. Click **"Generate token"**
6. **COPY THE TOKEN** (you won't see it again!)
7. Use this token as your password when Git prompts you

**Username**: `aaksit492007-code`  
**Password**: `YOUR_TOKEN_HERE` (the token you just created)

---

## Step 2: Deploy on Render (3 minutes)

### 2.1 Sign Up / Log In
1. Go to **[render.com](https://render.com)**
2. Click **"Get Started for Free"**
3. Click **"Sign up with GitHub"**
4. Authorize Render to access your GitHub

### 2.2 Create Background Worker
1. Click the blue **"New +"** button (top right)
2. Select **"Background Worker"**

### 2.3 Connect Repository
1. Under **"Connect a repository"**, you should see **"bhan"**
2. Click **"Connect"** next to it
3. If you don't see it, click **"Configure account"** and grant access

### 2.4 Configure Settings
Fill in these exact values:

- **Name**: `telegram-bot` (or any name)
- **Region**: Choose closest (e.g., `Oregon (US West)`)
- **Branch**: `main` (should be auto-selected)
- **Root Directory**: Leave empty
- **Runtime**: `Python 3` (auto-detected)
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python bot.py`

### 2.5 Add Environment Variables ⚠️ IMPORTANT!

1. Scroll down to **"Environment Variables"**
2. Click **"Add Environment Variable"**
3. Add first variable:
   - **Key**: `TELEGRAM_BOT_TOKEN`
   - **Value**: Your bot token from @BotFather
   - Click **"Save"**
4. Click **"Add Environment Variable"** again
5. Add second variable:
   - **Key**: `HARDCODED_EMAIL`
   - **Value**: Your email (e.g., `yourname@gmail.com`)
   - Click **"Save"**

### 2.6 Deploy!
1. Scroll to bottom
2. Click **"Create Background Worker"**
3. Wait 2-3 minutes
4. Watch the logs - you should see:
   ```
   Installing dependencies...
   Starting bot...
   Bot is running... Press Ctrl+C to stop
   ```

### 2.7 Test Your Bot
1. Open Telegram
2. Find your bot
3. Send `/start`
4. You should get a welcome message! ✅

---

## Step 3: Keep It Alive (2 minutes)

Render free tier sleeps after 15 minutes. Keep it awake:

### Set Up UptimeRobot (Free)
1. Go to **[uptimerobot.com](https://uptimerobot.com)**
2. Sign up (free forever)
3. Click **"Add New Monitor"**
4. Configure:
   - **Type**: `HTTP(s)`
   - **Name**: `Telegram Bot`
   - **URL**: Copy from Render dashboard (looks like `https://telegram-bot-xxxx.onrender.com`)
   - **Interval**: `Every 5 minutes`
5. Click **"Create Monitor"**

**Done!** Your bot will stay awake 24/7! 🎉

---

## ✅ Verification Checklist

- [ ] Code pushed to GitHub (check: https://github.com/aaksit492007-code/bhan)
- [ ] Render service created and deployed
- [ ] Environment variables set (`TELEGRAM_BOT_TOKEN` and `HARDCODED_EMAIL`)
- [ ] Bot responds to `/start` in Telegram
- [ ] UptimeRobot monitor created and running
- [ ] Render logs show "Bot is running..."

---

## 🆘 Troubleshooting

### "Repository not found" error?
- Make sure you're logged into GitHub
- Verify repository exists: https://github.com/aaksit492007-code/bhan
- Check you have push access

### "Authentication failed" when pushing?
- Use Personal Access Token (not password)
- See token creation steps above

### Bot not responding?
- Check Render logs for errors
- Verify environment variables are set correctly
- Test bot token with @BotFather

### Render deployment fails?
- Check build logs in Render dashboard
- Verify `requirements.txt` is correct
- Make sure all files are pushed to GitHub

---

## 📋 Quick Links

- **Your Repo**: https://github.com/aaksit492007-code/bhan
- **Render**: https://render.com
- **Render Dashboard**: https://dashboard.render.com
- **UptimeRobot**: https://uptimerobot.com
- **GitHub Tokens**: https://github.com/settings/tokens
- **BotFather**: [@BotFather](https://t.me/BotFather) on Telegram

---

## 🎯 What's Next?

After deployment:
1. **Monitor logs** in Render dashboard
2. **Test bot** with real keys
3. **Update code** by pushing to GitHub (auto-deploys)
4. **Check UptimeRobot** to ensure bot stays awake

---

**Your bot will be live in under 10 minutes!** 🚀

Need help? Check the logs first - they usually show what's wrong!


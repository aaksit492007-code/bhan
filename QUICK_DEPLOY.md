# Quick Deployment Guide

Choose your platform and follow the steps below.

## 🚀 Option 1: Render (Easiest - Recommended for Beginners)

### Steps:

1. **Push your code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin YOUR_GITHUB_REPO_URL
   git push -u origin main
   ```

2. **Deploy on Render**:
   - Go to [render.com](https://render.com)
   - Sign up with GitHub
   - Click "New +" → "Background Worker"
   - Connect your GitHub repository
   - Configure:
     - **Name**: `telegram-bot`
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python bot.py`
   - Add Environment Variables:
     - `TELEGRAM_BOT_TOKEN` = your bot token
     - `HARDCODED_EMAIL` = your email
   - Click "Create Background Worker"

3. **Keep it alive** (prevents sleep):
   - Sign up at [uptimerobot.com](https://uptimerobot.com) (free)
   - Add monitor for your Render service URL
   - Set interval to 5 minutes

**Done!** Your bot is now live. ✅

---

## 🚀 Option 2: Railway (Best Balance)

### Steps:

1. **Push to GitHub** (same as above)

2. **Deploy on Railway**:
   - Go to [railway.app](https://railway.app)
   - Sign up with GitHub
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Railway auto-detects Python
   - Add Environment Variables:
     - Go to Variables tab
     - Add `TELEGRAM_BOT_TOKEN`
     - Add `HARDCODED_EMAIL`
   - Deploy automatically starts

**Done!** Your bot is live. ✅

---

## 🚀 Option 3: Fly.io (Production Ready)

### Steps:

1. **Install Fly CLI**:
   ```bash
   # Windows (PowerShell)
   powershell -Command "iwr https://fly.io/install.ps1 -useb | iex"
   
   # Mac/Linux
   curl -L https://fly.io/install.sh | sh
   ```

2. **Sign up**:
   ```bash
   fly auth signup
   ```

3. **Deploy**:
   ```bash
   cd your-project-folder
   fly launch
   # Follow prompts, say "no" to Postgres/Redis
   ```

4. **Set secrets**:
   ```bash
   fly secrets set TELEGRAM_BOT_TOKEN=your_token_here
   fly secrets set HARDCODED_EMAIL=your_email@example.com
   ```

5. **Deploy**:
   ```bash
   fly deploy
   ```

**Done!** Your bot is live. ✅

---

## 🚀 Option 4: Oracle Cloud (Most Powerful - Free VPS)

See `DEPLOY_ORACLE_CLOUD.md` for detailed instructions.

**Quick version**:
1. Sign up at [oracle.com/cloud/free](https://www.oracle.com/cloud/free/)
2. Create Always Free VM (Ampere A1)
3. SSH into VM
4. Install Python: `sudo apt install python3 python3-pip git -y`
5. Clone repo or upload files
6. Install deps: `pip3 install -r requirements.txt`
7. Create `.env` file
8. Set up systemd service (see `DEPLOY_ORACLE_CLOUD.md`)
9. Start: `sudo systemctl start telegram-bot`

**Done!** Your bot runs 24/7. ✅

---

## 📋 Pre-Deployment Checklist

Before deploying, make sure:

- [ ] Your code is pushed to GitHub (for Render/Railway)
- [ ] You have your Telegram bot token from [@BotFather](https://t.me/BotFather)
- [ ] You have an email address for redemptions
- [ ] `requirements.txt` is up to date
- [ ] `.env` file is NOT committed to git (it's in `.gitignore`)

---

## 🔍 Verify Deployment

After deploying:

1. **Check logs** in your platform's dashboard
2. **Test in Telegram**: Send `/start` to your bot
3. **Try redeeming a key** to verify it works

---

## 🆘 Troubleshooting

**Bot not responding?**
- Check logs in platform dashboard
- Verify environment variables are set correctly
- Make sure bot token is valid

**Render bot sleeping?**
- Set up UptimeRobot to ping every 5 minutes
- Or upgrade to paid plan

**Railway out of credits?**
- Check usage in dashboard
- Free tier gives $5/month (usually enough)
- Wait for next month or upgrade

**Need help?**
- Check platform documentation
- Review logs for error messages
- Verify all environment variables are set

---

## 🎯 My Recommendation

**For beginners**: Start with **Render** + **UptimeRobot**
- Easiest setup
- Free forever
- Works reliably

**For production**: Use **Railway** or **Fly.io**
- More reliable
- Better performance
- Generous free tiers

**For maximum control**: Use **Oracle Cloud**
- Full VPS
- 24/7 uptime
- Most powerful

---

**Good luck with your deployment!** 🚀


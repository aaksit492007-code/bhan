# Free Hosting Guide for Telegram Bot

This guide covers the best **free and unlimited** hosting options for your Telegram bot.

## 🏆 Best Free Hosting Options

### 1. **Railway** ⭐ (Recommended)
**Free Tier**: $5/month credit (enough for small bots)
- ✅ Easy deployment
- ✅ Automatic HTTPS
- ✅ Environment variables support
- ✅ Free tier renews monthly
- ✅ No credit card required initially

**Setup Steps**:
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Connect your repository
5. Add environment variables in Railway dashboard
6. Deploy!

**Note**: Railway gives $5 free credit monthly. For a simple bot, this usually lasts the whole month.

---

### 2. **Render** ⭐ (Best for Always-Free)
**Free Tier**: Free web service (spins down after 15 min inactivity)
- ✅ Truly free forever
- ✅ Easy setup
- ✅ Auto-deploy from GitHub
- ⚠️ Spins down after inactivity (but wakes up on request)

**Setup Steps**:
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Create "New Web Service"
4. Connect your GitHub repo
5. Set:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python bot.py`
6. Add environment variables
7. Deploy!

**Keep-Alive**: Use a service like [UptimeRobot](https://uptimerobot.com) (free) to ping your bot every 5 minutes to prevent spin-down.

---

### 3. **Fly.io** ⭐ (Generous Free Tier)
**Free Tier**: 3 shared VMs, 3GB storage, 160GB outbound transfer
- ✅ Generous free tier
- ✅ Global edge network
- ✅ Great for production
- ⚠️ Requires credit card (but won't charge on free tier)

**Setup Steps**:
1. Install Fly CLI: `curl -L https://fly.io/install.sh | sh`
2. Sign up: `fly auth signup`
3. In your project: `fly launch`
4. Follow prompts
5. Set secrets: `fly secrets set TELEGRAM_BOT_TOKEN=xxx HARDCODED_EMAIL=xxx`
6. Deploy: `fly deploy`

---

### 4. **PythonAnywhere** (Free Tier)
**Free Tier**: Free account with limitations
- ✅ Simple setup
- ✅ Web-based console
- ⚠️ Limited to 1 web app
- ⚠️ Must be accessed daily or account expires
- ⚠️ Can't run 24/7 (scheduled tasks only)

**Setup Steps**:
1. Sign up at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Upload your files via Files tab
3. Create a scheduled task to run `python bot.py`
4. Set environment variables in Files → `.env`

**Note**: Free tier has limitations, but works for testing.

---

### 5. **Oracle Cloud Always Free** (VPS - Most Powerful)
**Free Tier**: 2 AMD VMs (1/8 OCPU, 1GB RAM each) or 4 ARM VMs (Ampere A1)
- ✅ Truly free forever
- ✅ Full VPS control
- ✅ Can run 24/7
- ⚠️ Requires credit card (but won't charge)
- ⚠️ More technical setup

**Setup Steps**:
1. Sign up at [oracle.com/cloud](https://www.oracle.com/cloud/free/)
2. Create Always Free VM (Ampere A1 shape recommended)
3. SSH into VM
4. Install Python and dependencies
5. Clone your repo
6. Set up systemd service (see below)
7. Run 24/7!

---

### 6. **Replit** (Free Tier)
**Free Tier**: Free forever, but with limitations
- ✅ Easy to use
- ✅ Built-in editor
- ⚠️ Spins down after inactivity
- ⚠️ Limited resources

**Setup Steps**:
1. Go to [replit.com](https://replit.com)
2. Create new Python Repl
3. Upload your files
4. Set environment variables in Secrets tab
5. Use [UptimeRobot](https://uptimerobot.com) to keep it alive

---

## 🚀 Quick Deployment Files

I've created deployment files for the easiest options. See files:
- `railway.json` - Railway configuration
- `render.yaml` - Render configuration
- `fly.toml` - Fly.io configuration (create if needed)
- `Procfile` - For Heroku/Render compatibility

---

## 💡 Recommended Setup

**For Beginners**: Use **Render** + **UptimeRobot**
- Render: Free hosting
- UptimeRobot: Free monitoring (pings every 5 min to prevent sleep)

**For Production**: Use **Railway** or **Fly.io**
- More reliable
- Better performance
- Generous free tiers

**For Maximum Control**: Use **Oracle Cloud Always Free**
- Full VPS
- Run 24/7
- Most powerful option

---

## 🔧 Keep Your Bot Alive (For Render/Replit)

Since Render spins down after inactivity, use a free monitoring service:

1. **UptimeRobot** (Recommended)
   - Sign up at [uptimerobot.com](https://uptimerobot.com)
   - Add monitor for your bot URL
   - Set interval to 5 minutes
   - Free forever, 50 monitors

2. **Cron-Job.org**
   - Free cron jobs
   - Ping your bot every 5 minutes

---

## 📝 Environment Variables Setup

For all platforms, you need to set:
```
TELEGRAM_BOT_TOKEN=your_bot_token_here
HARDCODED_EMAIL=your_email@example.com
```

**How to set**:
- **Railway**: Project → Variables tab
- **Render**: Environment tab
- **Fly.io**: `fly secrets set KEY=value`
- **PythonAnywhere**: Files → `.env` file
- **Oracle Cloud**: SSH and edit `.env` file

---

## 🎯 My Recommendation

**Start with Render + UptimeRobot**:
1. Easiest to set up
2. Truly free
3. Works reliably with keep-alive
4. Good for learning

**Upgrade to Railway or Fly.io** when you need:
- Better performance
- More reliability
- Production-ready hosting

---

## ❓ Troubleshooting

**Bot stops working**:
- Check if platform spun down (Render/Replit)
- Verify environment variables are set
- Check logs in platform dashboard

**Bot not responding**:
- Verify bot token is correct
- Check internet connection on host
- Review bot logs for errors

**Out of resources**:
- Railway: Check usage in dashboard
- Render: Free tier should be enough
- Consider upgrading or switching platforms

---

## 🔗 Useful Links

- [Railway](https://railway.app)
- [Render](https://render.com)
- [Fly.io](https://fly.io)
- [PythonAnywhere](https://www.pythonanywhere.com)
- [Oracle Cloud](https://www.oracle.com/cloud/free/)
- [UptimeRobot](https://uptimerobot.com) (Free monitoring)

---

**Need help?** Check the platform's documentation or community forums!


# ✅ Render Deployment Checklist

Use this checklist to deploy your bot step-by-step. Check off each item as you complete it!

## 📋 Pre-Deployment

- [ ] Have Telegram bot token ready (from @BotFather)
- [ ] Have email address ready for redemptions
- [ ] Have GitHub account (or create one at github.com)
- [ ] Run `prepare-for-render.bat` (Windows) or `prepare-for-render.sh` (Mac/Linux) to verify files

## 🚀 Step 1: Push to GitHub

- [ ] Created GitHub repository (or have existing one)
- [ ] Ran `git init` in project folder
- [ ] Ran `git add .`
- [ ] Ran `git commit -m "Ready for Render"`
- [ ] Ran `git branch -M main`
- [ ] Ran `git remote add origin YOUR_REPO_URL`
- [ ] Ran `git push -u origin main`
- [ ] Verified code is on GitHub (visit your repo URL)

## 🌐 Step 2: Deploy on Render

- [ ] Went to render.com
- [ ] Signed up/logged in with GitHub
- [ ] Clicked "New +" → "Background Worker"
- [ ] Connected GitHub repository
- [ ] Set Name: `telegram-bot`
- [ ] Set Build Command: `pip install -r requirements.txt`
- [ ] Set Start Command: `python bot.py`
- [ ] Added Environment Variable: `TELEGRAM_BOT_TOKEN` = (your token)
- [ ] Added Environment Variable: `HARDCODED_EMAIL` = (your email)
- [ ] Clicked "Create Background Worker"
- [ ] Waited for deployment (2-3 minutes)
- [ ] Checked logs - saw "Bot is running..."
- [ ] Tested bot in Telegram - sent `/start`

## 🔄 Step 3: Keep Alive (UptimeRobot)

- [ ] Went to uptimerobot.com
- [ ] Created free account
- [ ] Verified email
- [ ] Clicked "Add New Monitor"
- [ ] Selected "HTTP(s)" monitor type
- [ ] Entered Render service URL
- [ ] Set interval to "Every 5 minutes"
- [ ] Created monitor
- [ ] Verified monitor is "Up" (green)

## ✅ Final Verification

- [ ] Bot responds to `/start` command
- [ ] Bot can redeem a test key
- [ ] Render logs show no errors
- [ ] UptimeRobot monitor is green
- [ ] Bot stays online (check after 20 minutes)

---

## 🎉 Success!

If all items are checked, your bot is:
- ✅ Deployed on Render
- ✅ Running 24/7
- ✅ Ready to use!

---

## 📝 Notes

- **Render URL**: Your service URL (for UptimeRobot)
- **GitHub Repo**: Your repository URL
- **Bot Token**: Keep this secret!
- **Logs**: Check Render dashboard regularly

---

**Need help?** See `RENDER_DEPLOY.md` for detailed instructions!


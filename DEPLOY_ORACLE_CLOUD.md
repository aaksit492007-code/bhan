# Deploy to Oracle Cloud Always Free VPS

This guide helps you deploy your Telegram bot to Oracle Cloud's **Always Free** tier, which gives you a free VPS that runs 24/7.

## Prerequisites

1. Credit card (won't be charged, but required for verification)
2. Oracle Cloud account

## Step 1: Create Oracle Cloud Account

1. Go to [oracle.com/cloud/free](https://www.oracle.com/cloud/free/)
2. Click "Start for Free"
3. Sign up with your email
4. Verify your email and add payment method (won't be charged on free tier)

## Step 2: Create Always Free VM

1. Log into Oracle Cloud Console
2. Go to **Compute** → **Instances**
3. Click **Create Instance**
4. Configure:
   - **Name**: `telegram-bot-vps`
   - **Image**: Oracle Linux or Ubuntu (recommended: Ubuntu 22.04)
   - **Shape**: Select **VM.Standard.A1.Flex** (Ampere A1 - Always Free)
   - **OCPU Count**: 1 (or 2 if you want 2 VMs)
   - **Memory**: 6 GB (or 12 GB if 2 VMs)
   - **Networking**: Use default VCN
   - **SSH Keys**: Generate new key pair or upload your public key
5. Click **Create**

## Step 3: Configure Firewall (Important!)

1. Go to **Networking** → **Virtual Cloud Networks**
2. Click on your VCN
3. Go to **Security Lists** → **Default Security List**
4. Click **Add Ingress Rules**:
   - **Source**: `0.0.0.0/0`
   - **IP Protocol**: TCP
   - **Destination Port Range**: 22 (for SSH)
5. Save

## Step 4: Connect to Your VM

### On Windows:
```bash
# Download PuTTY or use Windows Terminal
ssh -i path/to/your-key opc@YOUR_VM_IP
```

### On Linux/Mac:
```bash
chmod 400 your-key.key
ssh -i your-key.key opc@YOUR_VM_IP
```

**Note**: For Ubuntu, user is `ubuntu`. For Oracle Linux, user is `opc`.

## Step 5: Install Dependencies

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3 python3-pip git -y

# Install Python dependencies
pip3 install --user python-telegram-bot aiohttp python-dotenv cryptography
```

## Step 6: Deploy Your Bot

```bash
# Create directory
sudo mkdir -p /opt/telegram-bot
sudo chown $USER:$USER /opt/telegram-bot
cd /opt/telegram-bot

# Clone your repo (or upload files)
git clone YOUR_REPO_URL .
# OR upload files via SCP:
# scp -i your-key.key bot.py config.py requirements.txt opc@YOUR_VM_IP:/opt/telegram-bot/

# Create .env file
nano .env
```

Add to `.env`:
```
TELEGRAM_BOT_TOKEN=your_bot_token_here
HARDCODED_EMAIL=your_email@example.com
```

## Step 7: Test the Bot

```bash
cd /opt/telegram-bot
python3 bot.py
```

Press `Ctrl+C` to stop. If it works, proceed to next step.

## Step 8: Set Up as System Service (Auto-start)

```bash
# Copy service file
sudo cp telegram-bot.service /etc/systemd/system/

# Edit if needed (update paths)
sudo nano /etc/systemd/system/telegram-bot.service

# Reload systemd
sudo systemctl daemon-reload

# Enable service (starts on boot)
sudo systemctl enable telegram-bot

# Start service
sudo systemctl start telegram-bot

# Check status
sudo systemctl status telegram-bot

# View logs
sudo journalctl -u telegram-bot -f
```

## Step 9: Verify It's Running

```bash
# Check if bot is running
sudo systemctl status telegram-bot

# Check logs
sudo journalctl -u telegram-bot --since "10 minutes ago"

# Test in Telegram
# Send /start to your bot
```

## Useful Commands

```bash
# Start bot
sudo systemctl start telegram-bot

# Stop bot
sudo systemctl stop telegram-bot

# Restart bot
sudo systemctl restart telegram-bot

# View logs
sudo journalctl -u telegram-bot -f

# Check status
sudo systemctl status telegram-bot

# Disable auto-start
sudo systemctl disable telegram-bot
```

## Troubleshooting

**Bot not starting**:
```bash
# Check logs
sudo journalctl -u telegram-bot -n 50

# Check if .env file exists and has correct values
cat /opt/telegram-bot/.env

# Test manually
cd /opt/telegram-bot
python3 bot.py
```

**Permission errors**:
```bash
# Fix ownership
sudo chown -R $USER:$USER /opt/telegram-bot
```

**Can't connect via SSH**:
- Check Security List rules in Oracle Cloud Console
- Verify you're using correct IP address
- Check if VM is running

**Bot stops after disconnecting**:
- Make sure you set up systemd service (Step 8)
- Service runs in background and auto-restarts

## Update Your Bot

```bash
cd /opt/telegram-bot
git pull  # If using git
# OR upload new files via SCP
sudo systemctl restart telegram-bot
```

## Benefits of Oracle Cloud

✅ **Truly Free Forever** - No hidden costs
✅ **24/7 Uptime** - Never spins down
✅ **Full Control** - Complete VPS access
✅ **Generous Resources** - 4 ARM VMs or 2 AMD VMs
✅ **No Limits** - Run as many bots as you want

## Cost

**$0.00** - Completely free as long as you stay within Always Free tier limits.

---

**Your bot is now running 24/7 for free!** 🎉


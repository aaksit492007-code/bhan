# Telegram Key Redemption Bot

A Telegram bot that automatically redeems keys through the OnlyHub API. Supports both single and bulk key redemption with real-time status updates.

## Features

- ✅ **Single Key Redemption**: Redeem individual keys with automatic status polling
- ✅ **Bulk Key Redemption**: Process multiple keys simultaneously (up to 5 concurrent)
- ✅ **Real-time Updates**: Live progress tracking for bulk operations
- ✅ **Automatic Status Checking**: Polls API until account is ready or max retries reached
- ✅ **Error Handling**: User-friendly error messages with automatic retries for transient errors
- ✅ **Account Parsing**: Automatically extracts and formats account credentials

## Prerequisites

- Python 3.8 or higher
- A Telegram bot token from [@BotFather](https://t.me/BotFather)
- An email address for receiving account details

## Installation

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   - Copy `env.example` to `.env`:
     ```bash
     cp env.example .env
     ```
   - Edit `.env` and add your credentials:
     ```
     TELEGRAM_BOT_TOKEN=your_bot_token_here
     HARDCODED_EMAIL=your_email@example.com
     ```

## Usage

### Local Development

1. **Start the bot**:
   ```bash
   python bot.py
   ```

### Free Hosting (24/7)

Want to host this bot for free? See **[HOSTING_GUIDE.md](HOSTING_GUIDE.md)** for detailed instructions.

**Quick options**:
- **Render** (Easiest) - Free forever, see [QUICK_DEPLOY.md](QUICK_DEPLOY.md)
- **Railway** (Best balance) - $5/month free credit
- **Fly.io** (Production) - Generous free tier
- **Oracle Cloud** (Most powerful) - Free VPS 24/7, see [DEPLOY_ORACLE_CLOUD.md](DEPLOY_ORACLE_CLOUD.md)

2. **In Telegram**:
   - Find your bot and send `/start` to see the welcome message
   - Send a key to redeem it (e.g., `ABC123-DEF456-GHI789`)
   - For bulk redemption, send multiple keys separated by spaces or newlines:
     ```
     KEY1 KEY2 KEY3
     ```

## How It Works

1. **Single Key Flow**:
   - User sends a key
   - Bot sends redemption email via OnlyHub API
   - Bot polls status endpoint until account is ready
   - Bot returns account credentials in format: `email:password`

2. **Bulk Key Flow**:
   - User sends multiple keys
   - Bot processes up to 5 keys concurrently
   - Real-time progress updates show:
     - Total keys, completed count, remaining count
     - List of pending keys
     - Results for completed keys
   - Each key is processed independently

## Configuration

Edit `config.py` to customize:

- `CHECK_INTERVAL`: Seconds between status checks (default: 5)
- `MAX_RETRIES`: Maximum status check attempts (default: 10)
- `BULK_CONCURRENCY`: Concurrent keys processed in bulk mode (default: 5)

## Error Handling

The bot handles various error scenarios:

- **Out of Stock**: Clear message to user
- **Network Errors**: Automatic retries for transient issues
- **Timeout Errors**: User-friendly timeout messages
- **Invalid Keys**: Validation and error messages

## Project Structure

```
.
├── bot.py              # Main bot logic
├── config.py           # Configuration and API settings
├── requirements.txt    # Python dependencies
├── env.example         # Environment variables template
├── .gitignore         # Git ignore rules
└── README.md          # This file
```

## API Endpoints

The bot interacts with OnlyHub API:

- `POST https://onlyhub.top/send_email` - Send redemption email
- `GET https://onlyhub.top/red_status?code={key}` - Check key status

## Troubleshooting

**Bot won't start**:
- Check that `.env` file exists and contains valid `TELEGRAM_BOT_TOKEN`
- Ensure `HARDCODED_EMAIL` is set
- Verify all dependencies are installed: `pip install -r requirements.txt`

**Keys not redeeming**:
- Check internet connection
- Verify API endpoints are accessible
- Check bot logs for detailed error messages

**Bulk operations slow**:
- Adjust `BULK_CONCURRENCY` in `bot.py` (line 36)
- Increase `MAX_RETRIES` if accounts take longer to process

## Security Notes

- Never commit `.env` file to version control
- Keep your bot token secure
- The email address is used for all redemptions

## License

This project is provided as-is for personal use.

## Support

For issues or questions, check the logs for detailed error messages. The bot logs all operations to help with debugging.


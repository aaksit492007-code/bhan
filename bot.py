import logging
import time
import re
import aiohttp
from datetime import datetime
from html import escape
from telegram import Update
from telegram.error import BadRequest
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import asyncio

from config import (
    TELEGRAM_BOT_TOKEN, 
    ONLYHUB_API_URL,
    ONLYHUB_STATUS_URL,
    ONLYHUB_HEADERS,
    ONLYHUB_EMAIL_HEADERS,
    HARDCODED_EMAIL,
    CHECK_INTERVAL, 
    MAX_RETRIES
)

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Track active key checks
active_checks = {}

# Bulk parallelism (avoid too many simultaneous requests)
BULK_CONCURRENCY = 5

def sanitize_user_error(message: object) -> str:
    """Return a user-safe error message (no hostnames, stack traces, or internals)."""
    raw = str(message) if message is not None else ''
    lowered = raw.lower()

    # Stock errors
    if 'out of stock' in lowered or 'out-of-stock' in lowered or 'no stock' in lowered:
        return 'Out of stock. Please try again later.'

    # Common network/service errors
    network_markers = [
        'cannot connect',
        'connect to host',
        'connection',
        'timed out',
        'timeout',
        'ssl',
        'semaphore timeout',
        'name or service not known',
        'temporary failure',
    ]
    if any(m in lowered for m in network_markers):
        return 'Service temporarily unavailable. Please try again in 30-60 seconds.'

    # Generic fallback
    return 'Request failed. Please try again later.'

def is_transient_service_error(message: object) -> bool:
    """Heuristic: errors that should be retried instead of treated as final."""
    raw = str(message) if message is not None else ''
    lowered = raw.lower()
    transient_markers = [
        'service temporarily unavailable',
        'cannot connect',
        'connect to host',
        'connection',
        'timed out',
        'timeout',
        'ssl',
        'semaphore timeout',
        'temporary failure',
        'request failed',
    ]
    return any(m in lowered for m in transient_markers)

async def safe_edit_message_text(bot, chat_id: int, message_id: int, text: str, parse_mode: str) -> None:
    """Edit a message but ignore harmless Telegram errors like 'Message is not modified'."""
    try:
        await bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=text,
            parse_mode=parse_mode,
        )
    except BadRequest as e:
        if 'message is not modified' in str(e).lower():
            return
        raise

def parse_keys(text: str) -> list[str]:
    """Parse one or many keys from a user message."""
    if not text:
        return []
    normalized = text.replace(',', ' ')
    parts: list[str] = []
    for line in normalized.splitlines():
        parts.extend(line.strip().split())
    keys = [p.strip() for p in parts if p.strip()]
    # preserve order but drop duplicates
    seen: set[str] = set()
    unique: list[str] = []
    for k in keys:
        if k not in seen:
            seen.add(k)
            unique.append(k)
    return unique

async def wait_for_account(key: str, email: str, max_retries: int, interval_seconds: int) -> dict:
    """Poll status endpoint until account is ready or retries exhausted."""
    for attempt in range(1, max_retries + 1):
        result = await check_key_status(key, email)
        logger.info(f"Status check result for key {key}: {result}")

        if result.get('status') == 'completed':
            return result
        if result.get('status') == 'error':
            # Retry transient issues; only stop on non-transient errors (e.g. out of stock)
            msg = result.get('message', '')
            if is_transient_service_error(msg):
                await asyncio.sleep(interval_seconds)
                continue
            return result

        await asyncio.sleep(interval_seconds)

    # Not necessarily a hard failure; delivery can take longer.
    return {
        'status': 'pending',
        'message': 'Still processing. Please try again later.'
    }

def build_bulk_progress_message(total: int, done_count: int, left_count: int, pending_keys: list[str], done_lines: list[str]) -> str:
    """Build the single bulk progress message with accumulated results."""
    # Telegram message limit is ~4096 chars; keep tail if too long
    max_lines = 80
    lines = done_lines[-max_lines:]
    body = "\n".join(lines) if lines else "(waiting...)"
    safe_body = escape(body)

    # Show a short list of remaining keys so user can identify what's left
    pending_preview = "\n".join(pending_keys[:10]) if pending_keys else "-"
    safe_pending = escape(pending_preview)
    msg = (
        f"🔑 <b>Bulk Redeem</b>\n\n"
        f"• Total: <b>{total}</b>\n"
        f"• Done: <b>{done_count}</b>\n"
        f"• Left: <b>{left_count}</b>\n\n"
        f"<b>Keys left</b>\n<pre>{safe_pending}</pre>\n"
        f"<b>Results</b>\n<pre>{safe_body}</pre>"
    )
    # If still too long, hard trim
    if len(msg) > 3800:
        trimmed = "\n".join(lines[-40:])
        safe_trimmed = escape(trimmed)
        pending_preview = "\n".join(pending_keys[:5]) if pending_keys else "-"
        safe_pending = escape(pending_preview)
        msg = (
            f"🔑 <b>Bulk Redeem</b>\n\n"
            f"• Total: <b>{total}</b>\n"
            f"• Done: <b>{done_count}</b>\n"
            f"• Left: <b>{left_count}</b>\n\n"
            f"<b>Keys left</b>\n<pre>{safe_pending}</pre>\n"
            f"<b>Results</b>\n<pre>{safe_trimmed}</pre>"
        )
    return msg

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a welcome message when the command /start is issued."""
    welcome_message = (
        '👋 *Welcome to the Key Redemption Bot!*\n\n'
        '🔑 *How to use:*\n'
        '1. Simply send me a key to check its status and redeem it.\n'
        '2. The bot will automatically use the pre-configured email for all redemptions.\n\n'
        'Example: `ABC123-DEF456-GHI789`\n\n'
        '⏳ Please be patient while we process your request.'
    )
    await update.message.reply_text(welcome_message, parse_mode='Markdown')

def parse_account_info(message: str) -> dict:
    """Parse account information from the email message."""
    try:
        # Extract email and password using regex
        email_match = re.search(r'Account Email: ([^\n]+)', message)
        password_match = re.search(r'Password: ([^\n]+)', message)
        
        if email_match and password_match:
            return {
                'email': email_match.group(1).strip(),
                'password': password_match.group(1).strip()
            }
        return None
    except Exception as e:
        logger.error(f"Error parsing account info: {e}")
        return None

async def send_redemption_email(email: str, key: str) -> dict:
    """Send redemption email using the OnlyHub API."""
    try:
        # Generate a unique order ID
        order_id = f"ORD-{int(datetime.utcnow().timestamp() * 1000)}"
        
        # Prepare the payload
        payload = {
            "to": email,
            "subject": f"OnlyHub - Your redeem order details - {key}",
            "message": f"""
Order ID: {order_id}
Price: N/A
Date: {datetime.utcnow().isoformat()}
Key: {key}
Account will be sent to this email when ready.
            """.strip()
        }
        
        logger.info(f"Sending redemption email for key: {key}, email: {email}")
        logger.info(f"Email payload: {payload}")
        
        # Send the request using aiohttp for async support
        async with aiohttp.ClientSession() as session:
            async with session.post(
                ONLYHUB_API_URL,
                headers=ONLYHUB_EMAIL_HEADERS,
                json=payload,
                timeout=30
            ) as response:
                logger.info(f"Email API Response Status: {response.status}")
                
                if response.status == 200:
                    response_data = await response.json()
                    logger.info(f"Email API Response: {response_data}")

                    # Some providers may return errors inside a 200 JSON
                    if isinstance(response_data, dict):
                        msg = str(response_data.get('message') or response_data.get('error') or '')
                        if msg and ('out of stock' in msg.lower() or 'out-of-stock' in msg.lower() or 'no stock' in msg.lower()):
                            return {
                                'status': 'error',
                                'message': 'Out of stock'
                            }
                    return {
                        'status': 'processing',
                        'order_id': order_id,
                        'message': 'Redemption email sent successfully. Waiting for account details...'
                    }
                else:
                    error_text = await response.text()
                    logger.error(f"Email API Error: {response.status} - {error_text}")
                    if 'out of stock' in error_text.lower() or 'out-of-stock' in error_text.lower() or 'no stock' in error_text.lower():
                        return {
                            'status': 'error',
                            'message': 'Out of stock'
                        }
                    return {
                        'status': 'error',
                        'message': sanitize_user_error(error_text)
                    }
            
    except Exception as e:
        # Log full details, but return a user-safe message
        logger.error(f"Error in send_redemption_email: {e}", exc_info=True)
        return {
            'status': 'error',
            'message': sanitize_user_error(e)
        }

async def check_key_status(key: str, email: str) -> dict:
    """Check the status of a key using the OnlyHub API."""
    try:
        # Make the API request to check key status
        url = f"{ONLYHUB_STATUS_URL}?code={key}"
        logger.info(f"Checking status for key: {key} at URL: {url}")
        
        # Use aiohttp for async HTTP requests
        async with aiohttp.ClientSession() as session:
            async with session.get(
                url,
                headers=ONLYHUB_HEADERS,
                timeout=30
            ) as response:
                logger.info(f"API Response Status: {response.status}")
                
                if response.status == 200:
                    data = await response.json()
                    logger.info(f"API Response Data: {data}")

                    # Out-of-stock can be represented in many ways
                    if isinstance(data, dict):
                        status_val = str(data.get('status') or data.get('state') or '').lower()
                        msg_val = str(data.get('message') or data.get('error') or data.get('result') or '').lower()
                        if 'out of stock' in status_val or 'out-of-stock' in status_val or 'no stock' in status_val:
                            return {'status': 'error', 'message': 'Out of stock'}
                        if 'out of stock' in msg_val or 'out-of-stock' in msg_val or 'no stock' in msg_val:
                            return {'status': 'error', 'message': 'Out of stock'}
                    
                    # Check if the response contains account information
                    # The API might return different formats, so we'll handle multiple cases
                    if data.get('status') == 'done' and data.get('result'):
                        return {
                            'status': 'completed',
                            'account': data['result'],
                            'message': 'Account details retrieved successfully'
                        }
                    if data.get('result'):
                        return {
                            'status': 'completed',
                            'account': data['result'],
                            'message': 'Account details retrieved successfully'
                        }
                    if 'account' in data and data['account']:
                        return {
                            'status': 'completed',
                            'account': data['account'],
                            'message': 'Account details retrieved successfully'
                        }
                    elif 'status' in data and data['status'] == 'completed':
                        # If status is completed but no account, check if account is in a different field
                        account = data.get('account') or data.get('credentials') or data.get('details') or data.get('result')
                        if account:
                            return {
                                'status': 'completed',
                                'account': account,
                                'message': 'Account details retrieved successfully'
                            }
                    
                    # Check for processing status
                    if data.get('status') == 'processing' or data.get('state') == 'processing':
                        return {
                            'status': 'processing',
                            'message': data.get('message', 'Account is still being processed')
                        }
                    
                    # Check for pending status
                    if data.get('status') == 'pending' or data.get('state') == 'pending':
                        return {
                            'status': 'pending',
                            'message': data.get('message', 'Waiting for account to be processed')
                        }
                    
                    # If we get here, the account might already be delivered
                    # Check if the response indicates the account was already sent
                    if data.get('delivered') or data.get('sent') or 'already' in str(data).lower():
                        return {
                            'status': 'completed',
                            'account': 'Account was already delivered to your email',
                            'message': 'Account was already delivered'
                        }
                    
                    # Default to processing if we can't determine status
                    return {
                        'status': 'processing',
                        'message': f'Unknown response format: {data}'
                    }
                    
                else:
                    error_text = await response.text()
                    logger.error(f"API Error: {response.status} - {error_text}")
                    return {
                        'status': 'error',
                        'message': sanitize_user_error(error_text)
                    }
                    
    except asyncio.TimeoutError:
        logger.error("Timeout while checking key status")
        return {
            'status': 'error',
            'message': sanitize_user_error('timeout')
        }
    except Exception as e:
        # Log full details, but return a user-safe message
        logger.error(f"Error checking key status: {e}", exc_info=True)
        return {
            'status': 'error', 
            'message': sanitize_user_error(e)
        }

async def redeem_key(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle key redemption with hardcoded email."""
    user_id = update.message.from_user.id
    chat_id = update.message.chat_id
    text = update.message.text.strip()
    
    # Check if user already has an active key check
    if user_id in active_checks:
        await update.message.reply_text("⏳ Please wait for your current key check to complete.")
        return
    
    # Use the hardcoded email
    email = HARDCODED_EMAIL
    keys = parse_keys(text)
    if not keys:
        await update.message.reply_text("❌ Please provide a valid key.")
        return

    # Bulk mode if multiple keys were provided
    if len(keys) > 1:
        active_checks[user_id] = {
            'chat_id': chat_id,
            'email': email,
            'mode': 'bulk',
            'keys': keys,
            'pending_keys': keys.copy(),
            'results': [],
            'done': 0,
            'start_time': time.time()
        }

        message = await update.message.reply_text(
            build_bulk_progress_message(total=len(keys), done_count=0, left_count=len(keys), pending_keys=keys.copy(), done_lines=[]),
            parse_mode='HTML'
        )
        active_checks[user_id]['message_id'] = message.message_id

        asyncio.create_task(process_bulk_redemption(context, user_id))
        return

    # Single key
    key = keys[0]

    # Basic key validation
    if not key or len(key) < 5:  # Adjust minimum key length as needed
        await update.message.reply_text("❌ Please provide a valid key.")
        return
    
    # Add to active checks
    active_checks[user_id] = {
        'chat_id': chat_id,
        'key': key,
        'email': email,
        'retry_count': 0,
        'start_time': time.time()
    }

    # Send initial message
    message = await update.message.reply_text(
        f"🔑 *Key Redemption Started*\n\n"
        f"• Key: `{key}`\n\n"
        f"⏳ Processing your request...",
        parse_mode='Markdown'
    )
    active_checks[user_id]['message_id'] = message.message_id
    
    # Start the redemption process
    asyncio.create_task(process_redemption(update, context, user_id, key, email))

async def process_bulk_redemption(context: ContextTypes.DEFAULT_TYPE, user_id: int) -> None:
    """Process multiple keys in parallel (limited concurrency) for a single user."""
    if user_id not in active_checks:
        return

    data = active_checks[user_id]
    if data.get('mode') != 'bulk':
        return

    chat_id = data['chat_id']
    message_id = data['message_id']
    email = data['email']
    keys: list[str] = data['keys']

    lock = asyncio.Lock()
    sem = asyncio.Semaphore(BULK_CONCURRENCY)

    async def redeem_one(key: str) -> tuple[str, str]:
        """Redeem and poll a single key, returning a result line to append."""
        async with sem:
            try:
                email_result = await send_redemption_email(email, key)
                logger.info(f"Bulk email result for key {key}: {email_result}")
                if email_result.get('status') == 'error':
                    return (key, f"ERROR: {sanitize_user_error(email_result.get('message'))}")

                status_result = await wait_for_account(key, email, MAX_RETRIES, CHECK_INTERVAL)
                if status_result.get('status') == 'completed':
                    account_info = status_result.get('account', '')
                    account_data = parse_account_info(account_info) if account_info else None
                    if account_data:
                        account_to_send = f"{account_data['email']}:{account_data['password']}"
                    else:
                        account_to_send = str(account_info)
                    return (key, f"{account_to_send}")

                if status_result.get('status') == 'pending':
                    return (key, "PENDING")
                return (key, f"ERROR: {sanitize_user_error(status_result.get('message'))}")
            except Exception as e:
                logger.error(f"Bulk redeem_one exception for key {key}: {e}", exc_info=True)
                return (key, f"ERROR: {sanitize_user_error(e)}")

    async def on_done(task: asyncio.Task) -> None:
        if user_id not in active_checks:
            return
        key, line = task.result()

        async with lock:
            if user_id not in active_checks:
                return
            d = active_checks[user_id]
            d['results'].append(line)
            d['done'] = int(d.get('done', 0)) + 1
            # remove from pending list so "keys left" updates
            pending = d.get('pending_keys')
            if isinstance(pending, list) and key in pending:
                try:
                    pending.remove(key)
                except ValueError:
                    pass
            total = len(keys)
            done = d['done']
            left = total - done
            pending_keys = d.get('pending_keys', []) if isinstance(d.get('pending_keys', []), list) else []
            text = build_bulk_progress_message(total=total, done_count=done, left_count=left, pending_keys=pending_keys, done_lines=d['results'])
            try:
                await safe_edit_message_text(context.bot, chat_id, message_id, text, 'HTML')
            except Exception as e:
                logger.error(f"Failed updating bulk progress message: {e}")

    try:
        total = len(keys)
        # initial update (safe; may be identical to initial reply)
        await safe_edit_message_text(
            context.bot,
            chat_id,
            message_id,
            build_bulk_progress_message(total=total, done_count=0, left_count=total, pending_keys=keys.copy(), done_lines=[]),
            'HTML',
        )

        tasks: list[asyncio.Task] = []
        for k in keys:
            t = asyncio.create_task(redeem_one(k))
            t.add_done_callback(lambda tt: asyncio.create_task(on_done(tt)))
            tasks.append(t)

        await asyncio.gather(*tasks)

        # final message (same aggregated message, but shows Left=0)
        if user_id in active_checks:
            d = active_checks[user_id]
            final_text = build_bulk_progress_message(
                total=total,
                done_count=total,
                left_count=0,
                pending_keys=[],
                done_lines=d.get('results', []),
            )
            await safe_edit_message_text(context.bot, chat_id, message_id, final_text, 'HTML')

    except Exception as e:
        logger.error(f"Error in process_bulk_redemption: {e}", exc_info=True)
        # Do not send separate messages; append a final ERROR line into the bulk progress message.
        try:
            safe = sanitize_user_error(e)
            if user_id in active_checks:
                d = active_checks[user_id]
                d.setdefault('results', []).append(f"ERROR -> {safe}")
                done = int(d.get('done', 0))
                left = max(0, len(keys) - done)
                pending_keys = d.get('pending_keys', []) if isinstance(d.get('pending_keys', []), list) else []
                text = build_bulk_progress_message(
                    total=len(keys),
                    done_count=done,
                    left_count=left,
                    pending_keys=pending_keys,
                    done_lines=d.get('results', []),
                )
                await safe_edit_message_text(context.bot, chat_id, message_id, text, 'HTML')
        except Exception:
            pass
    finally:
        if user_id in active_checks and active_checks[user_id].get('mode') == 'bulk':
            del active_checks[user_id]

async def process_redemption(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int, key: str, email: str) -> None:
    """Process the key redemption and check status."""
    if user_id not in active_checks:
        return
        
    check_data = active_checks[user_id]
    chat_id = check_data['chat_id']
    message_id = check_data['message_id']
    
    logger.info(f"Processing redemption for key: {key}, email: {email}")
    
    try:
        # Step 1: Send redemption email
        await context.bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=f"🔑 *Key Redemption*\n\n"
                 f"• Key: `{key}`\n\n"
                 f"📨 Sending redemption request...",
            parse_mode='Markdown'
        )
        
        # Send the redemption email
        email_result = await send_redemption_email(email, key)
        logger.info(f"Email result: {email_result}")
        
        if email_result.get('status') == 'error':
            raise Exception(email_result.get('message', 'Failed to send redemption email'))
        
        # Step 2: Start checking for account details
        await context.bot.edit_message_text(
            chat_id=chat_id,
            message_id=message_id,
            text=f"🔑 *Key Redemption*\n\n"
                 f"• Key: `{key}`\n\n"
                 f"✅ Redemption request sent!\n"
                 f"⏳ Checking for account details... (0/{MAX_RETRIES} attempts)",
            parse_mode='Markdown'
        )

        status_result = await wait_for_account(key, email, MAX_RETRIES, CHECK_INTERVAL)
        if status_result.get('status') == 'completed':
            account_info = status_result.get('account', 'No account information')
            account_data = parse_account_info(account_info) if account_info else None
            if account_data:
                account_to_send = f"{account_data['email']}:{account_data['password']}"
            else:
                account_to_send = str(account_info)

            await context.bot.edit_message_text(
                chat_id=chat_id,
                message_id=message_id,
                text=f"`{account_to_send}`",
                parse_mode='Markdown'
            )
        else:
            raise Exception(status_result.get('message', 'Failed to get account status'))
        
    except Exception as e:
        logger.error(f"Error in process_redemption: {e}")
        await handle_error(update, context, user_id, f"❌ {sanitize_user_error(e)}")

async def handle_error(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int, error_message: str) -> None:
    """Handle errors and clean up."""
    if user_id not in active_checks:
        return
        
    check_data = active_checks[user_id]
    chat_id = check_data['chat_id']
    message_id = check_data.get('message_id')
    
    try:
        if message_id:
            await context.bot.edit_message_text(
                chat_id=chat_id,
                message_id=message_id,
                text=sanitize_user_error(error_message),
                parse_mode='Markdown'
            )
    except Exception as e:
        logger.error(f"Error in handle_error: {e}")
    finally:
        if user_id in active_checks:
            del active_checks[user_id]

def main() -> None:
    """Start the bot."""
    # Environment variables are validated in config.py at import time
    try:
        # Create the Application with the token
        application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

        # Add handlers
        application.add_handler(CommandHandler("start", start))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, redeem_key))

        # Handle errors
        application.add_error_handler(error_handler)

        # Start the Bot
        print("Bot is running... Press Ctrl+C to stop")
        application.run_polling(drop_pending_updates=True)
        
    except Exception as e:
        logger.error(f"Failed to start bot: {e}")
        print(f"Error: {e}")
        print("Please check your internet connection and bot token.")

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Log errors and handle them gracefully."""
    logger.error("Exception while handling an update:", exc_info=context.error)
    
    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text(
            "❌ An error occurred while processing your request. "
            "The error has been logged and our team has been notified.\n\n"
            "Please try again later or contact support if the issue persists.",
            parse_mode='Markdown'
        )

if __name__ == '__main__':
    main()

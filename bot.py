import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Updater, CommandHandler, CallbackQueryHandler, MessageHandler, Filters, CallbackContext

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)
logger = logging.getLogger(__name__)

# Configuration with your details
BOT_TOKEN = '8490331798:AAGKuiN3qhcYeILgnMI0Kl-43xPni6YWjn0'
CHANNEL_LINK = 'https://t.me/Toblex091'
GROUP_LINK = 'https://t.me/+1MfcT9A4771mNWI0'
TWITTER_USERNAME = '@YourTwitter'  # Replace with your actual Twitter username

# Track user progress
user_data = {}

def start(update: Update, context: CallbackContext) -> None:
    """Send message on /start"""
    user_id = update.message.from_user.id
    user_data[user_id] = {'joined_channel': False, 'joined_group': False, 'followed_twitter': False, 'wallet_submitted': False}
    
    keyboard = [
        [InlineKeyboardButton("Step 1: Join Channel", url=CHANNEL_LINK)],
        [InlineKeyboardButton("Step 2: Join Group", url=GROUP_LINK)],
        [InlineKeyboardButton("Step 3: Follow Twitter", url=f"https://twitter.com/{TWITTER_USERNAME[1:]}")],
        [InlineKeyboardButton("I've completed all tasks", callback_data='completed_tasks')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    update.message.reply_text(
        "🚀 Welcome to Toblex Airdrop Bot! 🚀\n\n"
        "To qualify for our airdrop, please complete the following tasks:\n\n"
        f"1. Join our channel: {CHANNEL_LINK}\n"
        f"2. Join our group: {GROUP_LINK}\n"
        f"3. Follow our Twitter: {TWITTER_USERNAME}\n\n"
        "After completing all tasks, click the button below to submit your Solana wallet address.",
        reply_markup=reply_markup
    )

def button_handler(update: Update, context: CallbackContext) -> None:
    """Handle button callbacks"""
    query = update.callback_query
    user_id = query.from_user.id
    
    # Initialize user data if not exists
    if user_id not in user_data:
        user_data[user_id] = {'joined_channel': False, 'joined_group': False, 'followed_twitter': False, 'wallet_submitted': False}
    
    if query.data == 'completed_tasks':
        # In a real bot, you would verify task completion here
        # For this example, we'll assume user completed tasks
        user_data[user_id]['joined_channel'] = True
        user_data[user_id]['joined_group'] = True
        user_data[user_id]['followed_twitter'] = True
        
        query.answer()
        query.edit_message_text(
            "✅ Great! You've completed all the tasks!\n\n"
            "Now please send your Solana wallet address to complete your registration."
        )
    elif query.data == 'submit_wallet':
        query.answer()
        query.edit_message_text(
            "Please send your Solana wallet address as a text message."
        )

def handle_wallet(update: Update, context: CallbackContext) -> None:
    """Handle wallet address submission"""
    user_id = update.message.from_user.id
    wallet_address = update.message.text
    
    # In a real application, you would validate the Solana address format here
    
    # Store the wallet address (in a real app, you'd save to database)
    user_data[user_id]['wallet_submitted'] = True
    user_data[user_id]['wallet_address'] = wallet_address
    
    update.message.reply_text(
        f"🎉 Congratulations! You've successfully qualified for the Toblex airdrop!\n\n"
        f"Your Solana wallet: {wallet_address}\n\n"
        "100 SOL is on its way to your address! Thank you for participating.\n\n"
        "Note: This is a test bot. In a real implementation, SOL would be sent to your wallet."
    )

def help_command(update: Update, context: CallbackContext) -> None:
    """Send a message when the command /help is issued."""
    update.message.reply_text(
        "Need help? Here's how to use this bot:\n\n"
        "/start - Begin the airdrop qualification process\n"
        "/help - Show this help message\n\n"
        "Complete all the tasks and submit your Solana wallet to qualify for the airdrop!"
    )

def main() -> None:
    """Start the bot."""
    # Create the Updater and pass it your bot's token.
    updater = Updater(BOT_TOKEN)

    # Get the dispatcher to register handlers
    dispatcher = updater.dispatcher

    # Register command handlers
    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(CommandHandler("help", help_command))
    
    # Register button handler
    dispatcher.add_handler(CallbackQueryHandler(button_handler))
    
    # Register message handler for wallet addresses
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_wallet))

    # Start the Bot
    updater.start_polling()

    # Run the bot until you press Ctrl-C
    updater.idle()

if __name__ == '__main__':
    main()

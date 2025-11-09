import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- Configuration for Webhook ---
# Render will provide the port and URL
PORT = int(os.environ.get('PORT', 8080))
TOKEN = "7947501323:AAGYTtZdOg6CJdljIUgGbBVkIw1AJ6RZiAU" # Your actual token

# --- Keyboard Layout ---
reply_keyboard = [
    ["INSTALL KALI LINUX", "SOCIAL MEDIA HUNTER"],
    ["ULTRA-DDOS ⚡"],
    ["TOOL CC", "RANSOMEWARE"],
    ["UNLIMITED SMS BOMBER ☁️"],
    ["VIRUS LINK 🦠", "TOOL VIRUS X 🦠"],
    ["DDOS - ATTACK 💥", "DARK ARMY SCRIPT"],
]

markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=False, resize_keyboard=True)

# --- Handlers for /start and /help commands ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a welcome message and the custom keyboard."""
    await update.message.reply_text(
        "Namaste! Main aapka custom bot hoon. Neeche diye gaye buttons ka upyog karein.",
        reply_markup=markup,
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Sends a message when the command /help is issued."""
    await update.message.reply_text("Main aapke liye custom buttons ke actions perform kar sakta hoon. Buttons ka upyog karein.")

# --- Handler for button clicks (text messages) ---
async def handle_button_click(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the text message sent when a button is clicked."""
    text = update.message.text

    # --- Defined Actions ---
    if text == "INSTALL KALI LINUX":
        message = (
            "**Kali Linux Installation Guide**\n\n"
            "Kali Linux ek popular penetration testing distribution hai. Aap iske official resources ka upyog karein:\n\n"
            "🔗 [Official Download Page](https://www.kali.org/get-kali/)\n"
            "📖 [Official Installation Documentation](https://www.kali.org/docs/installation/)\n\n"
            "Hamesha official aur legal tareekon se hi iska upyog karein."
        )
        await update.message.reply_text(message, parse_mode="Markdown")

    elif text == "SOCIAL MEDIA HUNTER":
        # Action: Send the image from the user's upload
        image_path = "1000019081.jpg"
        if os.path.exists(image_path):
            with open(image_path, "rb") as photo_file:
                await update.message.reply_photo(photo_file, caption="SOCIAL MEDIA HUNTER action: Yahaan aapki photo hai.")
        else:
            await update.message.reply_text("SOCIAL MEDIA HUNTER action: Photo file nahi mili. Kripya file path check karein.")

    elif text == "ULTRA-DDOS ⚡":
        # Action: Send the image from the user's upload
        image_path = "1000019075.jpg"
        if os.path.exists(image_path):
            with open(image_path, "rb") as photo_file:
                await update.message.reply_photo(photo_file, caption="ULTRA-DDOS action: Yahaan aapki doosri photo hai.")
        else:
            await update.message.reply_text("ULTRA-DDOS action: Photo file nahi mili. Kripya file path check karein.")

    elif text == "TOOL CC":
        # Action: Send the specific message requested by the user
        await update.message.reply_text("hat bsk ludo")

    # --- Placeholder Actions for Undefined Buttons ---
    elif text in ["RANSOMEWARE", "UNLIMITED SMS BOMBER ☁️", "VIRUS LINK 🦠", "TOOL VIRUS X 🦠", "DDOS - ATTACK 💥", "DARK ARMY SCRIPT"]:
        # Placeholder for buttons with undefined or restricted actions
        message = (
            f"**{text}** button click hua.\n\n"
            "⚠️ **Action Abhi Define Nahi Hua Hai** ⚠️\n"
            "Aapne is button ke liye koi action final nahi kiya hai. Agar aap is button ko **ethical aur educational** purpose ke liye istemal karna chahte hain, toh kripya action batayein."
        )
        await update.message.reply_text(message, parse_mode="Markdown")

    else:
        # Fallback for any other text message
        await update.message.reply_text(f"Aapne kaha: {text}. Kripya custom buttons ka upyog karein.")

# --- Main function to run the bot with Webhook ---
def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token.
    application = Application.builder().token(TOKEN).build()

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))

    # on non command i.e. message - handle button click
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_button_click))

    # Start the bot using webhook for deployment platforms like Render
    # The webhook URL will be constructed using the RENDER_EXTERNAL_URL environment variable
    # which Render automatically sets.
    
    # NOTE: The python-telegram-bot library handles the setWebhook call internally 
    # when run_webhook is called with the correct parameters.
    
    # We need to get the external URL from the environment variable set by Render
    # and use it to set the webhook.
    
    # The URL path is set to the token for security.
    
    # Get the external URL from Render's environment variables
    external_url = os.environ.get("RENDER_EXTERNAL_URL")
    
    if external_url:
        webhook_url = f"{external_url}/{TOKEN}"
        logger.info(f"Starting bot on port {PORT} with webhook URL: {webhook_url}")
        application.run_webhook(
            listen="0.0.0.0",
            port=PORT,
            url_path=TOKEN,
            webhook_url=webhook_url
        )
    else:
        # Fallback for local testing (not needed for Render)
        logger.error("RENDER_EXTERNAL_URL environment variable not found. Cannot start webhook.")
        # If you want to run locally, you would use application.run_polling()
        
if __name__ == "__main__":
    main()

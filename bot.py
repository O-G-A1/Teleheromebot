import asyncio
import nest_asyncio
from telegram import (
    Update,
    WebAppInfo,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    MenuButtonDefault
)
from telegram.ext import Application, CommandHandler, ContextTypes

# Replace with your actual values
BOT_TOKEN = "8071059495:AAF8FXsOqv6kzlhutTiLr1qrNGJuzNi-uAM"
WEBAPP_URL = "https://telegram-identityverification.vercel.app"
LOGO_URL = "https://i.ytimg.com/vi/6Jac9_nbQQs/maxresdefault.jpg"  # Your custom logo

# /start command — sends image, caption, and VERIFY button in one message
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ VERIFY", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])

    await update.message.reply_photo(
        photo=LOGO_URL,
        caption="🔐 Verify you're human with Safeguard Portal",
        reply_markup=keyboard
    )

# /help command
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "❓ *How to use this bot:*\n\n"
        "1. Tap the 'VERIFY' button.\n"
        "2. Authorize with your Telegram account.\n"
        "3. Your identity will be securely verified.\n\n"
        "🛡️ *Note:* Make sure to click on Yes once the app ask if you just login!",
        parse_mode="Markdown"
    )

# /about command
async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "ℹ️ *About This Bot:*\n\n"
        "This Telegram Mini App helps you verify your identity.\n"
        "Powered by Telegram.\n\n"
        "👨‍💻 Created by @yourusername",
        parse_mode="Markdown"
    )

# Show default command menu (/start, /help, etc.)
async def setup_menu(app: Application):
    await app.bot.set_chat_menu_button(menu_button=MenuButtonDefault())
    print("✅ Command menu button set to default.")

# Main bot loop
async def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Add command handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("about", about_command))

    await setup_menu(app)

    print("🤖 Bot is running...")
    await app.run_polling()

# Support nested asyncio loops (for VSCode, Jupyter, etc.)
nest_asyncio.apply()
asyncio.run(main())

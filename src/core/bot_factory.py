from telegram.ext import ApplicationBuilder, CommandHandler
from src.handlers.start import start_handler


async def create_bot_app(token: str, bot_id: str):
    # Initialize the app
    app = ApplicationBuilder().token(token).build()

    # Store bot_id in bot_data for handlers to access
    app.bot_data["bot_id"] = bot_id

    # Add universal handlers
    app.add_handler(CommandHandler("start", start_handler))

    return app
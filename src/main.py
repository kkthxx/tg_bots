import asyncio
import os
from dotenv import load_dotenv
from src.core.bot_factory import create_bot_app
from sqlalchemy import select
from src.utils.db_manager import get_session
from src.models.bot import Bot

load_dotenv()

async def run_instance(token, bot_id):
    app = await create_bot_app(token, bot_id)
    async with app:
        await app.initialize()
        await app.start()
        await app.updater.start_polling()
        await asyncio.Event().wait() # Keep alive

async def main():
    # 1. Connect to DB and get tokens
    async with get_session() as session:
        result = await session.execute(select(Bot))
        bots = result.scalars().all()

    if not bots:
        print("No bots found in database. Add one to the 'bots' table first!")
        return

    # 2. Start all bots concurrently
    await asyncio.gather(*(run_instance(b.token, str(b.id)) for b in bots))

if __name__ == "__main__":
    asyncio.run(main())
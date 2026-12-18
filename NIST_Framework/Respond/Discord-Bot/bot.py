import discord
from discord.ext import commands
import asyncio
import os
from dotenv import load_dotenv
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    handlers=[
        logging.FileHandler("security_audit.log"), # Saves to a file
        logging.StreamHandler()                    # Still prints to your terminal
    ]
)


load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

async def load_extensions():
    extensions = [
        "modules.alerts",
        "modules.incident",
        "modules.threatintel"
    ]

    for ext in extensions:
        try:
            await bot.load_extension(ext)
            print(f"✅ Loaded {ext}")
        except Exception as e:
            print(f"❌ Failed to load {ext}: {e}")

@bot.event
async def on_ready():
    print(f"🛡️ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # Log the activity for auditing
    logging.info(f"User: {message.author} | Content: {message.content}")

    # Professional "Threat Detection" Logic
    if "EICAR" in message.content.upper():
        logging.warning(f"MALWARE TEST STRING DETECTED! User: {message.author}")
        await message.delete()
        await message.channel.send(f"⚠️ **Security Alert:** Malware test string detected and quarantined by {bot.user.name}.")

    await bot.process_commands(message)

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong! Connection verified.")

async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)

# ... (rest of your code above)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        # This catches the Ctrl+C and prevents the wall of red text
        print("\n[!] Shutdown signal received. Closing bot connection...")

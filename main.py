import gspread
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import logging

load_dotenv()

# Connecting gspread to the Google Sheet
gc = gspread.service_account(filename=os.getenv('SERVICE_ACCOUNT_FILE')) # Insert the file location of your service account json file here
sh = gc.open("Testing for Discord-Messages-to-GSheets") # Insert the name of your Google Sheet here
print(sh.sheet1.get('A1')) # Test to see if the Google Sheet is being accessed correctly

# Connecting to Discord
token = os.getenv('DISCORD_TOKEN')
# Discord Setup
handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.guild_messages = True
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"We are ready to go in, {bot.user.name}")

@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user:
        return

    for embed in message.embeds:
        print("Title:", embed.title)
        print("Description:", embed.description)

        for field in embed.fields:
            print(f"Field '{field.name}': {field.value} (inline={field.inline})")

    await bot.process_commands(message)

    # Append the message to the Google Sheet
    sh.sheet1.update_acell("A1", "it's down there somewhere, let me take another look.")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
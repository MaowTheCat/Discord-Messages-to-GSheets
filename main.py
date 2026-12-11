import gspread
import discord
from discord.ext import commands
import os
from dotenv import load_dotenv
import logging

# Connecting gspread to the Google Sheet
gc = gspread.service_account(filename="discord-messages-to-gsheets-a1b5c2a3f0b1.json") # Insert the file location of your service account json file here
sh = gc.open("Testing for Discord-Messages-to-GSheets") # Insert the name of your Google Sheet here
print(sh.sheet1.get('A1')) # Test to see if the Google Sheet is being accessed correctly

# Connecting to Discord
load_dotenv()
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

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
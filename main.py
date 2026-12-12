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

aircraft_img = {
    "DHC-6 Twin Otter": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/a/a2/DHC6new.png/revision/latest/scale-to-width-down/1000?cb=20210426011331",
    "Piper PA-28": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/5/57/Untitled_design.png/revision/latest?cb=20201019120654",
    "Bombardier Learjet": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/b/be/LEARJET45NEW.png/revision/latest/scale-to-width-down/1000?cb=20240505002053",
    "Extra 300s": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/4/44/300newcokpit.png/revision/latest/scale-to-width-down/1000?cb=20230726062541",
    "Piper Cub": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/6/68/PiperCubNew.png/revision/latest?cb=20210426011409",
    "Cessna 172": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/4/44/172ext.png/revision/latest/scale-to-width-down/1000?cb=20240914190753",
    "Cessna 182": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/9/99/182exterior.png/revision/latest?cb=20240914185823",
    "Cessna Caravan": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/a/a3/CaravanNEW.png/revision/latest?cb=20240914112633",
    "Wright Brothers Plane": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/f/fd/WrightBrothersNew.png/revision/latest?cb=20210426192011",
    "Cirrus Vision SF50": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/6/6d/SF50Exterior.png/revision/latest?cb=20230505204757",
    "Cessna 402": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/6/6c/402ext.png/revision/latest?cb=20231111142517",
    "Diamond DA50": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/8/88/DiamondDA50Exterior2025.png/revision/latest?cb=20251011114304",
    "Kingair 260": "https://static.wikia.nocookie.net/roblox-pilot-training-flightplane-simulator/images/8/8b/KingAir260_BlackGold.png/revision/latest/scale-to-width-down/1000?cb=20241208183803",
}

@bot.event
async def on_ready():
    print(f"We are ready to go in, {bot.user.name}")

def parse_application_embed(description: str) -> dict:
    lines = [line.strip() for line in description.splitlines() if line.strip()]
    data = {}

    for i, line in enumerate(lines):
        normalized = line.replace("’", "'").lower()

        if "roblox username" in normalized and i + 1 < len(lines):
            data["roblox_username"] = lines[i + 1]
        elif line.startswith("3.") and i + 1 < len(lines):
            data["callsign"] = lines[i + 1]
        elif line.startswith("5.") and i + 1 < len(lines):
            data["aircraft"] = lines[i + 1]

    return data

def append_to_table(
    worksheet,
    row_values: list,
    start_col: str = "A",
    end_col: str = "D",
    start_row: int = 2,
    max_row: int = 1000,
):
    table_range = f"{start_col}{start_row}:{end_col}{max_row}"
    rows = worksheet.get(table_range)

    # Find the last row within start_col:end_col that already contains text
    last_filled_offset = -1
    for idx, r in enumerate(rows):
        if any(str(cell).strip() for cell in r):
            last_filled_offset = idx

    target_row = start_row + last_filled_offset + 1
    cell_range = f"{start_col}{target_row}:{end_col}{target_row}"

    worksheet.update(
        values=[row_values],
        range_name=cell_range,
        value_input_option="USER_ENTERED",
    )
    print(f"Added row to {cell_range}: {row_values}")


target_channel_id = int(os.getenv("APPLICATION_CHANNEL_ID", "0"))


@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user:
        return

    if message.channel.id != target_channel_id:
        await bot.process_commands(message)
        return

    for embed in message.embeds:
        if embed.description and "roblox username" in embed.description.replace("’", "'").lower():
            parsed = parse_application_embed(embed.description)

            aircraft_name = parsed.get("aircraft", "")
            image_url = aircraft_img.get(aircraft_name)
            aircraft_cell = f'=IMAGE("{image_url}")' if image_url else aircraft_name

            row = [
                parsed.get("roblox_username", ""),  # Column A
                parsed.get("callsign", ""),         # Column B
                aircraft_cell,                      # Column C
                message.jump_url,                   # Column D (link to the message)
            ]

            append_to_table(sh.sheet1, row, start_col="A", end_col="D", start_row=2)
            await message.add_reaction("✅")

    await bot.process_commands(message)

bot.run(token, log_handler=handler, log_level=logging.DEBUG)
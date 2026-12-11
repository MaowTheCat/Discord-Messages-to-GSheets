# Discord-Messages-to-GSheets
A way of automating the process of a human having to manually transfer messages/logs to a google spreadsheet.
## Why did I make this?
There are alot of discord servers out there that use discord channels to log things, for example:
- Roblox groups that require members to log their shifts on their roblox game
- A server members database

This is basically the first repository where I begin to try and learn how discord.py and google's api works so I can make the final released project polished.

### This script is currently being used by the PTFS ATC24 Saint Barthelemy Flying Club
They are currently using this to log it's members in it's members database and automatically remove them from the database when they leave.
[Their discord server](https://discord.gg/DxVAu9QPdB).

## This scipt is not intended to be used outside the St. Barts ATC24 flying club

# Setup guide
1. Create a .env file in the folder where you've put this project
2. Run ``` pip install -r requirements.txt ```
3. Create two items inside the .env:
- ``` DISCORD_TOKEN ```
    Create a discord bot via the [Discord Developer Portal](https://discord.com/developers/applications/) and get your token for your bot (there's plenty of guides on the internet of how to do so), make sure you've added your bot to your desired server
- ``` SERVICE_ACCOUNT_FILE ```
    Follow steps all the way up until you "move the downloaded file" [from this document](https://docs.gspread.org/en/latest/oauth2.html#enable-api-access)
    Move the ``` .json ``` file to this folder
    Copy the relative path and put that in next to the ``` SERVICE_ACCOUNT_FILE ```
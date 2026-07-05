"""
GTA 6 Countdown Discord Bot (with /gta6 slash command and embed styling)
--------------------------------------------------------------------------
A Discord bot that counts down to the release of GTA 6, featuring the
modern /gta6 slash command, a styled embed inspired by the official
GTA VI logo colors, and an optional daily automatic update.

Requirements:
    pip install discord.py --break-system-packages

Local usage:
    1. Set your bot token as the environment variable DISCORD_BOT_TOKEN
    2. Start the bot with: python bot.py
    3. Type in Discord: /gta6
"""

import discord
from discord import app_commands
from discord.ext import tasks
from datetime import datetime, timezone
import os

# ---------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------

# Official release date of GTA 6 (update this if it ever changes)
RELEASE_DATE = datetime(2026, 11, 19, 0, 0, 0, tzinfo=timezone.utc)

# It's best practice to load the token from an environment variable.
TOKEN = os.getenv("DISCORD_BOT_TOKEN", "PASTE_YOUR_TOKEN_HERE")

# The channel ID where the bot should post a daily update automatically.
# Set to 0 if you don't want the automatic daily update.
ANNOUNCEMENT_CHANNEL_ID = int(os.getenv("ANNOUNCEMENT_CHANNEL_ID", "0"))

# Embed color, inspired by the magenta/hot-pink tone from the official
# GTA VI logo's blue-to-magenta-to-orange sunset gradient. Rockstar has not
# published an exact official hex code for this gradient, so this is a
# close approximation rather than a literal brand value.
EMBED_COLOR = 0xE0218A

# URL to an image used as the embed thumbnail. Feel free to replace this
# with a link to your own image.
THUMBNAIL_URL = "https://upload.wikimedia.org/wikipedia/en/thumb/6/6f/Grand_Theft_Auto_VI.png/440px-Grand_Theft_Auto_VI.png"

# ---------------------------------------------------------
# BOT SETUP
# ---------------------------------------------------------

intents = discord.Intents.default()


class GTA6Bot(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        # Syncs the slash commands with Discord.
        await self.tree.sync()


bot = GTA6Bot()


def build_embed() -> discord.Embed:
    """Builds a styled embed with the current countdown, color, and thumbnail."""
    now = datetime.now(timezone.utc)
    remaining = RELEASE_DATE - now

    if remaining.total_seconds() <= 0:
        embed = discord.Embed(
            title="🎮 GTA 6 is out!",
            description="Time to play!",
            color=EMBED_COLOR,
        )
    else:
        days = remaining.days
        hours, rem = divmod(remaining.seconds, 3600)
        minutes = rem // 60

        embed = discord.Embed(
            title="🕹️ Counting down to GTA 6",
            description=(
                f"**{days} days, {hours} hours, and {minutes} minutes** "
                f"left until release!"
            ),
            color=EMBED_COLOR,
        )
        embed.add_field(name="Release date", value="November 19, 2026", inline=True)
        embed.add_field(name="Days remaining", value=str(days), inline=True)

    embed.set_thumbnail(url=THUMBNAIL_URL)
    embed.set_footer(text="Source: Rockstar Games")
    return embed


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} — slash commands synced, bot is online.")
    if ANNOUNCEMENT_CHANNEL_ID and not daily_update.is_running():
        daily_update.start()


@bot.tree.command(name="gta6", description="Show the countdown to the GTA 6 release")
async def gta6_slash(interaction: discord.Interaction):
    await interaction.response.send_message(embed=build_embed())


@tasks.loop(hours=24)
async def daily_update():
    """Automatically posts an update every 24 hours in the configured channel."""
    channel = bot.get_channel(ANNOUNCEMENT_CHANNEL_ID)
    if channel:
        await channel.send(embed=build_embed())


if __name__ == "__main__":
    if TOKEN == "PASTE_YOUR_TOKEN_HERE":
        print("⚠️  Don't forget to set your bot token (see configuration above).")
    bot.run(TOKEN)

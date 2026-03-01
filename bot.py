import discord
from discord.ext import commands
import random
import json
import os

TOKEN = os.getenv("TOKEN")  # Railway will store this safely

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ------------------------
# JSON STORAGE
# ------------------------

def load_links():
    try:
        with open("links.json", "r") as f:
            return json.load(f)
    except:
        return []

def save_links():
    with open("links.json", "w") as f:
        json.dump(links, f, indent=4)

links = load_links()

# ------------------------
# USER COMMAND - GET LINKS
# ------------------------

@bot.command()
async def links_cmd(ctx, amount: int = 3):
    if len(links) == 0:
        await ctx.send("No links stored yet.")
        return

    if amount < 1:
        await ctx.send("You must request at least 1 link.")
        return

    if amount > len(links):
        amount = len(links)

    selected = random.sample(links, amount)

    msg = "**Here are your links:**\n"
    for link in selected:
        msg += f"{link}\n"

    await ctx.send(msg)

# ------------------------
# ADMIN ADD LINK
# ------------------------

@bot.command()
@commands.has_permissions(administrator=True)
async def addlink(ctx, url):
    links.append(url)
    save_links()
    await ctx.send("Link added successfully.")

# ------------------------
# ADMIN DELETE LINK
# ------------------------

@bot.command()
@commands.has_permissions(administrator=True)
async def removelink(ctx, index: int):
    if index < 1 or index > len(links):
        await ctx.send("Invalid link number.")
        return

    removed = links.pop(index - 1)
    save_links()
    await ctx.send(f"Removed link: {removed}")

# ------------------------
# LIST LINKS (ADMIN ONLY)
# ------------------------

@bot.command()
@commands.has_permissions(administrator=True)
async def listlinks(ctx):
    if not links:
        await ctx.send("No links stored.")
        return

    msg = "**Stored Links:**\n"
    for i, link in enumerate(links, start=1):
        msg += f"{i}. {link}\n"

    await ctx.send(msg)

bot.run(TOKEN)
import os
import discord
from discord.ext import commands
from flask import Flask
import threading

# === CONFIG ===
TOKEN = os.getenv("DISCORD_TOKEN")  # Token récupéré depuis les variables Render
TARGET_USERS = [756803311318859816]  # ID de ton pote
EMOJIS = ["👩‍🦲", "👨‍🦲", "🧑‍🦲"]

intents = discord.Intents.default()
intents.messages = True
bot = commands.Bot(command_prefix="!", intents=intents)

# === FLASK SERVER pour garder le bot en vie sur Render ===
app = Flask(__name__)

@app.route('/')
def home():
    return "✅ Bot Discord chauve actif sur Render !"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = threading.Thread(target=run)
    t.start()

# === EVENTS & COMMANDS ===
@bot.event
async def on_ready():
    print(f"✅ Connecté en tant que {bot.user}")

@bot.command()
async def hello(ctx):
    await ctx.send("Hello!")

@bot.event
async def on_message(message):
    if message.author.id in TARGET_USERS:
        for emoji in EMOJIS:
            await message.add_reaction(emoji)
    await bot.process_commands(message)

# === Lancement ===
keep_alive()
bot.run(TOKEN)
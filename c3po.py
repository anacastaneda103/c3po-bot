import os
import random
import discord
from discord import app_commands
from dotenv import load_dotenv
from webserver import keep_alive

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")


class RivalsBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()


bot = RivalsBot()


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


# MODE COMMAND
@bot.tree.command(name="mode", description="Choose a random Marvel Rivals mode")
async def mode(interaction: discord.Interaction):

    modes = [

        "Quick Play",
        "Ranked"
    ]

    chosen_mode = random.choice(modes)

    await interaction.response.send_message(
        f"🎮 Mode: **{chosen_mode}** who plays arcade anyways... ):<"
    )


# HERO COMMAND
@bot.tree.command(name="hero", description="Choose a random Marvel Rivals hero")
async def hero(interaction: discord.Interaction):

    heroes = [
        "Adam Warlock PRIMARY DOESN'T HEAL DUMMY",
        "Angela",
        "Black Cat MEOW",
        "Black Panther",
        "Black Widow YAY YOU'RE THROWING ",
        "Blade",
        "Captain America",
        "Cloak & Dagger",
        "Daredevil",
        "Deadpool",
        "Doctor Strange",
        "Elsa",
        "MOMMY Emma",
        "Cams ONLY lord GAMBIT",
        "Groot",
        "Hawkeye",
        "Hela I HOPE YOU CAN AIM",
        "Hulk",
        "Human Torch",
        "Invisible Woman",
        "Iron Fist THE NINJA",
        "Iron Man",
        "Jeffy boi",
        "Loki",
        "Luna Snow",
        "Magik",
        "Magneto NGL I FORGOT SHE HAD THIS ONE",
        "Mantis",
        "Mister Fantastic",
        "Moon Knight NO AIM REQUIRED, YOURE GONNA NEED THAT",
        "Namor",
        "Peni",
        "FIONEX",
        "Psylocke",
        "Rocket",
        "MOMMY ROGUE",
        "Scarlet Witch - CONGRATS NO AIM REQUIRED",
        "Spider-Man",
        "Squirrel Girl - EWWW PASS",
        "Star-Lord",
        "Storm",
        "Punisher",
        "Thor",
        "THONG",
        "ULTRON",
        "Venom",
        "THE FURRY - WHITE FOX",
        "Winter Soldier",
        "Wolverine"
    ]

    chosen_hero = random.choice(heroes)

    await interaction.response.send_message(
        f"🦸 I NEED A HERO: **{chosen_hero}** NO SWAPPING CAM IDC IF YOUR AIM SUCKS"
    )

keep_alive()
bot.run(TOKEN)
import os
import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv

# Carica le variabili d'ambiente dal file .env
load_dotenv()

GUILD_ID = # sostituisci con l'ID del tuo server se cambia


class Client(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True

        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        guild = discord.Object(id=GUILD_ID)
        self.tree.copy_global_to(guild=guild)
        synced = await self.tree.sync(guild=guild)
        print(f"Synced {len(synced)} commands to guild {guild.id}")

    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")
        print("Bot pronto.")


client = Client()


@client.tree.command(
    name="candidaturamedia",
    description="Domande per candidatura media",
    guild=discord.Object(id=GUILD_ID)
)
async def candidaturamedia(interaction: discord.Interaction):
    await interaction.response.send_message(
        "INSERISCI I LINK"
    )


@client.tree.command(
    name="candidaturastaff",
    description="Domande per candidatura staff",
    guild=discord.Object(id=GUILD_ID)
)
async def candidaturastaff(interaction: discord.Interaction):
    await interaction.response.send_message(
        "INSERISCI I LINK"
    )


@client.tree.command(
    name="candidaturadeveloper",
    description="Domande per candidatura developer",
    guild=discord.Object(id=GUILD_ID)
)
async def candidaturadeveloper(interaction: discord.Interaction):
    await interaction.response.send_message(
        "INSERISCI I LINK"
    )


def main():
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise RuntimeError("DISCORD_TOKEN non trovato. Imposta il token nel file .env.")
    client.run(token)


if __name__ == "__main__":
    main()

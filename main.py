import discord
import os

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Bot connecté en tant que {client.user}")

@client.event
async def on_message(message):
    if message.author.id == 318312854816161792 and message.embeds:
        for embed in message.embeds:
            if embed.description and "Votre message a été supprimé, car il contenait un lien." in embed.description:
                await message.channel.send(
                    "⛔ • Le lien envoyé n'était pas autorisé, si vous souhaitez qu'il le soit **ouvrez un ticket** (<#1298021310714347570>)."
                )
                break

client.run(os.environ["TOKEN"])

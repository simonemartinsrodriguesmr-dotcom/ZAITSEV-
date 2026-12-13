import discord
from discord.ext import commands
import os

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"ZAITSEV BOT ON - {bot.user}")

@bot.command()
async def setup(ctx):
    guild = ctx.guild
    await ctx.send("🔥 Criando ZAITSEV...")

    cargos = [
        ("CREATOR", 0xFF0000, True),
        ("PILAR ZAITSEV", 0x990000, True),
        ("LIDER DE GUERRA", 0xFF8800, False),
        ("DEUS DA GUERRA", 0xFFD700, False),
        ("GENERAL DE GUERRA", 0x9900FF, False),
        ("SOLDADO DE GUERRA", 0x0099FF, False),
        ("APRENDIZ DE GUERRA", 0x808080, False),
        ("CREATOR FEMININA ZAITSEV", 0xFF0080, True),
        ("PILAR ZAITSEV FEMININA", 0xFF50A0, True),
        ("LIDER DE GUERRA FEMININA", 0xFF96C8, False),
        ("DEUSA DA GUERRA", 0xFF00C8, False),
        ("GENERAL DE GUERRA FEMININA", 0xB400FF, False),
        ("SOLDADA DE GUERRA", 0x00B4FF, False),
        ("APRENDIZ DE GUERRA FEMININA", 0x969696, False),
    ]

    criados = {}
    for nome, cor, adm in reversed(cargos):
        perm = discord.Permissions.all() if adm else discord.Permissions(send_messages=True, connect=True, speak=True, manage_messages=True, mute_members=True, move_members=True)
        role = await guild.create_role(name=nome, colour=discord.Color(cor), permissions=perm, hoist=True)
        criados[nome] = role

    cats = {
        "📂 INFORMAÇÃO": ["•-rules", "•-avisos", "•-hierarquia", "•-significado"],
        "🔥 GASTAÇÃO": ["•-gastar-geral", "•-tell-gastação", "•-memes-e-prints", "•-ranking-gastado"],
        "📸 MÍDIA": ["•-insta", "•-ksm", "•-icon", "•-chat"],
    }
    for cat_nome, canais in cats.items():
        cat = await guild.create_category(cat_nome)
        for ch in canais:
            await guild.create_text_channel(ch, category=cat)

    cat_call = await guild.create_category("🎤 CALL")
    await guild.create_voice_channel("🔊 call-resenha", category=cat_call)
    await guild.create_voice_channel("🔊 call-gastação", category=cat_call)

    await ctx.author.add_roles(criados["CREATOR"])
    await ctx.send("✅ **ZAITSEV CRIADO!**")

bot.run(os.getenv("TOKEN"))

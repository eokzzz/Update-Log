# main.py
# Requer: pip install -U discord.py
import os
import asyncio
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True  # necessário para mudar apelidos e buscar membros

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logado como {bot.user} (ID: {bot.user.id})")

def has_manage_nick_or_owner():
    async def predicate(ctx):
        if ctx.guild is None:
            return False
        if ctx.author == ctx.guild.owner:
            return True
        return ctx.author.guild_permissions.manage_nicknames
    return commands.check(predicate)

@bot.command(name="vingancinha")
@commands.guild_only()
@has_manage_nick_or_owner()
async def vingancinha(ctx, member: discord.Member, *, reason: str = "Brincadeira 😂"):
    """
    Uso: !vingancinha @usuario [motivo opcional]
    - Só quem tem Manage Nicknames ou o dono do servidor pode usar.
    - Envia até 3 mensagens leves e tenta mudar o nickname por 20s (se possível).
    """
    if member == ctx.author:
        await ctx.reply("Não vale se trolar sozinho 😅")
        return
    if member == bot.user:
        await ctx.reply("Não posso trolar a mim mesmo 😎")
        return

    # Mensagens engraçadas (máx 3)
    messages = [
        f"{member.mention} foi identificado como 'sus' — atenção! {reason}",
        f"Alerta: {member.display_name} entrou em modo *troll* por 10 segundos!",
        "Essa foi só uma zoeira leve — tudo volta ao normal em breve 😄"
    ]

    # Envia as mensagens com intervalo
    for m in messages:
        await ctx.send(m)
        await asyncio.sleep(2)  # espera 2 segundos entre mensagens

    # Tenta mudar nickname (se tiver permissão e o membro puder ser gerenciado)
    if ctx.guild.me.guild_permissions.manage_nicknames and member.top_role < ctx.guild.me.top_role:
        original = member.display_name
        new_nick = f"TROLADO-{original}"[:32]  # limite de 32 chars
        try:
            await member.edit(nick=new_nick, reason=f"Brincadeira pedida por {ctx.author}")
            await ctx.send(f"{member.mention} teve o apelido trocado temporariamente para **{new_nick}** 🎭")
            await asyncio.sleep(20)  # tempo que o apelido fica trocado
        except discord.Forbidden:
            await ctx.send("Eu não tenho permissão para mudar o apelido desse usuário.")
        except Exception as e:
            await ctx.send(f"Ocorreu um erro ao tentar mudar o apelido: {e}")
        else:
            # tenta restaurar o apelido original
            try:
                await member.edit(nick=original, reason="Restaurando apelido após brincadeira")
                await ctx.send("Apelido restaurado ✅")
            
                
            



      
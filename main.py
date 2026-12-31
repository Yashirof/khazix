"""Kha'Zix Bot: confere se um Riot ID já está em uso."""

import logging
import os

import aiohttp
import discord
from discord import app_commands
from dotenv import load_dotenv

import riot


def montar_embed(nome: str, tag: str, resultado: riot.Resultado) -> discord.Embed:
    if resultado is riot.Resultado.EM_USO:
        titulo, texto, cor = "Em uso", "Já existe uma conta com esse Riot ID.", 0xC0392B
    else:
        titulo, cor = "Parece livre", 0x6C3FC5
        texto = "Nenhuma conta usa esse Riot ID agora. A Riot ainda pode recusar nomes reservados."
    embed = discord.Embed(title=titulo, description=texto, color=cor)
    embed.add_field(name="Riot ID", value=discord.utils.escape_markdown(f"{nome}#{tag}"))
    return embed


class KhazixBot(discord.Client):
    def __init__(self, chave: str):
        super().__init__(intents=discord.Intents.default())
        self.tree = app_commands.CommandTree(self)

        @self.tree.command(name="check", description="Confere se um Riot ID está em uso")
        @app_commands.describe(riot_id="Nome e tag, como Fulano#BR1")
        async def check(interacao: discord.Interaction, riot_id: str):
            try:
                nome, tag = riot.separar(riot_id)
            except ValueError as erro:
                await interacao.response.send_message(str(erro), ephemeral=True)
                return
            await interacao.response.defer()
            try:
                resultado = await riot.consultar(self.sessao, chave, nome, tag)
                await interacao.followup.send(embed=montar_embed(nome, tag, resultado))
            except riot.RiotErro as erro:
                logging.warning("Consulta falhou: %s", erro)
                await interacao.followup.send(f"Não consegui consultar: {erro}.")

    async def setup_hook(self):
        self.sessao = aiohttp.ClientSession()
        await self.tree.sync()

    async def close(self):
        if hasattr(self, "sessao"):
            await self.sessao.close()
        await super().close()


def main():
    load_dotenv()
    token, chave = os.getenv("DISCORD_TOKEN"), os.getenv("RIOT_API_KEY")
    if not token or not chave:
        raise SystemExit("Preencha DISCORD_TOKEN e RIOT_API_KEY no arquivo .env.")
    KhazixBot(chave).run(token, root_logger=True)


if __name__ == "__main__":
    main()

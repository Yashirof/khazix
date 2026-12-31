"""Consulta de Riot ID na API oficial da Riot Games."""

from enum import Enum
from urllib.parse import quote

import aiohttp

API = "https://americas.api.riotgames.com"


class Resultado(Enum):
    EM_USO = "em uso"
    LIVRE = "livre"


class RiotErro(Exception):
    """A consulta não pôde ser feita."""


def separar(riot_id: str) -> tuple[str, str]:
    """Separa "Nome#TAG" e confere os tamanhos aceitos pela Riot."""
    nome, sinal, tag = riot_id.strip().rpartition("#")
    nome, tag = nome.strip(), tag.strip()
    if not sinal:
        raise ValueError("Escreva o Riot ID completo, como `Nome#BR1`.")
    if not 3 <= len(nome) <= 16:
        raise ValueError("O nome precisa ter de 3 a 16 caracteres.")
    if not 3 <= len(tag) <= 5 or not tag.isalnum():
        raise ValueError("A tag precisa ter de 3 a 5 letras ou números.")
    return nome, tag


async def consultar(sessao: aiohttp.ClientSession, chave: str, nome: str, tag: str) -> Resultado:
    url = f"{API}/riot/account/v1/accounts/by-riot-id/{quote(nome, safe='')}/{quote(tag, safe='')}"
    try:
        async with sessao.get(
            url, headers={"X-Riot-Token": chave}, timeout=aiohttp.ClientTimeout(total=10)
        ) as resposta:
            status = resposta.status
    except (aiohttp.ClientError, TimeoutError) as erro:
        raise RiotErro("a Riot não respondeu") from erro
    if status == 200:
        return Resultado.EM_USO
    if status == 404:
        return Resultado.LIVRE
    if status in (401, 403):
        raise RiotErro("a chave da Riot venceu ou é inválida")
    if status == 429:
        raise RiotErro("muitas consultas seguidas, espere um pouco")
    raise RiotErro(f"a Riot devolveu o erro {status}")

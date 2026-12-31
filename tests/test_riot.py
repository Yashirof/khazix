import asyncio

import pytest
from aiohttp import ClientSession, web

import riot
from main import KhazixBot, montar_embed


def test_separar():
    assert riot.separar(" Hide on bush#KR1 ") == ("Hide on bush", "KR1")
    for ruim in ("SemTag", "ab#BR1", "x" * 17 + "#BR1", "Nome#B", "Nome#BR-1"):
        with pytest.raises(ValueError):
            riot.separar(ruim)


def test_consultar(monkeypatch):
    async def cenario():
        async def rota(pedido):
            assert pedido.headers["X-Riot-Token"] == "chave"
            return web.Response(status=int(pedido.match_info["tag"]))
        app = web.Application()
        app.router.add_get("/riot/account/v1/accounts/by-riot-id/{nome}/{tag}", rota)
        servidor = web.AppRunner(app)
        await servidor.setup()
        site = web.TCPSite(servidor, "127.0.0.1", 0)
        await site.start()
        monkeypatch.setattr(riot, "API", f"http://127.0.0.1:{site._server.sockets[0].getsockname()[1]}")
        async with ClientSession() as sessao:
            assert await riot.consultar(sessao, "chave", "Hide on/é", "200") is riot.Resultado.EM_USO
            assert await riot.consultar(sessao, "chave", "a", "404") is riot.Resultado.LIVRE
            for codigo in ("401", "403", "429", "503"):
                with pytest.raises(riot.RiotErro):
                    await riot.consultar(sessao, "chave", "a", codigo)
        await servidor.cleanup()
    asyncio.run(cenario())


def test_bot_e_embed():
    async def cenario():
        assert [c.name for c in KhazixBot("x").tree.get_commands()] == ["check"]
    asyncio.run(cenario())
    assert montar_embed("a", "BR1", riot.Resultado.LIVRE).title == "Parece livre"

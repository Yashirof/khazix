# Kha'Zix Bot

[![Testes](https://github.com/Yashirof/khazix/actions/workflows/testes.yml/badge.svg)](https://github.com/Yashirof/khazix/actions/workflows/testes.yml)

Bot de Discord que confere se um Riot ID já está em uso, pela API oficial da Riot Games.

```
/check riot_id:Fulano#BR1
```

## Como rodar

Precisa do Python 3.11 ou mais novo.

```bash
git clone https://github.com/Yashirof/khazix khazix
cd khazix
python3 -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # preencha o arquivo .env
python main.py
```

A chave da Riot sai em [developer.riotgames.com](https://developer.riotgames.com). A de desenvolvimento vence em 24 horas; para deixar o bot no ar, peça uma chave de produto.

Ao convidar o bot, marque os escopos `bot` e `applications.commands`.

## O que mudou na versão 2

A primeira versão procurava nomes de invocador em um site de terceiros. O League passou a usar Riot ID (`Nome#TAG`), então o bot agora consulta a própria Riot. "Parece livre" quer dizer que nenhuma conta usa o ID no momento; a Riot ainda pode recusar nomes reservados.

## Testes

```bash
pip install pytest
python -m pytest
```

Este projeto não é endossado pela Riot Games.

## Créditos

A primeira versão teve commits de nica e Julie Suzuya.

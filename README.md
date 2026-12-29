import sqlite3
from pathlib import Path

import pandas as pd
import requests

URL = (
    "https://servicodados.ibge.gov.br/api/v3/agregados/6579"
    "/periodos/-1/variaveis/9324?localidades=N6[all]"
)


def extrair():
    resposta = requests.get(URL, timeout=60)
    resposta.raise_for_status()
    return resposta.json()


def transformar(dados):
    linhas = []
    for item in dados[0]["resultados"][0]["series"]:
        municipio, uf = item["localidade"]["nome"].rsplit(" - ", 1)
        for ano, valor in item["serie"].items():
            linhas.append(
                {"municipio": municipio, "uf": uf, "ano": ano, "populacao": valor}
            )
    tabela = pd.DataFrame(linhas)
    tabela["populacao"] = pd.to_numeric(tabela["populacao"], errors="coerce")
    return tabela.dropna()


def carregar(tabela):
    Path("data").mkdir(exist_ok=True)
    con = sqlite3.connect("data/ibge.db")
    tabela.to_sql("populacao", con, if_exists="replace", index=False)
    con.close()


tabela = transformar(extrair())
carregar(tabela)
print(f"{len(tabela)} municipios salvos")
print(tabela.nlargest(10, "populacao").to_string(index=False))
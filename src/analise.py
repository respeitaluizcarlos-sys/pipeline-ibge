import sqlite3

import matplotlib.pyplot as plt
import pandas as pd

con = sqlite3.connect("data/ibge.db")

estados = pd.read_sql(
    """
    SELECT uf,
           COUNT(*) AS municipios,
           SUM(populacao) AS populacao
    FROM populacao
    GROUP BY uf
    ORDER BY populacao DESC
    """,
    con,
)
con.close()

print(estados.to_string(index=False))

dados = estados.sort_values("populacao")
plt.figure(figsize=(10, 8))
plt.barh(dados["uf"], dados["populacao"] / 1_000_000)
plt.title("População por estado (milhões)")
plt.tight_layout()
plt.savefig("images/populacao_estados.png")
plt.close()

print("Gráfico salvo em images/")
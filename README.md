# Pipeline de dados: população do Brasil (IBGE)

Pipeline em Python que coleta estimativas de população na API do IBGE, trata os dados, salva em SQLite e gera uma análise por estado.

## Etapas
1. **Extração:** consulta à API de agregados do IBGE.
2. **Transformação:** separa município e UF e converte a população em número.
3. **Carga:** grava a tabela em um banco SQLite.
4. **Análise:** agrupa por estado com SQL e gera um gráfico.

## Resultados (estimativa de 2026)
![População por estado](images/populacao_estados.png)

- Foram coletados 5.571 municípios, somando cerca de 214,2 milhões de habitantes.
- São Paulo concentra cerca de 21,6% da população.
- SP, MG e RJ juntos somam cerca de 39,6%.
- Roraima é o estado menos populoso, com cerca de 761 mil habitantes.

## Como executar

```
pip install -r requirements.txt
python src/pipeline.py
python src/analise.py
```
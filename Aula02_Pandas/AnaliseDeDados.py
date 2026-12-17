import pandas as pd
from pathlib import Path

caminho = Path(__file__).parent / "cancelamentos.csv"

tabela = pd.read_csv(caminho, encoding="latin1")

print(tabela)

print("===============================  ===============================")

tabela = tabela.dropna()
print(tabela.info())
print(tabela.describe().round(1))

print("===============================  ===============================")

import plotly.express as px
grafico = px.pie(
    tabela,
    values="ligacoes_callcenter",
    names="sexo",
    title="Contatos 12m"
)

grafico.show()
"""Temporary script to generate improved EDA.ipynb."""
import json
from pathlib import Path

CODE_CELLS = [
    """from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Configuracao global
pd.set_option("display.max_columns", None)
sns.set_theme(style="whitegrid", palette="deep")
plt.rcParams["figure.figsize"] = (10, 5)
plt.rcParams["font.size"] = 11

MIN_MINUTES = 900  # ~10 jogos de 90 min
DATA_PATH = Path("../data/players_data-2025_2026.csv")
OUTPUT_PATH = Path("../data/dream_team_2025_26.csv")""",
    """COLUMNS = [
    "Player", "Pos", "Squad", "Comp", "Age",
    "Min", "90s",
    "Gls", "Ast", "G+A",
    "Saves", "Save%",
    "TklW", "Int", "PK",
]

df = pd.read_csv(DATA_PATH, usecols=COLUMNS)

# Posicao principal (ex: "MF,FW" -> "MF")
df["Pos"] = df["Pos"].str.split(",").str[0]

# Metrica defensiva composta
df["Tkl+Int"] = df["TklW"] + df["Int"]

# Manter apenas o registro com mais minutos quando o jogador atuou em mais de um clube
df = (
    df.sort_values("Min", ascending=False)
    .drop_duplicates(subset=["Player"], keep="first")
    .reset_index(drop=True)
)

# Filtro de elegibilidade por tempo em campo
df_eligible = df[df["Min"] >= MIN_MINUTES].copy()

print(f"Total de jogadores (unicos): {len(df)}")
print(f"Elegiveis (>={MIN_MINUTES} min): {len(df_eligible)}")
df_eligible.head()""",
    """print("=== Valores ausentes (elegiveis) ===")
print(df_eligible.isnull().sum())

print("\\n=== Estatisticas de minutos ===")
print(df_eligible["Min"].describe())

print("\\n=== Jogadores por liga ===")
print(df_eligible["Comp"].value_counts())

print("\\n=== Distribuicao por posicao ===")
print(df_eligible["Pos"].value_counts())""",
    """# Metricas normalizadas por 90 minutos
for col, new_col in [
    ("Gls", "Gls_per90"),
    ("Ast", "Ast_per90"),
    ("G+A", "GA_per90"),
    ("Tkl+Int", "TklInt_per90"),
]:
    df_eligible[new_col] = df_eligible[col] / df_eligible["90s"]

df_eligible[[
    "Player", "Squad", "Comp", "Pos", "Min",
    "Gls", "Gls_per90", "Ast_per90", "GA_per90", "TklInt_per90",
]].head(10)""",
    """def top_n(df, metric, n=10, pos=None, cols=None):
    \"\"\"Retorna top N jogadores por metrica, opcionalmente filtrado por posicao.\"\"\"
    data = df.copy()
    if pos:
        data = data[data["Pos"] == pos]
    if cols is None:
        cols = ["Player", "Squad", "Comp", "Pos", "Min", metric]
    return data.sort_values(metric, ascending=False).head(n)[cols]


def plot_top(data, metric, title, xlabel):
    \"\"\"Grafico de barras horizontal com estilo consistente.\"\"\"
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=data, x=metric, y="Player", hue="Comp", ax=ax, dodge=False)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("")
    ax.legend(title="Liga", bbox_to_anchor=(1.02, 1), loc="upper left")
    plt.tight_layout()
    plt.show()""",
    """# Top 10 Artilheiros (por 90 min)
top_scorers = top_n(
    df_eligible, "Gls_per90", n=10,
    cols=["Player", "Squad", "Comp", "Pos", "Min", "Gls", "Gls_per90"],
)
display(top_scorers)
plot_top(top_scorers, "Gls_per90", "Top 10 Artilheiros (por 90 min)", "Gols/90")""",
    """# Top 10 Assistentes (por 90 min)
top_assists = top_n(
    df_eligible, "Ast_per90", n=10,
    cols=["Player", "Squad", "Comp", "Pos", "Min", "Ast", "Ast_per90"],
)
display(top_assists)
plot_top(top_assists, "Ast_per90", "Top 10 Assistentes (por 90 min)", "Assistencias/90")""",
    """# Top 10 Jogadores Ofensivos (G+A por 90 min)
top_offensive = top_n(
    df_eligible, "GA_per90", n=10,
    cols=["Player", "Squad", "Comp", "Pos", "Min", "G+A", "GA_per90"],
)
display(top_offensive)
plot_top(top_offensive, "GA_per90", "Top 10 Jogadores Ofensivos (por 90 min)", "G+A/90")""",
    """# Top 10 Defensores — somente DF
top_defenders = top_n(
    df_eligible, "TklInt_per90", n=10, pos="DF",
    cols=["Player", "Squad", "Comp", "Min", "Tkl+Int", "TklInt_per90"],
)
display(top_defenders)
plot_top(top_defenders, "TklInt_per90", "Top 10 Defensores (por 90 min)", "Desarmes+Interceptacoes/90")""",
    """# Top 10 Goleiros — somente GK
top_goalkeepers = top_n(
    df_eligible, "Saves", n=10, pos="GK",
    cols=["Player", "Squad", "Comp", "Min", "Saves", "Save%"],
)
display(top_goalkeepers)
plot_top(top_goalkeepers, "Saves", "Top 10 Goleiros (defesas totais)", "Defesas")""",
    """# Comparacao entre ligas: media por posicao (ofensiva)
league_offense = (
    df_eligible.groupby(["Comp", "Pos"])["GA_per90"]
    .mean()
    .unstack("Pos")
    .round(3)
)

# Intensidade defensiva media entre zagueiros/laterais (DF)
league_defense = (
    df_eligible[df_eligible["Pos"] == "DF"]
    .groupby("Comp")["TklInt_per90"]
    .mean()
    .sort_values(ascending=False)
    .round(3)
)

print("=== Producao ofensiva media (G+A/90) por liga e posicao ===")
display(league_offense)

print("\\n=== Intensidade defensiva media (DF, Tkl+Int/90) ===")
display(league_defense)""",
    """def select_dream_team(df, max_per_club=2):
    \"\"\"Monta Dream Team 3-5-2 com criterios por posicao e limite por clube.\"\"\"
    selections = []
    club_count = {}

    rules = [
        ("GK", 1, "Saves"),
        ("DF", 3, "TklInt_per90"),
        ("MF", 5, "Ast_per90"),
        ("FW", 2, "GA_per90"),
    ]

    for pos, qty, metric in rules:
        pool = df[df["Pos"] == pos].sort_values(metric, ascending=False)
        picked = []

        for _, row in pool.iterrows():
            club = row["Squad"]
            if club_count.get(club, 0) >= max_per_club:
                continue
            picked.append(row)
            club_count[club] = club_count.get(club, 0) + 1
            if len(picked) == qty:
                break

        selections.extend(picked)

    return pd.DataFrame(selections)[
        [
            "Player", "Pos", "Squad", "Comp", "Min",
            "Gls_per90", "Ast_per90", "GA_per90", "TklInt_per90", "Saves", "Save%",
        ]
    ]


dream_team = select_dream_team(df_eligible, max_per_club=2)

print("\\n DREAM TEAM 2025/26")
display(dream_team)""",
    """dream_team.to_csv(OUTPUT_PATH, index=False)
print(f"Dream Team exportado para: {OUTPUT_PATH.resolve()}")""",
]

MARKDOWN_CELL = {
    "cell_type": "markdown",
    "metadata": {},
    "source": [
        "# Analise de desempenho dos Jogadores de 2025/2026\n",
        "\n",
        "**Objetivo:** explorar estatisticas de jogadores das 5 grandes ligas europeias "
        "e montar um Dream Team com metricas normalizadas por 90 minutos.\n",
        "\n",
        "**Fonte:** `data/players_data-2025_2026.csv` (FBref)\n",
        "\n",
        "**Criterios de elegibilidade:** minimo de 900 minutos (~10 jogos completos)",
    ],
}


def to_source(code: str) -> list[str]:
    lines = code.split("\n")
    return [line + "\n" for line in lines]


notebook = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {
            "name": "python",
            "version": "3.11.0",
        },
    },
    "cells": [MARKDOWN_CELL]
    + [
        {
            "cell_type": "code",
            "metadata": {},
            "source": to_source(code),
            "outputs": [],
            "execution_count": None,
        }
        for code in CODE_CELLS
    ],
}

output = Path(__file__).with_name("EDA.ipynb")
output.write_text(json.dumps(notebook, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Notebook written: {output}")


# 📊 Análise de Desempenho de Jogadores: Ligas Europeias (Temporada 2025/26)

## 📌 Visão Geral do Projeto
Este projeto apresenta uma análise abrangente e orientada a dados sobre o desempenho dos jogadores de futebol nas principais ligas da Europa (Premier League, La Liga, Serie A, Bundesliga e Ligue 1) durante a temporada **2025/26**.

O grande objetivo aqui foi ir além das estatísticas básicas (como apenas gols e assistências) e mergulhar em métricas avançadas para descobrir talentos subestimados, avaliar a eficiência dos atletas por tempo em campo e entender o real impacto de cada um no jogo. O projeto funciona como uma simulação real de uma ferramenta de scout e recrutamento de um clube moderno.

---

## 💡 Principais Insights Descobertos
* **A "Joia Escondida":** Identificação de jogadores de times de meio de tabela que superaram atletas de clubes de elite em métricas esperadas (como xG e xA) por 90 minutos.
* **Motores Defensivos:** Isolamento dos meio-campistas com as maiores taxas de recuperação de bola sob pressão intensa do adversário.
* **Idade vs. Eficiência:** Uma análise visual clara sobre o ponto de queda de rendimento físico e técnico de pontas acima de 31 anos em relação a dribles certos e conduções progressivas nesta temporada.

---

## 🛠️ Tecnologias e Habilidades Demonstradas
* **Tratamento e Limpeza de Dados (Data Wrangling):** Python (`Pandas`) – tratamento de dados ausentes, padronização de nomes de jogadores e normalização de estatísticas por 90 minutos.
* **Análise Exploratória de Dados (EDA):** Estruturação de consultas para filtrar os principais destaques de cada liga e posição.
* **Visualização de Dados:** Construção de gráficos interativos com `Matplotlib` e `Seaborn` para comparar o perfil dos atletas lado a lado.
* **Storytelling e Narrativa:** Tradução de agrupamentos estatísticos complexos em recomendações práticas para tomada de decisão (recrutamento).

---

## 📁 Estrutura do Repositório
```text
├── data/               # Conjuntos de dados brutos e tratados (principais métricas estatísticas)
├── notebooks/          # Jupyter Notebooks com o passo a passo da limpeza e análise (EDA)
└── README.md           # Documentação do projeto
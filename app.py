# Painel em Streamlit: mostra os dados do data/dados.txt e responde as perguntas 1 e 2.
# Rodar da pasta raiz:  streamlit run app.py
# Não precisa de chave da Riot: usa o dados.txt que já está no repositório.

import streamlit as st

from src.analisador import Analisador
from src.perguntas import champions_para_tabela, pergunta1, pergunta2

CAMINHO_DADOS = "data/dados.txt"
TOTAL_PARTIDAS = 500   # partidas coletadas (QTD_PARTIDAS do coleta.py); usado só para estimar nº de jogos

st.set_page_config(page_title="Análise de campeões do LoL", layout="wide")


@st.cache_data
def carrega_champions():
  # Reaproveita a classe Analisador: lê o dados.txt e monta o dicionário.
  # O Streamlit roda o script inteiro a cada clique; o cache evita reler o arquivo toda hora.
  # (não salvamos o JSON aqui: o painel não precisa dele)
  analisador = Analisador(CAMINHO_DADOS, "data/champions.json")
  analisador.le_arquivo()
  return analisador.processa_linhas()


champions = carrega_champions()

st.title("Qual campeão de LoL vale a pena escolher?")
st.write(
  "Dados reais de partidas ranqueadas do servidor BR, coletados pela API oficial da Riot. "
  "Win rate é a porcentagem de vitórias do campeão; pick rate é a porcentagem de partidas em "
  "que ele aparece."
)

if not champions:
  st.error("Sem dados. Rode primeiro: python3 coleta.py")
  st.stop()

# ---------- controles (barra lateral) ----------
st.sidebar.header("Filtros")
pick_minimo = st.sidebar.slider(
  "Pick rate mínimo (%)", 0.0, 12.0, 0.0, 0.5,
  help="Só considera campeões escolhidos em pelo menos essa porcentagem das partidas. "
       "Quanto maior, mais jogos cada campeão tem e mais confiável é o win rate."
)
rota = st.sidebar.selectbox("Rota", ["Todas", "Top", "Jungle", "Mid", "ADC", "Suporte"])

tabela = champions_para_tabela(champions)
tabela["Jogos (aprox.)"] = (tabela["Pick rate (%)"] / 100 * TOTAL_PARTIDAS).round().astype(int)
tabela = tabela[tabela["Pick rate (%)"] >= pick_minimo]
if rota != "Todas":
  tabela = tabela[tabela["Rotas"].str.contains(rota)]

if tabela.empty:
  st.warning("Nenhum campeão com esses filtros. Diminua o pick rate mínimo.")
  st.stop()

col1, col2, col3 = st.columns(3)
col1.metric("Campeões na análise", len(tabela))
col2.metric("Win rate médio (%)", f"{tabela['Win rate (%)'].mean():.1f}")
col3.metric("Partidas coletadas", TOTAL_PARTIDAS)

# ---------- pergunta 1 ----------
st.header("Pergunta 1: quem ganha mais jogando em duas rotas?")
r1 = pergunta1(champions, pick_minimo)
if r1 is None:
  st.write("Nenhum campeão joga em duas rotas com esse filtro.")
else:
  jogos = round(champions[r1["campeao"]]["pick_rate"] / 100 * TOTAL_PARTIDAS)
  st.success(
    f"**{r1['campeao']}** tem a maior win rate entre os que jogam em duas rotas "
    f"({r1['win_rate']:.2f}% em cerca de {jogos} jogos). "
    f"A melhor sinergia dele é **{r1['sinergia']}** ({r1['win_rate_sinergia']:.2f}% de win rate)."
  )
st.caption(
  "Mexa no pick rate mínimo na barra lateral: se a resposta muda ao exigir mais jogos, "
  "ela não era tão firme. O maior entre muitos campeões costuma ser o que teve um pouco de sorte."
)

# ---------- pergunta 2 ----------
st.header("Pergunta 2: quais campeões são mais e menos escolhidos?")
r2 = pergunta2(champions)
c1, c2, c3 = st.columns(3)
c1.metric("Mais escolhido", r2["maior"][0], f"{r2['maior'][1]:.2f}% das partidas", delta_color="off")
c2.metric("Menos escolhido", r2["menor"][0], f"{r2['menor'][1]:.2f}% das partidas", delta_color="off")
c3.metric("Mediana", r2["mediana"][0], f"{r2['mediana'][1]:.2f}% das partidas", delta_color="off")

# ---------- gráficos ----------
st.header("Gráficos")
aba1, aba2 = st.tabs(["Mais escolhidos", "Win rate x pick rate"])
with aba1:
  top = tabela.sort_values("Pick rate (%)", ascending=False).head(15)
  st.bar_chart(top.set_index("Campeão")["Pick rate (%)"])
with aba2:
  st.scatter_chart(tabela, x="Pick rate (%)", y="Win rate (%)")
  st.caption("Cada ponto é um campeão. À esquerda, poucos jogos: os valores variam mais.")

# ---------- tabela ----------
st.header("Todos os campeões")
st.dataframe(tabela.sort_values("Win rate (%)", ascending=False), hide_index=True)

st.download_button(
  "Baixar tabela em CSV",
  data=tabela.to_csv(index=False).encode("utf-8-sig"),
  file_name="campeoes.csv",
  mime="text/csv",
)
st.caption("Fonte: API oficial da Riot Games (Match-V5), partidas ranqueadas solo/duo do servidor BR.")

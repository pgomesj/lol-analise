# THREAD 2: tira as partidas da fila e organiza com pandas
# no MESMO FORMATO dos dados brutos do trabalho inicial:
# Nome do Campeao;Win Rate (%);Pick Rate (%);Rotas;Counters (mais fortes contra);Sinergias (funcionam bem com)

import pandas as pd

ROTAS = {"TOP": "Top", "JUNGLE": "Jungle", "MIDDLE": "Mid", "BOTTOM": "ADC", "UTILITY": "Suporte"}
CABECALHO = ["Nome do Campeao", "Win Rate (%)", "Pick Rate (%)", "Rotas",
             "Counters (mais fortes contra)", "Sinergias (funcionam bem com)"]


def extrai_linhas(partida):
  # 1 partida -> 10 linhas (uma por jogador)
  linhas = []
  for p in partida["info"]["participants"]:
    linhas.append({
      "partida": partida["metadata"]["matchId"],
      "time": p["teamId"],
      "campeao": p["championName"],
      "rota": ROTAS.get(p["teamPosition"], "?"),
      "vitoria": p["win"],
    })
  return linhas


def monta_tabela(df, min_jogos=5, min_par=2):
  total_partidas = df["partida"].nunique()

  # pares de campeões na mesma partida -> aliados (sinergias) e inimigos (counters)
  pares = df.merge(df, on="partida", suffixes=("", "_outro"))
  pares = pares[pares["campeao"] != pares["campeao_outro"]]
  aliados = pares[pares["time"] == pares["time_outro"]]
  inimigos = pares[pares["time"] != pares["time_outro"]]

  wr_aliados = aliados.groupby(["campeao", "campeao_outro"])["vitoria"].agg(["mean", "count"])
  wr_aliados = wr_aliados[wr_aliados["count"] >= min_par]
  wr_inimigos = inimigos.groupby(["campeao", "campeao_outro"])["vitoria"].agg(["mean", "count"])
  wr_inimigos = wr_inimigos[wr_inimigos["count"] >= min_par]

  tabela = []
  for nome, jogos in df.groupby("campeao"):
    if len(jogos) < min_jogos:
      continue

    # rotas: as (até 2) mais jogadas, com pelo menos 20% dos jogos dele
    contagem = jogos["rota"].value_counts()
    rotas = [r for r, n in contagem.head(2).items() if r != "?" and n / len(jogos) >= 0.2]

    sinergias = []   # aliados com quem ele MAIS ganha
    if nome in wr_aliados.index.get_level_values(0):
      sinergias = wr_aliados.loc[nome].sort_values("mean", ascending=False).head(3).index.tolist()

    counters = []    # inimigos contra quem ele MAIS perde
    if nome in wr_inimigos.index.get_level_values(0):
      counters = wr_inimigos.loc[nome].sort_values("mean").head(3).index.tolist()

    tabela.append([
      nome,
      f"{jogos['vitoria'].mean() * 100:.2f}%",
      f"{len(jogos) / total_partidas * 100:.2f}%",
      " e ".join(rotas),
      ", ".join(counters),
      ", ".join(sinergias),
    ])

  return pd.DataFrame(tabela, columns=CABECALHO)


def escreve_dados_brutos(linhas, caminho):
  tabela = monta_tabela(pd.DataFrame(linhas))
  tabela.to_csv(caminho, sep=";", index=False)
  print(f"[organizador] {caminho} atualizado com {len(tabela)} campeões.")


def organiza(fila_partidas, caminho, a_cada=20):
  linhas = []
  partidas = 0
  while True:
    partida = fila_partidas.get()     # espera aqui enquanto o coletor está em cooldown
    if partida is None:               # coletor avisou que acabou
      break
    linhas.extend(extrai_linhas(partida))
    partidas += 1
    if partidas % a_cada == 0:        # salva parcial: se a chave expirar, nada se perde
      escreve_dados_brutos(linhas, caminho)

  if linhas and partidas % a_cada != 0:   # salva o que sobrou depois do último parcial
    escreve_dados_brutos(linhas, caminho)
  print(f"[organizador] fim: {partidas} partidas organizadas.")

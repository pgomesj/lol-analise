# Respostas das perguntas 1 e 2 do trabalho inicial, em forma de funções.
# Ficam separadas do app.py (Streamlit) para o código ficar organizado e fácil de testar.
# A lógica é a mesma do main.py: só que aqui as funções devolvem os resultados
# em vez de imprimir, assim o painel pode mostrá-los.

import pandas as pd


def champions_para_tabela(champions):
  # dicionário champions -> DataFrame (uma linha por campeão), para mostrar no painel
  linhas = []
  for nome, dados in champions.items():
    linhas.append({
      "Campeão": nome,
      "Win rate (%)": dados["win_rate"],
      "Pick rate (%)": dados["pick_rate"],
      "Rotas": " e ".join(dados["rotas"]),
      "Counters": ", ".join(dados["counters"]),
      "Sinergias": ", ".join(dados["sinergias"]),
    })
  return pd.DataFrame(linhas)


def pergunta1(champions, pick_minimo=0):
  # Entre os campeões que jogam em duas rotas, qual tem a maior win rate?
  # E, entre as sinergias dele, qual é a melhor?
  # pick_minimo (opcional): só considera como candidatos campeões com pick rate >= esse valor.
  # Serve para testar se a resposta muda quando exigimos mais jogos por campeão.
  # Com pick_minimo=0 (padrão) a função se comporta igual à do main.py.
  melhor_nome = ""
  melhor_wr = 0
  for nome, dados in champions.items():
    if dados["pick_rate"] < pick_minimo:
      continue
    if len(dados["rotas"]) == 2 and dados["win_rate"] > melhor_wr:
      melhor_nome = nome
      melhor_wr = dados["win_rate"]

  if melhor_nome == "":
    return None   # ninguém joga em duas rotas nos dados

  melhor_sinergia = ""
  melhor_wr_sinergia = 0
  for sinergia in champions[melhor_nome]["sinergias"]:
    try:
      wr = champions[sinergia]["win_rate"]
    except KeyError:
      continue    # sinergia que não está nos dados (poucos jogos): ignora
    if wr > melhor_wr_sinergia:
      melhor_sinergia = sinergia
      melhor_wr_sinergia = wr

  return {
    "campeao": melhor_nome,
    "win_rate": melhor_wr,
    "sinergia": melhor_sinergia,
    "win_rate_sinergia": melhor_wr_sinergia,
  }


def pergunta2(champions):
  # Qual campeão tem o maior pick rate, o menor e qual está na mediana?
  pares = []
  for nome, dados in champions.items():
    pares.append((dados["pick_rate"], nome))
  pares.sort()

  if not pares:
    return None

  menor_pr, menor_nome = pares[0]
  maior_pr, maior_nome = pares[-1]
  med_pr, med_nome = pares[len(pares) // 2]

  return {
    "maior": (maior_nome, maior_pr),
    "menor": (menor_nome, menor_pr),
    "mediana": (med_nome, med_pr),
  }

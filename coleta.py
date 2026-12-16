# PASSO 1 (precisa da chave): consome a API de partidas até juntar QTD_PARTIDAS
# e gera o data/dados.txt no formato do trabalho inicial.
# Coletor e organizador rodam em paralelo: enquanto a API está em cooldown,
# as partidas que já chegaram vão sendo organizadas.
# Rodar da pasta raiz:  python coleta.py      (depois: python main.py)

import queue
import threading
import requests

from src.riot_api import RiotAPI, carrega_chave
from src.coletor import coleta
from src.organizador import organiza

QTD_PARTIDAS = 5000
DADOS_BRUTOS = "data/dados.txt"


def le_jogadores(caminho):
  # cada linha do arquivo: Nome#TAG
  # encoding="utf-8" para nomes com acento (ç, á...) funcionarem no Windows
  jogadores = []
  with open(caminho, encoding="utf-8") as arquivo:
    linhas = arquivo.readlines()
  for linha in linhas:
    linha = linha.strip()
    if not linha:
      continue
    try:
      nome, tag = linha.split("#")
      jogadores.append((nome, tag))
    except ValueError:
      print(f"Linha ignorada (use o formato Nome#TAG): {linha}")
  return jogadores


def main():
  chave = carrega_chave()
  if not chave:
    return
  api = RiotAPI(chave)

  puuids = []
  for nome, tag in le_jogadores("data/jogadores.txt"):
    try:
      puuids.append(api.busca_puuid(nome, tag))
      print(f"Jogador encontrado: {nome}#{tag}")
    except requests.exceptions.HTTPError as erro:
      print(f"Jogador ignorado: {nome}#{tag} ({erro})")

  if not puuids:
    print("Nenhum jogador encontrado. Confira o data/jogadores.txt e a chave no .env.")
    return

  fila_partidas = queue.Queue()
  coletor = threading.Thread(target=coleta, args=(api, puuids, fila_partidas, QTD_PARTIDAS))
  coletor.start()                           # thread 1: busca partidas na API...
  organiza(fila_partidas, DADOS_BRUTOS)     # ...enquanto esta organiza o que já chegou
  coletor.join()
  print("Pronto! Agora rode: python main.py")


if __name__ == "__main__":
  main()
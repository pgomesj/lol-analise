# Funções do trabalho inicial (Colab), copiadas SEM alterações.

import json
import os

def cria_txt(caminho, texto):
  if os.path.exists(caminho):
    print("O dados.txt já existe no Drive.")
  else:
    pasta = os.path.dirname(caminho)
    os.makedirs(pasta, exist_ok=True)
    with open(caminho, "w") as arquivo:
      arquivo.write(texto.strip())
    print("O dados.txt não existia, então foi criado a partir do raw_data.")

def le_arquivo(caminho):
  try:
    with open(caminho) as arquivo:
      linhas = arquivo.readlines()
  except FileNotFoundError as erro:
    print("Não foi possível encontrar o arquivo.")
    print(f"Mensagem original: {erro}")
    resultado = []
  else:
    print("Arquivo encontrado, lido e fechado.")
    resultado = linhas
  finally:
    print("A função le_arquivo terminou sua execução.")
  return resultado

def monta_dicionario(linhas):
  champions = {}
  for linha in linhas[1:]:
    linha = linha.strip()
    if not linha:
      continue
    try:
      nome, winrate, pickrate, rotas, counter, sinergias = linha.split(";")
      champions[nome] = {
        "win_rate": float(winrate.strip("%")),
        "pick_rate": float(pickrate.strip("%")),
        "rotas": rotas.split(" e "),
        "counters": counter.split(", "),
        "sinergias": sinergias.split(", ")
      }
    except ValueError as erro:
      print(f"Linha ignorada (Não segue o formato correto): {linha}")
      print(f"Motivo: {erro}")
  return champions

def salva_json(champions, caminho_saida):
  with open(caminho_saida, "w") as arquivo:
    json.dump(champions, arquivo)
  print(f"Arquivo criado com sucesso em '{caminho_saida}'!")

def le_json(caminho_saida):
  try:
    with open(caminho_saida) as arquivo:
      champions = json.load(arquivo)
    print("Arquivo JSON transformado em dicionário.")
  except FileNotFoundError:
    print("Arquivo JSON não encontrado.")
    champions = None
  return champions

def processa_dados(caminho_entrada, caminho_saida):
  linhas = le_arquivo(caminho_entrada)
  if not linhas:
    print("Nada para processar: o JSON não foi criado.")
    return
  champions = monta_dicionario(linhas)
  salva_json(champions, caminho_saida)
  print("Sucesso no processamento dos dados!")

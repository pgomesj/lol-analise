# Classe Analisador (modelo da Aula 5): as funções do trabalho inicial viraram métodos.
# Atributos guardam o que antes passava de função em função.

import json


class Analisador:
  def __init__(self, entrada, saida):
    self.entrada = entrada      # caminho do dados.txt
    self.saida = saida          # caminho do champions.json
    self.linhas = []            # preenchido pelo le_arquivo
    self.champions = {}         # preenchido pelo processa_linhas / le_json

  def le_arquivo(self):
    try:
      with open(self.entrada) as arquivo:
        linhas = arquivo.readlines()
    except FileNotFoundError as erro:
      print("Não foi possível encontrar o arquivo.")
      print(f"Mensagem original: {erro}")
      self.linhas = []
    else:
      print("Arquivo encontrado, lido e fechado.")
      self.linhas = linhas
    finally:
      print("O método le_arquivo terminou sua execução.")
    return self.linhas

  def processa_linhas(self):
    champions = {}
    for linha in self.linhas[1:]:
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
    self.champions = champions
    return self.champions

  def salva_dicionario(self):
    with open(self.saida, "w") as arquivo:
      json.dump(self.champions, arquivo)
    print(f"Arquivo criado com sucesso em '{self.saida}'!")

  def le_json(self):
    try:
      with open(self.saida) as arquivo:
        self.champions = json.load(arquivo)
      print("Arquivo JSON transformado em dicionário.")
    except FileNotFoundError:
      print("Arquivo JSON não encontrado.")
      self.champions = None
    return self.champions

  def processa_dados(self):
    self.le_arquivo()
    if not self.linhas:
      print("Nada para processar: o JSON não foi criado.")
      return
    self.processa_linhas()
    self.salva_dicionario()
    print("Sucesso no processamento dos dados!")

  def __str__(self):
    quantidade = len(self.champions) if self.champions else 0
    return f"Analisador: {quantidade} campeões lidos de '{self.entrada}' (JSON em '{self.saida}')"

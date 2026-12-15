# Programa do trabalho inicial (células 3, 4 e 5 do Colab), agora usando a classe Analisador.
# Os dados brutos agora vêm da API: data/dados.txt é gerado pelo coleta.py.
# Rodar da pasta raiz:  python main.py

from src.analisador import Analisador

analisador = Analisador("data/dados.txt", "data/champions.json")
analisador.processa_dados()
champions = analisador.le_json()
if champions is None:
  raise SystemExit("Sem dados. Rode primeiro: python coleta.py")
print(analisador)

# Pergunta Difícil: Entre os campeões que jogam em duas rotas, qual tem a maior win rate?
# E, entre suas sinergias, qual é a melhor?

question = input("Pergunta Difícil: Entre os campeões que jogam em duas rotas, qual tem a maior win rate? Y/N para prosseguir: ")
if question.strip().upper() == "Y":
  best_name = ""
  best_wr = 0

  for name, dados in champions.items():
    if len(dados["rotas"]) == 2:
      if dados["win_rate"] > best_wr:
        best_name = name
        best_wr = dados["win_rate"]

  print(f"O campeão com a maior win rate em duas rotas é {best_name} com {best_wr:.2f}%")

  best_sinergia = ""
  best_wr_sinergia = 0

  for sinergia in champions[best_name]["sinergias"]:
    try:
      wr = champions[sinergia]["win_rate"]
    except KeyError:
      print(f"Aviso: '{sinergia}' não está nos dados, sinergia ignorada.")
      continue
    if wr > best_wr_sinergia:
      best_sinergia = sinergia
      best_wr_sinergia = wr

  print(f"A melhor sinergia de {best_name} é {best_sinergia} com {best_wr_sinergia:.2f}% de Win Rate!")
else:
  print("Desnecessário, bro.")

# Pergunta difícil 2, Qual campeão tem o maior pick rate, o menor e qual está na mediana?

question2 = input("Qual campeão tem o maior pick rate, o menor e qual está na mediana? Y/N para prosseguir: ")
if question2.strip().upper() == "Y":
  max_name = ""
  max_pr = 0

  min_name = ""
  min_pr = 100

  for name, dados in champions.items():
    if dados["pick_rate"] > max_pr:
      max_name = name
      max_pr = dados["pick_rate"]

    if dados["pick_rate"] < min_pr:
      min_name = name
      min_pr = dados["pick_rate"]

  pares = []
  for name, dados in champions.items():
    pares.append((dados["pick_rate"], name))
  pares.sort()

  meio = len(pares) // 2
  med_pr, med_name = pares[meio]

  print(f"Maior pick rate: {max_name} com {max_pr:.2f}%")
  print(f"Menor pick rate: {min_name} com {min_pr:.2f}%")
  print(f"O campeão que é a mediana é: {med_name} com {med_pr:.2f}% ")
else:
  print("Já entendi que você não quer ver a resposta :( ")

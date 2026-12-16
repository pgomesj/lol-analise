# Testes automáticos (pytest) das perguntas 1 e 2.
# Rodar da pasta raiz:  python3 -m pytest

import io
import contextlib

from src.analisador import Analisador
from src.perguntas import pergunta1, pergunta2


def carrega():
  # lê o dados.txt real; o redirect só esconde os prints do Analisador
  with contextlib.redirect_stdout(io.StringIO()):
    analisador = Analisador("data/dados.txt", "data/champions.json")
    analisador.le_arquivo()
    return analisador.processa_linhas()


def test_pergunta1_dados_reais():
  r = pergunta1(carrega())
  assert r["campeao"] == "Viktor"
  assert r["win_rate"] == 70.59
  assert r["sinergia"] == "Lulu"


def test_pergunta1_com_pick_minimo_muda_a_resposta():
  # exigindo pick rate >= 8%, o Viktor (6,8%) sai e outro campeão assume
  r = pergunta1(carrega(), pick_minimo=8)
  assert r["campeao"] != "Viktor"


def test_pergunta1_dados_de_exemplo():
  champions = {
    "A": {"win_rate": 60.0, "pick_rate": 5.0, "rotas": ["Top", "Mid"], "counters": [], "sinergias": ["B"]},
    "B": {"win_rate": 55.0, "pick_rate": 5.0, "rotas": ["Mid"], "counters": [], "sinergias": []},
    "C": {"win_rate": 90.0, "pick_rate": 5.0, "rotas": ["Top"], "counters": [], "sinergias": []},
  }
  r = pergunta1(champions)
  assert r["campeao"] == "A"      # C tem win rate maior, mas só joga em uma rota
  assert r["sinergia"] == "B"


def test_pergunta1_sem_ninguem_em_duas_rotas():
  champions = {"A": {"win_rate": 50.0, "pick_rate": 5.0, "rotas": ["Top"], "counters": [], "sinergias": []}}
  assert pergunta1(champions) is None


def test_pergunta2_dados_reais():
  r = pergunta2(carrega())
  assert r["maior"] == ("Ezreal", 21.8)
  assert r["menor"] == ("Nilah", 1.0)
  assert r["mediana"][0] == "Sivir"

# Tudo que conversa com a API da Riot fica AQUI e só aqui.

import time
import requests


def carrega_chave(caminho=".env"):
  # Lê a linha RIOT_API_KEY=... do arquivo .env (que o .gitignore esconde do GitHub)
  try:
    with open(caminho) as arquivo:
      for linha in arquivo:
        linha = linha.strip()
        if linha.startswith("RIOT_API_KEY="):
          return linha.split("=", 1)[1]
  except FileNotFoundError:
    print("Arquivo .env não encontrado. Copie o .env.example, renomeie para .env e coloque sua chave.")
  return None


class RiotAPI:
  def __init__(self, chave, regiao="americas"):
    self.chave = chave
    self.url = f"https://{regiao}.api.riotgames.com"
    self.intervalo = 1.2      # chave de dev: 100 pedidos a cada 120 s -> 1 pedido a cada 1.2 s
    self.ultimo_pedido = 0

  def _get(self, caminho, params=None):
    while True:
      # espera o intervalo mínimo entre pedidos
      espera = self.intervalo - (time.time() - self.ultimo_pedido)
      if espera > 0:
        time.sleep(espera)
      self.ultimo_pedido = time.time()

      resp = requests.get(self.url + caminho, headers={"X-Riot-Token": self.chave},
                          params=params, timeout=10)

      if resp.status_code == 429:   # passou do limite: a Riot diz quanto esperar
        cooldown = int(resp.headers.get("Retry-After", 10))
        print(f"[API] cooldown de {cooldown}s...")
        time.sleep(cooldown)
        continue                    # tenta o mesmo pedido de novo

      resp.raise_for_status()       # 401/403 = chave errada ou expirada (dura 24h)
      return resp.json()

  def busca_puuid(self, nome, tag):
    dados = self._get(f"/riot/account/v1/accounts/by-riot-id/{nome}/{tag}")
    return dados["puuid"]

  def busca_ids_partidas(self, puuid, quantidade=20):
    # queue 420 = ranqueada solo/duo
    return self._get(f"/lol/match/v5/matches/by-puuid/{puuid}/ids",
                     params={"queue": 420, "start": 0, "count": quantidade})

  def busca_partida(self, match_id):
    return self._get(f"/lol/match/v5/matches/{match_id}")

# THREAD 1: busca partidas na API e entrega cada uma na fila.
# Quando a API entra em cooldown, essa thread dorme -- e o processador continua trabalhando.

import json
import os
import requests


def coleta(api, puuids_iniciais, fila_partidas, max_partidas, pasta_raw="data/raw"):
  os.makedirs(pasta_raw, exist_ok=True)
  fila_jogadores = list(puuids_iniciais)
  jogadores_vistos = set(puuids_iniciais)
  partidas_vistas = set()
  total = 0

  try:
    while fila_jogadores and total < max_partidas:
      puuid = fila_jogadores.pop(0)

      for match_id in api.busca_ids_partidas(puuid):
        if total >= max_partidas:
          break
        if match_id in partidas_vistas:
          continue
        partidas_vistas.add(match_id)

        caminho = os.path.join(pasta_raw, f"{match_id}.json")
        if os.path.exists(caminho):          # já baixada antes: não gasta pedido
          with open(caminho) as arquivo:
            partida = json.load(arquivo)
        else:
          partida = api.busca_partida(match_id)
          with open(caminho, "w") as arquivo:
            json.dump(partida, arquivo)

        fila_partidas.put(partida)           # entrega pro processador
        total += 1

        # "bola de neve": os outros 9 jogadores da partida viram novas fontes
        for outro in partida["metadata"]["participants"]:
          if outro not in jogadores_vistos:
            jogadores_vistos.add(outro)
            fila_jogadores.append(outro)

  except requests.exceptions.HTTPError as erro:
    print(f"[coletor] parou por erro na API: {erro}")
    print("Se for 401/403, gere uma chave nova (a de desenvolvimento expira em 24h).")
  finally:
    fila_partidas.put(None)                  # aviso de "acabou" pro processador
    print(f"[coletor] fim: {total} partidas coletadas.")

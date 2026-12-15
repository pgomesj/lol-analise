# Análise de campeões do LoL com a API da Riot

Trabalho final de Computação II (UFRJ), por Pedro e Gabriel.

O programa coleta partidas ranqueadas pela API oficial da Riot e calcula win rate, pick rate,
rotas, sinergias e counters de cada campeão com pandas. A coleta e o processamento rodam
**em paralelo** (duas threads): enquanto a API está em cooldown, os dados que já chegaram
vão sendo processados.

## Como funciona

1. `coleta.py` consome a API de partidas até juntar uma quantidade de partidas e
   gera `data/dados.txt` no mesmo formato dos dados brutos do trabalho inicial.
2. `main.py` é o programa do trabalho inicial: lê o `dados.txt`, monta o dicionário,
   salva o JSON e responde as perguntas.

O `dados.txt` vai para o GitHub, então qualquer pessoa roda o `main.py` sem precisar de chave.

## Estrutura

```
coleta.py            passo 1: API -> data/dados.txt (precisa da chave)
main.py              passo 2: dados.txt -> champions.json -> perguntas
src/riot_api.py      classe RiotAPI: pedidos à API e controle de cooldown
src/coletor.py       thread 1: busca partidas e coloca na fila
src/organizador.py   thread 2: tira da fila e organiza com pandas
src/funcoes.py       funções do trabalho inicial
data/jogadores.txt   jogadores de partida (Nome#TAG, um por linha)
data/dados.txt       dados brutos gerados pela coleta
src/analisador.py    classe Analisador (modelo da Aula 5): lê o dados.txt e monta o dicionário
```

## Como rodar

1. `pip install -r requirements.txt`
2. Copie `.env.example`, renomeie a cópia para `.env` e cole sua chave da Riot
   (https://developer.riotgames.com). **O `.env` nunca vai para o GitHub.**
3. Coloque um ou mais Riot IDs em `data/jogadores.txt`.
4. Na pasta raiz: `python coleta.py` e depois `python main.py`.

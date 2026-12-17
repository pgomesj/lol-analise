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
main.py              passo 2: dados.txt -> champions.json -> perguntas (terminal)
app.py               painel em Streamlit (mesmas perguntas, com gráficos)
src/perguntas.py     perguntas 1 e 2 como funções, usadas pelo painel
tests/               testes automáticos (pytest) das perguntas
docs/                diagrama de classes (código Mermaid: cole em https://mermaid.live)
src/riot_api.py      classe RiotAPI: pedidos à API e controle de cooldown
src/coletor.py       thread 1: busca partidas e coloca na fila
src/organizador.py   thread 2: tira da fila e organiza com pandas
src/funcoes.py       funções do trabalho inicial
data/jogadores.txt   jogadores de partida (Nome#TAG, um por linha)
data/dados.txt       dados brutos gerados pela coleta
src/analisador.py    classe Analisador (modelo da Aula 5): lê o dados.txt e monta o dicionário
```

## Como rodar (sem chave da Riot)

O `data/dados.txt` já está no repositório, então não precisa de chave para ver os resultados.

**macOS / Linux** (terminal, na pasta do projeto):

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py      # painel no navegador
python3 main.py           # versão no terminal (perguntas 1 e 2)
```

**Windows** (PowerShell): troque `python3` por `python` e `source .venv/bin/activate`
por `.venv\Scripts\activate`.

## Painel (Streamlit)

`app.py` é o painel: mostra as respostas das perguntas 1 e 2, gráficos e a tabela de todos
os campeões (com filtro por rota). Ele usa a classe `Analisador` para ler o `dados.txt` e as
funções de `src/perguntas.py` para responder as perguntas.

Painel publicado: https://lolanalysisbygabrielandarth.streamlit.app/
## Como coletar dados novos (precisa de chave)

1. Instale as dependências (passo acima).
2. Copie `.env.example`, renomeie a cópia para `.env` e cole sua chave da Riot
   (https://developer.riotgames.com). **O `.env` nunca vai para o GitHub.**
   A chave de desenvolvimento expira em 24 horas.
3. Coloque um ou mais Riot IDs em `data/jogadores.txt` (`Nome#TAG`, um por linha).
4. Na pasta raiz: `python3 coleta.py` (leva alguns minutos por causa do limite da API)
   e depois `python3 main.py` ou `streamlit run app.py`.

## Testes

```
pip install pytest
python3 -m pytest
```

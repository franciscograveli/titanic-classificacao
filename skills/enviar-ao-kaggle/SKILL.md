---
name: enviar-ao-kaggle
description: Envia um CSV à competição Titanic pelo CLI sem desperdiçar o limite diário, registra no log, consulta a posição e orienta os prints. Use antes de qualquer envio.
---

# Enviar ao Kaggle

CLI: `.venv/bin/kaggle`. A credencial fica em `~/.kaggle/kaggle.json`: **nunca ler nem copiar esse arquivo**.
Limite de 10 envios por dia.

## Antes
1. Ler `submissions/LOG.md`.
2. `./run.sh check`.
3. Ter a acurácia de validação cruzada e uma pergunta clara (solução sem pontuação ou mudança relevante).
4. Não enviar previsões iguais às de um envio anterior, salvo pedido da dupla. Anotar quantas linhas mudam.

## Enviar e consultar
```bash
.venv/bin/kaggle competitions submit -c titanic -f submissions/ARQUIVO.csv -m "o que mudou (CV 0,0000)"
.venv/bin/kaggle competitions submissions -c titanic
.venv/bin/kaggle competitions leaderboard -c titanic --download -p PASTA_TEMPORARIA
```

## Depois
- Manter no repositório todos os CSVs enviados e os prints: eles mostram o processo.
- Registrar no log **todo** envio, inclusive os que pioraram ou falharam.
- O Kaggle só mostra a posição do melhor envio. Para os outros, informar a faixa de posições das equipes com a mesma
  nota no ranking baixado e escrever que é **estimativa**.
- O CLI não gera print: tirar no site, nas abas *Submissions* e *Leaderboard* (botão *Jump to your leaderboard
  position*), e salvar em `relatorio/prints/`.
- A decisão vem da validação cruzada. Não trocar de modelo só porque outro foi melhor no teste.

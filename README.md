# Titanic: Classificação com PCA/LDA e PyCaret

Trabalho Prático III de Aprendizado de Máquina (IF Sudeste MG). Prevê quem sobreviveu no
[Titanic](https://www.kaggle.com/competitions/titanic). Entrega: 04/12/2026.

## Estrutura
| Caminho | Conteúdo |
|---|---|
| `docs/` | Enunciado (PDF e síntese), plano e contexto |
| `data/` | CSVs do Kaggle (fora do git) |
| `notebooks/` | Código entregue: `titanic.ipynb` (EDA, preparação, soluções A, C e D e quadro) e `titanic_pca_lda.ipynb` (solução B: PCA e LDA) |
| `scripts/` | Configuração comum e validador de submissão |
| `submissions/` | CSVs enviados e log |
| `relatorio/` | `relatorio_tecnico.md` e `.html`, prints e `apresentacao.html` (slides: setas para navegar, `f` para tela cheia) |
| `resultados/` | Quadro comparativo gerado pelos notebooks |
| `CLAUDE.md` | Regras para o assistente de código |

## Como rodar
1. Coloque os CSVs da competição do Kaggle em `data/`.
2. `./run.sh build`
3. `./run.sh lab` e abra http://localhost:8888

Outros comandos: `./run.sh exec` (executa do zero: primeiro a solução B, depois o principal, que lê o resultado dela), `./run.sh check` (valida os CSVs) e `./run.sh shell`.

## CLI do Kaggle
1. `python3 -m venv .venv && .venv/bin/pip install -r requirements-kaggle.txt`
2. No Kaggle, em Settings → API, crie a chave legada e salve em `~/.kaggle/kaggle.json` (`chmod 600`). **Nunca no repositório.**

As regras de envio estão no `CLAUDE.md`; o histórico, em `submissions/LOG.md`.

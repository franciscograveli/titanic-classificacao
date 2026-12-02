# Titanic: Classificação com PCA/LDA e PyCaret

Trabalho Prático III de Aprendizado de Máquina (IF Sudeste MG). Prevê quem sobreviveu no
[Titanic](https://www.kaggle.com/competitions/titanic). Entrega: 04/12/2026.

**Dupla:** Francisco Carlos de Assis Santos Junior e Luan Souza Cunha.  
**Repositório:** https://github.com/franciscograveli/titanic-classificacao

## Resultado final
| Solução | Validação cruzada | Kaggle |
|---|---|---|
| A: SVM | 0,8496 | 0,79186 |
| B: PCA + SVM | 0,8496 | 0,79186 |
| **C: seleção + SVM** (melhor) | 0,8506 | 0,79186 |
| D: PyCaret (CatBoost) | 0,8415 | 0,77511 |

Os arquivos `.html` de `relatorio/` precisam ser baixados e abertos no navegador. Material das aulas:
https://github.com/mramgti/ML

## Estrutura
| Caminho | Conteúdo |
|---|---|
| `docs/` | `enunciado.pdf`, `REQUISITOS.md` (o que foi atendido) e `DECISOES.md` (o porquê das escolhas) |
| `data/` | CSVs do Kaggle (fora do git) |
| `notebooks/` | Código entregue: `titanic.ipynb` (EDA, preparação, soluções A, C e D e quadro) e `titanic_pca_lda.ipynb` (solução B: PCA e LDA) |
| `scripts/` | Validador de submissão |
| `skills/` | Procedimentos usados no projeto (skills do Claude Code) |
| `submissions/` | CSVs de todas as versões (a final é de 09 a 12) e o log com o que funcionou e o que falhou |
| `relatorio/` | `relatorio_tecnico.md`, `.html` e `.pdf`, prints e `apresentacao.html` (slides: setas para navegar, `f` para tela cheia) |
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

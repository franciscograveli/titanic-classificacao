# Requisitos × o que foi feito

Fonte oficial: [`enunciado.pdf`](enunciado.pdf). Entrega: **04/12/2026, SIGAA**. Dupla. Vale 3,0 + até 1,5 extra.
Material das aulas: https://github.com/mramgti/ML

Legenda: ✅ atendido · ⚠️ atendido com ressalva · ⬜ pendente. Seções citadas: `titanic.ipynb`.

## Etapas
| Pedido | Situação | Onde |
|---|---|---|
| Análise exploratória | ✅ | seção 1 |
| Eliminação de outliers | ✅ | seção 6: IQR na tarifa, fator 8, no treino (não trouxe ganho) |
| Tratar NaN | ✅ | seção 3 |
| Seleção de variáveis | ✅ | seção 10 |
| Normalizar/padronizar | ✅ | seção 7 |
| Dados categóricos | ✅ | seção 4 |
| Otimização de parâmetros | ✅ | seção 8 e `tune_model` na D |

## Critérios e artefatos
| Item | Situação | Observação |
|---|---|---|
| 1. Submeter e melhorar o ranking | ✅ | histórico em `submissions/LOG.md` |
| 2a. Um modelo sem seleção nem redução | ✅ | SVM, seção 9 |
| 2b. PCA ou LDA, mesmo modelo | ✅ | `titanic_pca_lda.ipynb` |
| 2c. Seleção, mesmo modelo | ✅ | seção 10 |
| 2d. PyCaret e melhor estratégia | ✅ | seções 11 e 12 |
| 3. Quadro com métricas de treino e Kaggle | ✅ | seção 12 e relatório |
| 6a. Código `.ipynb` | ✅ | dois notebooks |
| 6b. CSV submetido | ⚠️ | enviados `09_A` e `12_D`; `10_B` e `11_C` são idênticos ao `09_A`; mais 5 envios de comparação (13 a 17) |
| 6c. Relatório com métricas | ✅ | `.pdf`, `.md` e `.html` |
| 6d. Print da colocação por método | ⚠️ | prints de 01/12: todos os 14 envios com nota e a posição da equipe (1.592, A, B e C); D com posição estimada |
| Entrega no SIGAA | ⬜ | dupla |

## Nota
Percentil `P = (N − r) / (N − 1)`; nota bruta = `3 × P` (`r` = posição, `N` = competidores).
Ponto extra pelo ranking da turma: 1º 1,5; 2º 1,0; 3º 0,5.

## Perguntar ao professor
- Qual ranking vale para a nota (o PDF não diz; o exemplo sugere o geral do Kaggle).
- Se arquivos idênticos (A, B e C) podem usar um único envio e print.

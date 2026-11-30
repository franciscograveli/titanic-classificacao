# Conferência: enunciado × o que foi feito

Fonte: `docs/enunciado.pdf`. Atualizado em 30/11/2026, depois da reorganização.
Legenda: ✅ atendido · ⚠️ atendido com ressalva · ⬜ pendente.

## Etapas
| Pedido | Situação | Onde (`titanic.ipynb`) |
|---|---|---|
| Análise exploratória | ✅ | seção 1 |
| Eliminação de outliers | ✅ | seção 6: IQR na tarifa, fator 8, aplicado no treino (não trouxe ganho) |
| Tratar NaN | ✅ | seção 3 |
| Seleção de variáveis | ✅ | seção 10 |
| Normalizar/padronizar | ✅ | seção 7 |
| Dados categóricos | ✅ | seção 4 |
| Otimização de parâmetros | ✅ | seção 8 (`GridSearchCV`); `tune_model` na D |

## Critérios e artefatos
| Item | Situação | Observação |
|---|---|---|
| 1 e 1a. Submeter e melhorar | ✅ | 9 envios; de 0,77751 para 0,79186 |
| 2a. Um modelo sem seleção nem redução | ✅ | SVM, seção 9 |
| 2b. PCA ou LDA, mesmo modelo | ✅ | `titanic_pca_lda.ipynb` |
| 2c. Seleção, mesmo modelo | ✅ | seção 10 |
| 2d. PyCaret e melhor estratégia | ✅ | seções 11 e 12 |
| 3. Quadro com as métricas e o Kaggle | ✅ | seção 12 e relatório, seção 5 |
| 6a. `.ipynb` | ✅ | dois |
| 6b. CSV submetido | ⚠️ | enviados `09_A` e `12_D`; `10_B` e `11_C` são idênticos ao `09_A` |
| 6c. Relatório | ✅ / ⬜ | `.md` e `.html`; PDF a gerar se o SIGAA pedir |
| 6d. Print da colocação por método | ⚠️ | print das notas (A e D) e da posição da equipe (vale para A, B, C). D com posição estimada. B e C sem envio próprio |
| Entrega no SIGAA até 04/12 | ⬜ | dupla |

## Perguntar ao professor
- Qual ranking vale para a nota.
- Se arquivos idênticos podem usar um único envio e print (A, B e C).

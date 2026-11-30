# Conferência: enunciado × o que foi feito

Fonte: `docs/enunciado.pdf` (mesmo conteúdo do PDF enviado pelo professor). Conferido em 30/11/2026.
Legenda: ✅ atendido · ⚠️ atendido com ressalva (ler) · ⬜ pendente.

## Etapas
| Pedido no PDF | Situação | Onde / observação |
|---|---|---|
| Análise exploratória (EDA) | ✅ | `titanic.ipynb`, seção 1 |
| Técnicas de eliminação de outliers | ⚠️ | Seções 1.4, 2.3 e 3.3: IQR e 2,5 desvios, removendo e limitando. **O modelo final não elimina**, porque piorou a validação (SVM 0,8489 → 0,8191 no IQR). Explicar na defesa |
| Tratar NaN | ✅ | Seção 2.2 |
| Seleção de variáveis | ✅ | Seção 5 (quatro técnicas) |
| Normalizar/padronizar | ✅ | `StandardScaler` (seção 2.5); `zscore` na D |
| Dados categóricos | ✅ | One-hot (seção 2.4) |
| Otimização de parâmetros | ✅ | `GridSearchCV` em A, B e C; `tune_model` na D |
| Competição Titanic | ✅ | |

## Critérios
| Item | Situação | Observação |
|---|---|---|
| 1. Submeter e verificar a pontuação | ✅ | 7 envios em 30/11 |
| 1a. Simulações e soluções distintas para melhorar o ranking | ✅ | Comparações por validação cruzada e as colunas de grupo (0,77751 → 0,79186) |
| 2a. Um modelo, sem seleção nem redução | ✅ | SVM. Os outros modelos servem só para a escolha (seção 3) |
| 2b. PCA ou LDA, mesmo modelo | ✅ | Os dois testados; ficou o PCA. `C` e `gamma` rebuscados na mesma grade |
| 2c. Seleção de features, mesmo modelo | ✅ | Importância da Random Forest só para selecionar; a previsão é do SVM |
| 2d. PyCaret e melhor estratégia | ✅ | Seção 6 e seção 7 (conclusão) |
| 3. Quadro: acurácia, precisão, especificidade, recall, F1 (treino) e Kaggle (teste) | ✅ | Relatório, seção 5; notebook, seção 7 |
| 4. Ponto extra (ranking da sala) | — | Depende dos colegas |
| 5. Nota por percentil | — | Se for o ranking geral: (10.914 − 1.557)/(10.913) × 3 ≈ 2,57 no momento da consulta. Muda com o tempo |

## Artefatos de entrega
| Item | Situação | Observação |
|---|---|---|
| 6a. Código `.ipynb` | ✅ | Dois notebooks: `titanic.ipynb` e `titanic_pca_lda.ipynb` |
| 6b. CSV submetido | ⚠️ | A, B e D enviados (05, 06, 08). **C (07) não foi enviado**: é idêntico ao de A |
| 6c. Relatório técnico com métricas | ✅ / ⬜ | Markdown pronto; PDF a gerar |
| 6d. Print da colocação **para cada método** | ⚠️ | Há print das pontuações de A, B e D e da posição da equipe (B/D). **Falta print próprio da C.** O Kaggle só mostra a posição do melhor envio; a de A (1.784) foi consultada por linha de comando, sem print |
| Entrega no SIGAA até 04/12 | ⬜ | Dupla |

## Decisões pendentes da dupla
1. **C:** enviar o CSV idêntico para ter envio e print próprios (gasta 1 envio, não muda a nota do Kaggle) ou só explicar
   que as previsões são iguais às da A.
2. **Perguntar ao professor:** qual ranking vale; o que ele espera como colocação de cada método; se a comparação de
   outliers basta, já que o modelo final não os elimina.
3. A equipe no Kaggle aparece só com um nome; o relatório identifica a dupla.

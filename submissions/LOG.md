# Log de envios ao Kaggle

Uma linha por envio. Não preencher pontuação ou posição antes de ver no Kaggle.

| Data | Arquivo | Solução | O que mudou | Linhas diferentes do anterior | CV (acurácia) | Kaggle | Posição / total | Conclusão (deu certo ou não) | Print |
|---|---|---|---|---|---|---|---|---|---|
| 30/11 | `2026-11-30_01_A.csv` | A | 1º envio: SVM `C=3`, `gamma=0.01`, todas as variáveis | primeiro envio (21 em relação à regra por sexo) | 0,8340 | 0,77751 | 4.669 / 10.929 | Funcionou pelo CLI. Kaggle 5,6 pontos abaixo da CV | `03_submissions_1.png`, `04_submissions_2.png` |
| 30/11 | `2026-11-30_02_B.csv` | B | LDA (1 componente) + SVM `C=10`, `gamma=0.1` | 5 em relação à A | 0,8274 | 0,77511 | sem posição própria (a equipe segue em 4.669, da A) | Pior que a A por 1 acerto em 418, mesma ordem da CV, diferença pequena | `03_submissions_1.png`, `04_submissions_2.png` |
| 30/11 | `2026-11-30_03_C.csv` | C | RFE com Random Forest (17 colunas) + SVM `C=3`, `gamma=0.01` | 1 em relação à A | 0,8331 | 0,77511 | sem posição própria | Simplificou sem ganho: 1 acerto a menos que a A | `03_submissions_1.png`, `04_submissions_2.png` |
| 30/11 | `2026-11-30_04_D.csv` | D | PyCaret: Gradient Boosting otimizado | 40 em relação à A | 0,8312 | 0,75358 | sem posição própria | Deu errado: pior envio (315 acertos), apesar do treino 0,8934; mais sobreajuste | `03_submissions_1.png`, `04_submissions_2.png` |
| 30/11 | `2026-11-30_05_A.csv` | A (grupo) | Colunas `GrupoViveu`/`GrupoMorreu`; SVM `C=3`, `gamma=0.03` | 15 em relação à 01_A | 0,8489 | 0,78947 | 1.784 / 10.914 | **Deu certo:** +5 acertos sobre a A anterior | `03_submissions_1.png`, `04_submissions_2.png` |
| 30/11 | `2026-11-30_06_B.csv` | B (grupo) | PCA 17 componentes + SVM `C=3`, `gamma=0.03` | 1 em relação à 05_A | 0,8493 | 0,79186 | 1.557 / 10.914 | **Deu certo:** melhor pontuação (331 acertos) | `03_submissions_1.png`, `04_submissions_2.png` |
| 30/11 | `2026-11-30_08_D.csv` | D (grupo) | PyCaret com grupo no pipeline: Ridge | 7 em relação à 05_A | 0,8447 | 0,79186 | 1.557 / 10.914 (empate com a B) | **Deu certo:** de 0,75358 para 0,79186 | `03_submissions_1.png`, `04_submissions_2.png` |
| 30/11 | `2026-11-30_09_A.csv` | A, B e C (reorganizado) | Código reorganizado; padronização só das numéricas; `GrupoBilhete` contado nas 1.309 linhas; remove do treino 16 tarifas extremas; SVM `C=3`, `gamma=0.01` | 3 em relação à 05_A | 0,8496 (C: 0,8506) | 0,79186 | 1.566 / ~10.930 | **Deu certo:** iguala a melhor nota (331 acertos) | `03_submissions_1.png`, `04_submissions_2.png`, `01_melhor_ranking.jpg`, `02_ultimo_ranking.png` |
| 30/11 | `2026-11-30_12_D.csv` | D (reorganizado) | PyCaret com a nova preparação: escolheu CatBoost | 21 em relação à 09_A | 0,8415 | 0,77511 | sem posição própria (estimada 4.683 a 6.815) | **Deu errado:** abaixo do Ridge anterior (0,79186); treino 0,9338 indica sobreajuste | `03_submissions_1.png`, `04_submissions_2.png`, `01_melhor_ranking.jpg`, `02_ultimo_ranking.png` |
| 01/12 | `2026-12-01_13_RegLogistica.csv` | Regressão Logística (comparativo) | C=0,3, mesma preparação da A (comparativo de modelos) | 13 em relação à 09_A | 0,8412 | 0,77033 | sem posição própria (a equipe segue em 1.566) | Abaixo do SVM por 9 acertos (322 em 418), mesma ordem da CV só em parte | `03_submissions_1.png`, `04_submissions_2.png`, `01_melhor_ranking.jpg`, `02_ultimo_ranking.png` |
| 01/12 | `2026-12-01_14_RandomForest.csv` | Random Forest (comparativo) | 300 árvores, profundidade 8, mínimo 3 por folha | 16 em relação à 09_A | 0,8394 | 0,79186 | sem posição própria (a equipe segue em 1.566) | Empatou com o SVM (331 acertos) apesar da CV menor (0,8394 contra 0,8496): dentro do ruído do teste (±0,02, estimado); a decisão segue pela CV | `03_submissions_1.png`, `04_submissions_2.png`, `01_melhor_ranking.jpg`, `02_ultimo_ranking.png` |
| 01/12 | `2026-12-01_15_Arvore.csv` | Árvore de Decisão (comparativo) | profundidade 5, mínimo 5 por folha | 13 em relação à 09_A | 0,8379 | 0,78468 | sem posição própria (a equipe segue em 1.566) | 328 acertos; ficou acima da Regressão Logística apesar da CV menor, diferença de poucos acertos | `03_submissions_1.png`, `04_submissions_2.png`, `01_melhor_ranking.jpg`, `02_ultimo_ranking.png` |
| 01/12 | `2026-12-01_16_KNN.csv` | KNN (comparativo) | 9 vizinhos | 42 em relação à 09_A | 0,8215 | 0,76315 | sem posição própria (a equipe segue em 1.566) | 319 acertos; pior que o SVM por 12 | `03_submissions_1.png`, `04_submissions_2.png`, `01_melhor_ranking.jpg`, `02_ultimo_ranking.png` |
| 01/12 | `2026-12-01_17_NaiveBayes.csv` | Naive Bayes (comparativo) | `var_smoothing=0.01` | 52 em relação à 09_A | 0,8094 | 0,74880 | sem posição própria (a equipe segue em 1.566) | Pior envio do comparativo (313 acertos), também o pior na CV | `03_submissions_1.png`, `04_submissions_2.png`, `01_melhor_ranking.jpg`, `02_ultimo_ranking.png` |

## Observações
- `10_B` e `11_C` **não enviados**: idênticos à `09_A`.
- Prints (01/12): `03_submissions_1.png` e `04_submissions_2.png` listam os 14 envios com a pontuação; `02_ultimo_ranking.png` mostra a equipe em **1.592** com melhor 0,79186 (último envio 0,74880); `01_melhor_ranking.jpg` mostra a posição **1.566** de 30/11 (último envio 0,77511). Os prints antigos (`01_submissions.jpg` a `06_ranking_final.jpg`) foram substituídos pelos novos e continuam no histórico do git (commit `98b2728`). A posição da equipe mudou de 1.566 para 1.592 com o tempo; nas linhas acima, a posição é a da data do envio.
- Total de envios: **14**. Em 30/11 foram **9**; em 01/12 foram mais **5** (13 a 17), só para comparar os outros modelos no relatório. Substitui as contagens anteriores abaixo.
- Pontuações de 01/12 lidas com `kaggle competitions submissions`: Regressão Logística 0,77033; Random Forest 0,79186; Árvore 0,78468; KNN 0,76315; Naive Bayes 0,74880. Acertos em 418: 322, 331, 328, 319 e 313.
- Nenhum dos 5 arquivos de 01/12 repete as previsões de um envio anterior (13 a 52 linhas diferentes da 09_A). Eles não mudam as soluções entregues (09_A, 10_B, 11_C e 12_D).
- Arquivos entregues na versão final: `09_A`, `10_B`, `11_C`, `12_D`. Os de 01 a 08 são histórico.
- Envios usados em 30/11: 4.
- A pontuação corresponde a acertos em 418: A = 325, B = 324, C = 324, D = 315.
- A posição é a do melhor envio da equipe, consultada na tabela pública baixada pelo CLI logo após cada envio. Ela muda com o tempo.
- Em 30/11, 699 equipes tinham 0,77751 (posições 3.971 a 4.669); a nossa era a última desse empate.
- Após o envio da D, a posição da equipe (envio A) era 4.675 / 10.939.
- Print do ranking (`02_ranking.jpg`, 30/11): posição 4.681 / 10.947, melhor envio A.
- `2026-11-30_07_C.csv` **não enviado**: previsões idênticas às da 05_A (importância da Random Forest, 23 colunas, CV 0,8495).
- Total de envios usados em 30/11: 7 (a linha "4" acima se refere ao momento anterior às colunas de grupo).
- Acertos em 418 das versões com grupo: 05_A = 330, 06_B = 331, 08_D = 331.
- A numeração 07 pertence à C; por isso a tabela pula de 06 para 08.

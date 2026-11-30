# Log de envios ao Kaggle

Uma linha por envio. Não preencher pontuação ou posição antes de ver no Kaggle.

| Data | Arquivo | Solução | O que mudou | Linhas diferentes do anterior | CV (acurácia) | Kaggle | Posição / total | Conclusão (deu certo ou não) | Print |
|---|---|---|---|---|---|---|---|---|---|
| 30/11 | `2026-11-30_01_A.csv` | A | 1º envio: SVM `C=3`, `gamma=0.01`, todas as variáveis | primeiro envio (21 em relação à regra por sexo) | 0,8340 | 0,77751 | 4.669 / 10.929 | Funcionou pelo CLI. Kaggle 5,6 pontos abaixo da CV | `01_submissions.jpg` |
| 30/11 | `2026-11-30_02_B.csv` | B | LDA (1 componente) + SVM `C=10`, `gamma=0.1` | 5 em relação à A | 0,8274 | 0,77511 | sem posição própria (a equipe segue em 4.669, da A) | Pior que a A por 1 acerto em 418, mesma ordem da CV, diferença pequena | `01_submissions.jpg` |
| 30/11 | `2026-11-30_03_C.csv` | C | RFE com Random Forest (17 colunas) + SVM `C=3`, `gamma=0.01` | 1 em relação à A | 0,8331 | 0,77511 | sem posição própria | Simplificou sem ganho: 1 acerto a menos que a A | `01_submissions.jpg` |
| 30/11 | `2026-11-30_04_D.csv` | D | PyCaret: Gradient Boosting otimizado | 40 em relação à A | 0,8312 | 0,75358 | sem posição própria | Deu errado: pior envio (315 acertos), apesar do treino 0,8934; mais sobreajuste | `01_submissions.jpg` |
| 30/11 | `2026-11-30_05_A.csv` | A (grupo) | Colunas `GrupoViveu`/`GrupoMorreu`; SVM `C=3`, `gamma=0.03` | 15 em relação à 01_A | 0,8489 | 0,78947 | 1.784 / 10.914 | **Deu certo:** +5 acertos sobre a A anterior | `03_submissions_grupo.jpg` |
| 30/11 | `2026-11-30_06_B.csv` | B (grupo) | PCA 17 componentes + SVM `C=3`, `gamma=0.03` | 1 em relação à 05_A | 0,8493 | 0,79186 | 1.557 / 10.914 | **Deu certo:** melhor pontuação (331 acertos) | `03_submissions_grupo.jpg`, `04_ranking_grupo.jpg` |
| 30/11 | `2026-11-30_08_D.csv` | D (grupo) | PyCaret com grupo no pipeline: Ridge | 7 em relação à 05_A | 0,8447 | 0,79186 | 1.557 / 10.914 (empate com a B) | **Deu certo:** de 0,75358 para 0,79186 | `03_submissions_grupo.jpg` |
| 30/11 | `2026-11-30_09_A.csv` | A, B e C (reorganizado) | Código reorganizado; padronização só das numéricas; `GrupoBilhete` contado nas 1.309 linhas; remove do treino 16 tarifas extremas; SVM `C=3`, `gamma=0.01` | 3 em relação à 05_A | 0,8496 (C: 0,8506) | 0,79186 | 1.566 / ~10.930 | **Deu certo:** iguala a melhor nota (331 acertos) | `05_submissions_final.jpg`, `06_ranking_final.jpg` |
| 30/11 | `2026-11-30_12_D.csv` | D (reorganizado) | PyCaret com a nova preparação: escolheu CatBoost | 21 em relação à 09_A | 0,8415 | 0,77511 | sem posição própria (estimada 4.683 a 6.815) | **Deu errado:** abaixo do Ridge anterior (0,79186); treino 0,9338 indica sobreajuste | `05_submissions_final.jpg` |

## Observações
- `10_B` e `11_C` **não enviados**: idênticos à `09_A`.
- Total de envios usados em 30/11: **9** (substitui as contagens anteriores abaixo).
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

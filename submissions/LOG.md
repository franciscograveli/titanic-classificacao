# Log de envios ao Kaggle

Uma linha por envio. Não preencher pontuação ou posição antes de ver no Kaggle.

| Data | Arquivo | Solução | O que mudou | Linhas diferentes do anterior | CV (acurácia) | Kaggle | Posição / total | Conclusão (deu certo ou não) | Print |
|---|---|---|---|---|---|---|---|---|---|
| 30/11 | `2026-11-30_01_A.csv` | A | 1º envio: SVM `C=3`, `gamma=0.01`, todas as variáveis | primeiro envio (21 em relação à regra por sexo) | 0,8340 | 0,77751 | 4.669 / 10.929 | Funcionou pelo CLI. Kaggle 5,6 pontos abaixo da CV | `01_submissions.jpg` |
| 30/11 | `2026-11-30_02_B.csv` | B | LDA (1 componente) + SVM `C=10`, `gamma=0.1` | 5 em relação à A | 0,8274 | 0,77511 | sem posição própria (a equipe segue em 4.669, da A) | Pior que a A por 1 acerto em 418, mesma ordem da CV, diferença pequena | `01_submissions.jpg` |
| 30/11 | `2026-11-30_03_C.csv` | C | RFE com Random Forest (17 colunas) + SVM `C=3`, `gamma=0.01` | 1 em relação à A | 0,8331 | 0,77511 | sem posição própria | Simplificou sem ganho: 1 acerto a menos que a A | `01_submissions.jpg` |
| 30/11 | `2026-11-30_04_D.csv` | D | PyCaret: Gradient Boosting otimizado | 40 em relação à A | 0,8312 | 0,75358 | sem posição própria | Deu errado: pior envio (315 acertos), apesar do treino 0,8934; mais sobreajuste | `01_submissions.jpg` |

## Observações
- Envios usados em 30/11: 4.
- A pontuação corresponde a acertos em 418: A = 325, B = 324, C = 324, D = 315.
- A posição é a do melhor envio da equipe, consultada na tabela pública baixada pelo CLI logo após cada envio. Ela muda com o tempo.
- Em 30/11, 699 equipes tinham 0,77751 (posições 3.971 a 4.669); a nossa era a última desse empate.
- Após o envio da D, a posição da equipe (envio A) era 4.675 / 10.939.
- Print do ranking (`02_ranking.jpg`, 30/11): posição 4.681 / 10.947, melhor envio A.

# Síntese do enunciado: Trabalho Prático III

Fonte: [`enunciado.pdf`](enunciado.pdf), datado de 23/11/2026.

| | |
|---|---|
| Disciplina | Aprendizado de Máquina (Prof. Maycon Ramos) |
| Entrega | 04/12/2026, SIGAA |
| Grupo | 2 alunos |
| Valor | 3,0 pontos + até 1,5 extra |
| Problema | Classificação, competição [Titanic](https://www.kaggle.com/competitions/titanic) |

## Etapas obrigatórias do pipeline
1. Análise exploratória (EDA)
2. Eliminação de outliers
3. Tratamento de dados ausentes (NaN)
4. Seleção de variáveis
5. Normalização/padronização, se necessário
6. Tratamento de dados categóricos
7. Otimização de parâmetros

Modelos citados: Regressão Logística, K-NN, Naive Bayes, SVM, Decision Tree, Random Forest, "entre outros".

## Quatro soluções (e informar a mais eficiente)
- **a)** Um modelo à escolha, **sem** seleção de features nem redução de dimensionalidade. Obter a acurácia.
- **b)** PCA **ou** LDA, com o **mesmo modelo** de (a).
- **c)** Uma técnica de seleção de features (de aula ou outra), com o **mesmo modelo** de (a).
- **d)** Solução com a biblioteca **PyCaret**. Informar a melhor estratégia.

## Relatório técnico
Quadro comparativo das 4 soluções:
- no **treino**: acurácia, precisão, especificidade, recall, F1-score;
- no **teste**: pontuação do Kaggle de cada modelo;
- **print do Kaggle com a colocação de cada método**.

## Artefatos de entrega
- [ ] Código-fonte `.ipynb`
- [ ] Arquivo(s) `.csv` submetido(s) no Kaggle
- [ ] Relatório técnico com as métricas e os prints

## Pontuação
- Até **10 envios por dia**.
- Percentil `P = (N − r) / (N − 1)`, onde `r` é a posição e `N` o total de competidores. **Nota bruta = 3 × P**.
- Extra pelo ranking **interno da turma**: 1º = 1,5; 2º = 1,0; 3º = 0,5.

A tabela do PDF usa `N = 11.500` como exemplo:

| Posição | Nota | | Posição | Nota |
|---|---|---|---|---|
| 1 | 3,00 | | 4.600 | 1,80 |
| 230 | 2,94 | | 5.750 | 1,50 |
| 460 | 2,88 | | 6.900 | 1,20 |
| 1.150 | 2,70 | | 9.200 | 0,60 |
| 2.300 | 2,40 | | 11.500 | 0,00 |

## Interpretação (não está escrito no PDF; confirmar com o professor)
- O `N` parece ser o ranking geral do Kaggle, pelo tamanho do exemplo.
- O print de exemplo mostra a posição 3.967 com 0,77990. **Se** `N` fosse 11.500, daria nota ≈ 1,97.

# Relatório Técnico: Titanic

Aprendizado de Máquina, IF Sudeste MG, Prof. Maycon Ramos. Trabalho Prático III.

**Dupla:** Francisco Carlos de Assis Santos Junior e Luan Souza Cunha

Código: `titanic_A.ipynb`, `titanic_B.ipynb`, `titanic_C.ipynb` e `titanic_D.ipynb`.

## 1. Problema
Classificação binária da competição [Titanic](https://www.kaggle.com/competitions/titanic): prever se cada passageiro
sobreviveu (`Survived`). São 891 passageiros no treino e 418 no teste. A métrica do Kaggle é a acurácia.

## 2. Análise exploratória
- 342 dos 891 passageiros do treino sobreviveram (38,4%). Responder sempre "não sobreviveu" acerta 61,6%.
- Sexo e classe separam muito:

| Sobrevivência | 1ª classe | 2ª classe | 3ª classe |
|---|---|---|---|
| Mulheres | 97% | 92% | 50% |
| Homens | 37% | 16% | 14% |

| Valores ausentes | `Age` | `Cabin` | `Embarked` | `Fare` |
|---|---|---|---|---|
| Treino | 177 | 687 | 2 | 0 |
| Teste | 86 | 327 | 0 | 1 |

## 3. Preparação dos dados
Nas soluções A, B e C, o que aprende com os dados (medianas, categorias, escala, PCA, LDA e seleção) fica dentro de um
`Pipeline`, ajustado só nas partes de treino da validação. Isso evita **vazamento**.

### 3.1 Variáveis novas
`Titulo` (extraído do nome), `Familia`, `Sozinho`, `GrupoBilhete`, `TarifaPessoa`, `Deck` e `TemCabine`.
Com elas, a Regressão Logística passou de 0,7942 para 0,8265. A Random Forest com parâmetros padrão caiu de 0,8131 para
0,8040: mais variáveis não melhoram qualquer modelo automaticamente.

**Limitação:** `GrupoBilhete` é contado no ajuste só com as linhas de treino e, na previsão, soma as linhas previstas.
A contagem não usa `Survived`.

### 3.2 Dados ausentes
`Age`: mediana do título. `Fare`: mediana da classe. `Embarked`: valor mais frequente. `Cabin`: categoria `Ausente` e
indicador `TemCabine`.

### 3.3 Outliers
Foram analisados os critérios vistos em aula: IQR (1,5) e média ± 2,5 desvios.

| Coluna | Outliers (IQR) | Outliers (2,5 desvios) | Sobrevivência nos outliers (IQR) |
|---|---|---|---|
| `Age` | 11 | 7 | 9% |
| `Fare` | 116 | 22 | 68% |
| `SibSp` | 46 | 30 | 15% |
| `Parch` | 213 | 15 | 51% |

Em `Parch` o IQR é zero. O tratamento foi testado em `Age`, `Fare` e `TarifaPessoa`, removendo linhas **só do treino**:

| Modelo | Nenhum | Limitar (IQR) | Remover (2,5 desvios) | Remover (IQR) |
|---|---|---|---|---|
| SVM | 0,8340 | 0,8321 | 0,8302 | 0,8052 |
| Random Forest | 0,8275 | 0,8276 | 0,8230 | 0,8203 |
| Extra Trees | 0,8282 | 0,8287 | 0,8264 | 0,8224 |

Remover piorou os três modelos. Tarifas altas são valores reais e carregam informação. No SVM, não tratar teve a maior
nota (limitar praticamente empatou), e foi essa a opção usada.

### 3.4 Categóricas e escala
One-hot em `Sex`, `Embarked`, `Titulo` e `Deck`; padronização (`StandardScaler`) nas numéricas, necessária para o SVM.
`PassengerId`, `Name`, `Ticket` e `Cabin` não entram na forma original. O total é de 29 colunas.

## 4. As quatro soluções

### 4.1 Validação
`StratifiedKFold` com 5 partes e semente 42. A busca de parâmetros usa uma rodada; a comparação usa a validação
**repetida** (5 partes × 10), que é menos sensível ao sorteio.

### 4.2 Escolha do modelo
| Modelo | Parâmetros padrão | Depois do `GridSearchCV` |
|---|---|---|
| **SVM** | 0,8269 | **0,8340** |
| Extra Trees | 0,7922 | 0,8282 |
| Random Forest | 0,8040 | 0,8275 |
| Gradient Boosting | 0,8249 | 0,8272 |
| Regressão Logística | 0,8265 | 0,8265 |
| K-NN | 0,8043 | 0,8130 |
| Árvore de Decisão | 0,7623 | 0,8087 |
| Naive Bayes | 0,7673 | não otimizado |

Notas da validação repetida. O SVM ficou na frente por pouco: o desvio é de cerca de 0,025.

### 4.3 Solução A: SVM com todas as variáveis
SVM com kernel RBF, `C=3`, `gamma=0.01`, sem seleção de variáveis nem redução de dimensionalidade.
As previsões no treino e na validação cruzada de uma rodada coincidiram (746 acertos), sinal de pouco sobreajuste.

### 4.4 Solução B: PCA e LDA com o mesmo SVM
`C` e `gamma` foram buscados novamente, na mesma grade, porque a redução muda o formato dos dados.

| Redução | Componentes | `C` / `gamma` | CV repetida |
|---|---|---|---|
| PCA | 14 | 10 / 0,03 | 0,8269 |
| **LDA** | 1 | 10 / 0,1 | **0,8274** |

PCA e LDA empataram na prática; ficou o LDA. No PCA, 10 componentes explicam 95% da variância.

### 4.5 Solução C: seleção de variáveis com o mesmo SVM
O SVM com kernel RBF não informa a importância das colunas, então a Random Forest foi usada só para selecionar.

| Técnica | Colunas | CV repetida |
|---|---|---|
| `SelectKBest` (teste F) | 23 | 0,8293 |
| Importância da Random Forest | 17 | 0,8329 |
| **`RFE`** | 17 | **0,8331** |
| `RFECV` | 7 | 0,8223 |

O `RFE` passou de 29 para 17 colunas (`C=3`, `gamma=0.01`) com nota praticamente igual à da solução A. Saíram
principalmente os decks por letra, outros portos, o título `Raro` e `Sozinho`. A seleção não eliminou toda a redundância:
`TemCabine` e `Deck_Ausente` permaneceram.

### 4.6 Solução D: PyCaret
`setup` com 80% dos dados para comparar e otimizar, imputação, one-hot e padronização do próprio PyCaret;
`compare_models`, `tune_model` nos três melhores, `finalize_model` e `predict_model`.

| Finalista | CV repetida |
|---|---|
| **Gradient Boosting** | **0,8312** |
| CatBoost | 0,8279 |
| K-NN | 0,8092 |

O escolhido usa `learning_rate=0.2`, `max_depth=2`, `n_estimators=140`, `subsample=0.8`, `max_features='sqrt'`,
`min_samples_leaf=3` e `min_samples_split=7`.

**Diferenças em relação a A, B e C:** a idade ausente recebe a mediana geral, a escolha usa 80% dos dados e
`GrupoBilhete` é contado antes da validação (sem usar `Survived`).

## 5. Quadro comparativo
As cinco primeiras métricas são do **treino**, como pede o enunciado. Especificidade = VN / (VN + FP).

| Solução | Acurácia treino | Precisão | Especificidade | Recall | F1 | Acurácia CV (5 × 10) | Kaggle (teste) |
|---|---|---|---|---|---|---|---|
| A: SVM | 0,8373 | 0,8167 | 0,8962 | 0,7427 | 0,7779 | **0,8340** ± 0,025 | **0,77751** |
| B: LDA + SVM | 0,8395 | 0,8262 | 0,9035 | 0,7368 | 0,7790 | 0,8274 ± 0,025 | 0,77511 |
| C: RFE + SVM | 0,8361 | 0,8121 | 0,8925 | 0,7456 | 0,7774 | 0,8331 ± 0,026 | 0,77511 |
| D: PyCaret (Gradient Boosting) | **0,8934** | **0,8687** | **0,9199** | **0,8509** | **0,8597** | 0,8312 ± 0,025 | 0,75358 |

## 6. Colocação no Kaggle
Envios feitos em 30/11/2026. A posição da equipe no Kaggle vale para o **melhor** envio; B, C e D não têm posição
própria. Com a solução A, a equipe estava na posição **4.669 de 10.929** logo após o envio e **4.681 de 10.947** no
momento do print do ranking (a tabela muda com o tempo).

### 6.1 Pontuação das quatro soluções
![Envios das soluções A, B, C e D com as pontuações no Kaggle](prints/01_submissions.jpg)

### 6.2 Posição no ranking (melhor envio: solução A)
![Posição 4681 da equipe no ranking do Kaggle, com 0,77751](prints/02_ranking.jpg)

## 7. Conclusão: melhor estratégia
A melhor estratégia foi a **solução A: SVM com todas as variáveis preparadas**. Ela teve a maior acurácia na validação
repetida (0,8340) e a maior pontuação no Kaggle (0,77751, ou 325 acertos em 418).

- **A, B e C ficaram muito próximas.** No Kaggle, a diferença é de 1 acerto. Não dá para afirmar que reduzir ou
  selecionar variáveis piora o SVM de forma relevante. A solução C é uma alternativa mais simples (17 colunas).
- **A solução D teve as melhores métricas de treino e o pior resultado no teste** (315 acertos). A distância entre
  treino (0,8934) e validação (0,8312) indica mais sobreajuste. Métrica de treino não serve para escolher modelo.
- **Todas ficaram abaixo no Kaggle** em relação à validação cruzada (de 5,3 a 7,8 pontos percentuais). Hipóteses, não
  testadas: estimativa otimista por escolher modelo e parâmetros nos mesmos dados; diferença entre treino e teste em um
  conjunto pequeno; e, no caso de `GrupoBilhete`, a contagem diferente entre ajuste e previsão.

# Relatório Técnico: Titanic

Aprendizado de Máquina, IF Sudeste MG, Prof. Maycon Ramos. Trabalho Prático III.

**Dupla:** Francisco Carlos de Assis Santos Junior e Luan Souza Cunha

Código: `titanic.ipynb` (soluções A, C e D) e `titanic_pca_lda.ipynb` (solução B).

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

- **Quem viajava junto tendia a ter o mesmo destino.** Dos 64 grupos com 2 ou mais mulheres e meninos no mesmo bilhete,
  em 48 todos sobreviveram, em 14 todos morreram e só 2 foram mistos.

## 3. Preparação dos dados
O que aprende com os dados (grupo, medianas, categorias, escala, PCA, LDA e seleção) fica dentro de um `Pipeline`,
ajustado só nas partes de treino da validação. Isso evita **vazamento**. A exceção é a contagem `GrupoBilhete` na
solução D, feita antes da validação e sem usar `Survived`.

### 3.1 Variáveis novas
`Titulo` (extraído do nome), `Familia`, `Sozinho`, `GrupoBilhete`, `TarifaPessoa`, `Deck` e `TemCabine`.
Com elas, a Regressão Logística passou de 0,7942 para 0,8265. A Random Forest com parâmetros padrão caiu de 0,8131 para
0,8040: mais variáveis não melhoram qualquer modelo automaticamente.

**Limitação:** `GrupoBilhete` é contado no ajuste só com as linhas de treino e, na previsão, soma as linhas previstas.

### 3.2 Colunas de grupo
Grupo: mesmo bilhete, ou mesmo sobrenome, classe e tarifa. Para cada passageiro, consideram-se as **outras** mulheres e
os outros meninos (título *Master*) do grupo:
- `GrupoViveu`: há pelo menos um e mais da metade sobreviveu;
- `GrupoMorreu`: há pelo menos um e nenhum sobreviveu.

Como usam `Survived`: o passageiro **nunca** usa o próprio resultado; na validação cruzada, só entram resultados do
treino daquela parte; no teste, só do `train.csv`. Nenhuma lista externa de sobreviventes foi usada.

**Por que adotar.** Os erros se concentravam nas mulheres da 3ª classe. Com as colunas, o SVM (mesmos parâmetros) subiu
de **0,8340 para 0,8508**, melhor em 46 das 50 partes e pior em 1. A Regressão Logística subiu de 0,8265 para 0,8392.
Como várias estratégias foram testadas antes da escolha, o ganho medido pode estar otimista.

### 3.3 Dados ausentes
`Age`: mediana do título. `Fare`: mediana da classe. `Embarked`: valor mais frequente. `Cabin`: categoria `Ausente` e
indicador `TemCabine`.

### 3.4 Outliers
Foram implementados os critérios vistos em aula: IQR (1,5) e média ± 2,5 desvios.

| Coluna | Outliers (IQR) | Outliers (2,5 desvios) | Sobrevivência nos outliers (IQR) |
|---|---|---|---|
| `Age` | 11 | 7 | 9% |
| `Fare` | 116 | 22 | 68% |
| `SibSp` | 46 | 30 | 15% |
| `Parch` | 213 | 15 | 51% |

Em `Parch` o IQR é zero. A eliminação foi aplicada em `Age`, `Fare` e `TarifaPessoa`, removendo linhas **só do treino**:

| Modelo | Nenhum | Limitar (IQR) | Remover (2,5 desvios) | Remover (IQR) |
|---|---|---|---|---|
| SVM | 0,8489 | 0,8456 | 0,8421 | 0,8191 |
| Random Forest | 0,8441 | 0,8439 | 0,8396 | 0,8370 |
| Extra Trees | 0,8461 | 0,8465 | 0,8435 | 0,8434 |

No SVM, **eliminar outliers piorou o resultado**: tarifas altas são valores reais e carregam informação. Por isso o
modelo final não os elimina. A decisão vem desta comparação.

### 3.5 Categóricas e escala
One-hot em `Sex`, `Embarked`, `Titulo` e `Deck`; padronização (`StandardScaler`) nas numéricas, necessária para o SVM.
`PassengerId`, `Name`, `Ticket` e `Cabin` não entram na forma original. O total é de 31 colunas.

## 4. As quatro soluções

### 4.1 Validação
`StratifiedKFold` com 5 partes e semente 42. A busca de parâmetros usa uma rodada; a comparação usa a validação
**repetida** (5 partes × 10), que é menos sensível ao sorteio.

### 4.2 Escolha do modelo e otimização de parâmetros
| Modelo | Parâmetros padrão | Depois do `GridSearchCV` |
|---|---|---|
| **SVM** | 0,8442 | **0,8489** |
| Extra Trees | 0,8105 | 0,8461 |
| Random Forest | 0,8135 | 0,8441 |
| Gradient Boosting | 0,8402 | 0,8407 |
| Regressão Logística | 0,8392 | 0,8387 |
| Árvore de Decisão | 0,7749 | 0,8331 |
| K-NN | 0,8186 | 0,8321 |
| Naive Bayes | 0,6387 | não otimizado |

Notas da validação repetida. O SVM ficou na frente por pouco (o desvio é de cerca de 0,025). Nenhuma rede neural foi
usada.

### 4.3 Solução A: SVM com todas as variáveis
SVM com kernel RBF, `C=3`, `gamma=0.03`, sem seleção de variáveis nem redução de dimensionalidade.
A busca escolheu `gamma=0.03`; com `gamma=0.01` a validação repetida deu 0,8508, um empate na prática. Foi mantido o
procedimento definido antes (parâmetros pela busca).

### 4.4 Solução B: PCA e LDA com o mesmo SVM
`C` e `gamma` foram buscados novamente, na mesma grade, porque a redução muda o formato dos dados.

| Redução | Componentes | `C` / `gamma` | CV repetida |
|---|---|---|---|
| **PCA** | 17 | 3 / 0,03 | **0,8493** |
| LDA | 1 | 1 / 0,10 | 0,8443 |

Ficou o PCA. 12 componentes explicam 95% da variância, mas a busca preferiu 17.

### 4.5 Solução C: seleção de variáveis com o mesmo SVM
O SVM com kernel RBF não informa a importância das colunas, então a Random Forest foi usada só para selecionar.

| Técnica | Colunas | CV repetida |
|---|---|---|
| **Importância da Random Forest** | 23 | **0,8495** |
| `SelectKBest` (teste F) | 26 | 0,8493 |
| `RFECV` | 9 | 0,8466 |
| `RFE` | 17 | 0,8448 |

De 31 para 23 colunas com a mesma qualidade (`C=3`, `gamma=0.03`). Saíram 8, a maioria decks por letra e `Embarked_Q`.
`GrupoViveu` e `GrupoMorreu` foram mantidas nas 5 partes. A seleção não eliminou toda a redundância (`TemCabine` e
`Deck_Ausente` ficaram). No teste, as 418 previsões da C são **idênticas** às da A.

### 4.6 Solução D: PyCaret
`setup` com 80% dos dados para comparar e otimizar, imputação, one-hot e padronização do próprio PyCaret;
`compare_models`, `tune_model` nos três melhores (`choose_better`), `finalize_model` e `predict_model`.
As colunas de grupo entram como primeira etapa do pipeline (`custom_pipeline`). Conferência: a validação interna do
PyCaret e uma refeita com scikit-learn deram o mesmo valor (0,8259).

| Finalista | CV repetida |
|---|---|
| **Ridge Classifier** (`alpha=1.0`) | **0,8447** |
| CatBoost | 0,8407 |
| K-NN | 0,8247 |

**Diferenças em relação a A, B e C:** a idade ausente recebe a mediana geral, a escolha usa 80% dos dados e
`GrupoBilhete` é contado antes da validação (sem usar `Survived`).

## 5. Quadro comparativo
As cinco primeiras métricas são do **treino**, como pede o enunciado. Especificidade = VN / (VN + FP).

| Solução | Acurácia treino | Precisão | Especificidade | Recall | F1 | Acurácia CV (5 × 10) | Kaggle (teste) |
|---|---|---|---|---|---|---|---|
| A: SVM | 0,8620 | 0,8521 | 0,9162 | 0,7749 | 0,8116 | 0,8489 ± 0,024 | 0,78947 |
| B: PCA + SVM | 0,8608 | 0,8516 | 0,9162 | 0,7719 | 0,8098 | 0,8493 ± 0,023 | **0,79186** |
| C: seleção + SVM | 0,8597 | 0,8511 | 0,9162 | 0,7690 | 0,8080 | 0,8495 ± 0,025 | 0,78947 (1) |
| D: PyCaret (Ridge) | 0,8563 | 0,8429 | 0,9107 | 0,7690 | 0,8043 | 0,8447 ± 0,026 | **0,79186** |

(1) O CSV da C tem previsões idênticas às da A, por isso a pontuação é a mesma. Ele não foi enviado separadamente.

Nas métricas de treino, as colunas de grupo usam o resultado dos colegas de grupo (nunca o do próprio passageiro). A
comparação entre soluções usa a validação cruzada.

### 5.1 Antes e depois das colunas de grupo
| Solução | CV antes → depois | Kaggle antes → depois | Estratégia antes → depois |
|---|---|---|---|
| A | 0,8340 → 0,8489 | 0,77751 → 0,78947 | SVM `gamma=0.01` → `gamma=0.03` |
| B | 0,8274 → 0,8493 | 0,77511 → 0,79186 | LDA → PCA |
| C | 0,8331 → 0,8495 | 0,77511 → 0,78947 | `RFE` → importância da Random Forest |
| D | 0,8312 → 0,8447 | 0,75358 → 0,79186 | Gradient Boosting → Ridge |

## 6. Colocação no Kaggle
Envios feitos em 30/11/2026. A posição no ranking é da **equipe** e vale para o melhor envio. A tabela mostra a posição
consultada pela linha de comando do Kaggle logo depois de cada envio.

| Solução | Pontuação | Posição logo após o envio |
|---|---|---|
| A | 0,78947 | 1.784 de 10.914 (era o melhor envio da equipe) |
| B | 0,79186 | 1.557 de 10.914 (passou a ser o melhor) |
| C | 0,78947 | sem envio próprio (previsões iguais às da A) |
| D | 0,79186 | 1.557 de 10.914 (empatou com a B; a posição não muda) |

### 6.1 Print das pontuações
![Envios no Kaggle com a pontuação de cada um; 05_A, 06_B e 08_D são os finais](prints/03_submissions_grupo.jpg)

### 6.2 Print da posição no ranking
![Posição 1557 da equipe no ranking do Kaggle, com 0,79186](prints/04_ranking_grupo.jpg)

### 6.3 Histórico: antes das colunas de grupo
![Envios 01 a 04](prints/01_submissions.jpg)
![Posição 4681 antes das colunas de grupo](prints/02_ranking.jpg)

## 7. Conclusão: melhor estratégia
A melhor estratégia foi a **solução B: PCA (17 componentes) + SVM**, com as colunas de grupo: **0,79186** no Kaggle
(331 acertos em 418), posição **1.557 de 10.914**.

- **As quatro soluções ficaram muito próximas.** B e D empataram no Kaggle; A e C ficaram a 1 acerto. Na validação
  cruzada, B está empatada com A e C, e a D fica pouco abaixo. A escolha da B usa a pontuação do teste como desempate;
  não dá para afirmar que PCA é superior em geral.
- **O maior ganho veio de criar informação**, e não de trocar de modelo, reduzir ou selecionar variáveis: a solução A
  ganhou 5 acertos com as colunas de grupo.
- **Métrica de treino não escolhe modelo:** na primeira versão, a D teve a maior acurácia de treino (0,8934) e o pior
  resultado no teste (0,75358).
- **O Kaggle continua abaixo da validação** (cerca de 5 a 6 pontos). Hipóteses, não testadas: estimativa otimista por
  escolher modelos e estratégias nos mesmos dados e diferença entre treino e teste em um conjunto pequeno.

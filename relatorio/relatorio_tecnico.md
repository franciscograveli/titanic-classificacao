# Relatório Técnico - Titanic

**Disciplina:** Aprendizado de Máquina - IF Sudeste MG (Prof. Maycon Ramos)
**Trabalho Prático III**
**Dupla:** Francisco Carlos de Assis Santos Junior e Luan Souza Cunha
**Competição:** [Titanic - Machine Learning from Disaster (Kaggle)](https://www.kaggle.com/competitions/titanic)

## 1. O problema

A tarefa é prever, para cada passageiro do teste, se ele sobreviveu ao naufrágio do Titanic (coluna `Survived`,
1 = sobreviveu). É um problema de **classificação binária**, e a nota do Kaggle é a **acurácia**.

Os dados são:
- `train.csv`: 891 passageiros, com a resposta.
- `test.csv`: 418 passageiros, sem a resposta.

No treino, 38,4% sobreviveram. Quem responde sempre "não sobreviveu" acerta 61,6%.

## 2. O que fizemos nos dados

Juntamos treino e teste numa tabela só, para aplicar **o mesmo tratamento** nos dois. O que precisa aprender com muitos
dados (mediana da idade, colunas de grupo, padronização, PCA e seleção) fica num `Pipeline`, que aprende só com o treino
de cada parte da validação cruzada.

### 2.1 Análise exploratória (EDA)
- **Sexo** é o que mais separa: sobreviveram 74% das mulheres e 19% dos homens.
- A **classe** também pesa: 63% na 1ª, 47% na 2ª e 24% na 3ª.
- **Crianças** até 12 anos sobreviveram mais (58%).
- Faltam valores em `Age`, `Cabin` e `Embarked` (treino) e em `Age`, `Cabin` e `Fare` (teste).
- Quem viajava junto quase sempre teve o mesmo destino (seção 2.6).

### 2.2 Variáveis novas
- `Titulo`: vem do nome (Mr, Mrs, Miss, Master ou Raro).
- `Familia` = `SibSp + Parch + 1`, e `Sozinho`.
- `GrupoBilhete`: quantas pessoas têm o mesmo bilhete (contado nas 1.309 linhas, sem usar a resposta).
- `TarifaPessoa` = `Fare / GrupoBilhete`, porque a tarifa é do bilhete inteiro.
- `Deck` (1ª letra de `Cabin`) e `TemCabine`.

### 2.3 Valores ausentes (NaN)
| Coluna | Como preenchemos | Por quê |
|---|---|---|
| `Age` | mediana do título, aprendida no treino | um *Master* é criança |
| `Fare` | mediana da classe no treino | o preço depende da classe |
| `Embarked` | porto mais frequente no treino | são só 2 casos |
| `Cabin` | deck `Ausente` e `TemCabine` | falta em cerca de 77% do treino |

### 2.4 Variáveis categóricas
`Sex`, `Embarked`, `Titulo` e `Deck` viraram colunas 0/1 (*one-hot encoding*). No total, o modelo recebe 31 colunas.

### 2.5 Outliers
Usamos o **IQR** na tarifa: é outlier quem paga mais que `Q3 + fator × IQR`. Só tiramos do **treino**.

| Fator | Passageiros fora | Acurácia do SVM (validação cruzada) |
|---|---|---|
| sem remover | 0 | 0,8516 |
| 1,5 | 116 (13,0%) | 0,8409 |
| 3 | 53 (5,9%) | 0,8475 |
| 5 | 31 (3,5%) | 0,8479 |
| **8** | **16 (1,8%)** | **0,8496** |

**Nenhum fator melhorou o modelo.** Aplicamos o fator 8, que tira só os casos extremos (tarifa acima de 215,7). A
diferença para não remover é pequena perto da variação entre as partes (cerca de 0,025). Fatores menores tiram
passageiros que apenas pagaram caro, e entre os 116 do fator 1,5, 68% sobreviveram.

### 2.6 Colunas de grupo
Dos 64 grupos de mulheres e meninos no mesmo bilhete, em 48 todos sobreviveram, em 14 todos morreram e só 2 foram
mistos. Por isso criamos, olhando as **outras** mulheres e meninos do grupo (mesmo bilhete, ou mesmo sobrenome, classe
e tarifa):
- `GrupoViveu`: mais da metade deles sobreviveu;
- `GrupoMorreu`: nenhum deles sobreviveu.

Como usam a resposta, tomamos cuidado com o **vazamento**: o passageiro nunca usa o próprio resultado; na validação, só
entra o treino de cada parte; no teste, só o `train.csv`. Não usamos nenhuma lista externa de sobreviventes.

Com o SVM, a validação subiu de **0,8301 para 0,8496**.

### 2.7 Padronização
Usamos o `StandardScaler` nas colunas numéricas. Ele importa para SVM, KNN e Regressão Logística.

## 3. Os modelos e a otimização de parâmetros

Para cada modelo usamos o `GridSearchCV` com validação cruzada de 5 partes. Depois medimos o melhor de cada um na
validação repetida (5 partes, 10 vezes).

| Modelo | Melhores parâmetros | Acurácia (validação cruzada) |
|---|---|---|
| **SVM** | C = 3, gamma = 0,01 | **0,8496** |
| Regressão Logística | C = 0,3 | 0,8412 |
| Random Forest | 300 árvores, profundidade 8, mínimo 3 por folha | 0,8394 |
| Árvore de Decisão | profundidade 5, mínimo 5 por folha | 0,8379 |
| KNN | 9 vizinhos | 0,8215 |
| Naive Bayes | var_smoothing = 0,01 | 0,8094 |

Escolhemos o **SVM** para as soluções A, B e C. A vantagem é pequena. Não usamos redes neurais.

## 4. As quatro soluções

### 4.1 Solução A: SVM sem seleção nem redução
O SVM procura a fronteira que separa as classes com a maior margem; com o kernel RBF, a fronteira pode ser curva. Usamos
as 31 colunas, com `C=3` e `gamma=0.01`. Validação cruzada: **0,8496**.

### 4.2 Solução B: PCA ou LDA com o mesmo SVM
| Redução | Componentes | C / gamma | Validação cruzada |
|---|---|---|---|
| **PCA** | 20 | 3 / 0,01 | **0,8496** |
| LDA | 1 | 10 / 0,03 | 0,8421 |

Ficou o PCA. Ele não usa a resposta e guarda a maior variância; 12 componentes já explicam 95%, mas a busca preferiu 20.
O LDA usa a resposta e, com 2 classes, só consegue criar 1 componente.

### 4.3 Solução C: seleção de variáveis com o mesmo SVM
Uma Random Forest mede a **importância** de cada coluna, e ficam as mais importantes. Quem prevê é o SVM. Testamos de 8 a
26 colunas: com **20** a validação foi a maior (**0,8506**). Saíram `Sozinho`, `Embarked_C`, `Embarked_Q`,
`Titulo_Raro` e os decks A, B, C, D, F, G e T.

### 4.4 Solução D: PyCaret
O PyCaret fez o pré-processamento, comparou os algoritmos (`compare_models`) e otimizou os 3 melhores (`tune_model`).
As colunas de grupo entraram como primeira etapa do pipeline dele.

| Finalista | Validação cruzada |
|---|---|
| **CatBoost** | **0,8415** |
| Gradient Boosting | 0,8353 |
| KNN | 0,8249 |

O CatBoost treina árvores em sequência, e cada uma corrige os erros das anteriores. Diferenças em relação a A, B e C: a
idade ausente recebe a mediana geral, a escolha usa 80% do treino e não há remoção de outliers.

## 5. Resultados

As cinco primeiras métricas são do **treino**. A pontuação do Kaggle é a do **teste**.

| Solução | Acurácia (treino) | Precisão | Especificidade | Recall | F1 | Validação cruzada | Kaggle |
|---|---|---|---|---|---|---|---|
| A: SVM | 0,8541 | 0,8533 | 0,9199 | 0,7485 | 0,7975 | 0,8496 | **0,79186** |
| B: PCA + SVM | 0,8541 | 0,8533 | 0,9199 | 0,7485 | 0,7975 | 0,8496 | **0,79186** |
| C: seleção + SVM | 0,8575 | 0,8548 | 0,9199 | 0,7573 | 0,8031 | **0,8506** | **0,79186** |
| D: PyCaret (CatBoost) | 0,9338 | 0,9408 | 0,9654 | 0,8830 | 0,9111 | 0,8415 | 0,77511 |

**A, B e C fizeram exatamente as mesmas 418 previsões no teste** (os três arquivos `.csv` são iguais). Por isso a
pontuação é a mesma. Enviamos o arquivo uma vez, com o nome da solução A.

### 5.1 Colocação no ranking do Kaggle
O Kaggle só mostra a posição da melhor pontuação da equipe. Consulta em 30/11/2026, com cerca de 10.930 equipes.

| Solução | Kaggle | Posição |
|---|---|---|
| A, B e C | 0,79186 | **1.566** (oficial, no print) |
| D | 0,77511 | entre 4.683 e 6.815 (estimada: faixa das equipes com essa pontuação no ranking baixado) |

### 5.2 Prints do Kaggle
Pontuações: `09_A` (vale também para B e C) e `12_D`.

![Pontuações dos envios](prints/05_submissions_final.jpg)

Posição da equipe.

![Posição no ranking](prints/06_ranking_final.jpg)

## 6. O que os dados mostram: quem teve mais chance de sobreviver

Estes números são do treino e mostram **associação**, não causa.

| Grupo | Sobreviveram |
|---|---|
| Mulheres / homens | 74% / 19% |
| 1ª / 2ª / 3ª classe | 63% / 47% / 24% |
| Mulheres na 1ª / 3ª classe | 97% / 50% |
| Homens na 1ª / 3ª classe | 37% / 14% |
| Título Mrs / Miss / Master / Mr | 79% / 70% / 58% / 16% |
| Idade: até 12 / 18 a 30 / mais de 50 | 58% / 36% / 34% |
| Família a bordo: sozinho / 2 a 4 / 5 ou mais | 30% / 55% a 72% / 0% a 33% |
| Com / sem cabine anotada | 67% / 30% |
| Embarque em Cherbourg / Queenstown / Southampton | 55% / 39% / 34% |
| Tarifa: 25% mais baratas / 25% mais caras | 20% / 58% |

- **Quem mais sobreviveu:** mulheres, principalmente da 1ª e da 2ª classe.
- **Quem menos sobreviveu:** homens adultos (título Mr), principalmente da 2ª e da 3ª classe.
- **Cabine, tarifa e porto** andam junto com outras características, como a classe. Não testamos separar esses efeitos.
- As famílias com 5 ou mais pessoas são poucas, então essas taxas variam muito.

## 7. O que a gente concluiu

- **Melhor estratégia: a solução C** (seleção de variáveis + SVM). Ela tem a mesma pontuação de A e B no Kaggle usando 20
  colunas em vez de 31, e a maior validação cruzada. Na acurácia é um **empate** (0,8506 contra 0,8496); o que decide é
  ser mais simples.
- **Reduzir ou selecionar variáveis não mudou o resultado no teste:** A, B e C previram o mesmo.
- **A solução D decorou parte do treino:** 93% no treino, 0,8415 na validação e 0,77511 no Kaggle. A acurácia de treino
  sozinha engana.
- **Criar informação ajudou:** as colunas de grupo levaram a validação de 0,8301 para 0,8496. Como pensamos nelas
  olhando o treino, esse ganho pode ser um pouco otimista.
- **Remover outliers não ajudou** neste problema; removemos só os extremos.
- **O que tentamos antes:** a primeira versão, sem as colunas de grupo, fez de 0,75358 a 0,77751 no Kaggle. Uma versão
  intermediária, com outra preparação, teve a D (Ridge) com 0,79186. Mantivemos a D que o código atual escolhe pela
  validação, e não pela nota do teste.
- **Limite:** o Kaggle ficou cerca de 6 pontos abaixo da validação, e cada acerto no teste vale 0,0024.

## 8. Arquivos entregues
- `titanic.ipynb`: EDA, preparação, soluções A, C e D e quadro comparativo.
- `titanic_pca_lda.ipynb`: solução B (PCA e LDA).
- `submissions/`: `2026-11-30_09_A.csv`, `10_B`, `11_C` (iguais) e `12_D`.
- `resultados/quadro_comparativo.csv`: o quadro comparativo.
- Prints do Kaggle (seção 5.2).

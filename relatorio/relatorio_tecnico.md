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

`Embarked` e `Fare` usam o treino inteiro, fora do pipeline. Na prática não muda a validação: no treino faltam só 2 portos, e a única
tarifa ausente está no teste. A tarifa **0** não é tratada como ausente (veja a seção 6.2).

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
diferença para não remover é pequena perto da variação entre as partes (cerca de 0,02). Fatores menores tiram
passageiros que apenas pagaram caro, e entre os 116 do fator 1,5, 68% sobreviveram.

**Limite do critério:** a tarifa é o valor do **bilhete todo** (na 1ª classe, a mediana vai de 27,7 com 1 pessoa a 150,2 com 4). Os 16
removidos são da 1ª classe e dividem só 6 bilhetes; por pessoa, a tarifa deles (mediana 45,5) não é tão extrema. Por isso criamos
`TarifaPessoa`.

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

**Por que a B deu o mesmo resultado da A?** Explicação provável: com 20 componentes o PCA guarda mais de 99% da variância e só gira
os eixos dos dados. O SVM com kernel RBF decide pela distância entre passageiros, que a rotação quase não muda, então as 418
previsões do teste coincidem. Não testamos isso separadamente; o que sabemos é que os resultados são iguais.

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

### 5.1 Quadro das quatro soluções
As cinco primeiras métricas são do **treino**. A pontuação do Kaggle é a do **teste**.

| Solução | Acurácia (treino) | Precisão | Especificidade | Recall | F1 | Validação cruzada | Kaggle |
|---|---|---|---|---|---|---|---|
| A: SVM | 0,8541 | 0,8533 | 0,9199 | 0,7485 | 0,7975 | 0,8496 | **0,79186** |
| B: PCA + SVM | 0,8541 | 0,8533 | 0,9199 | 0,7485 | 0,7975 | 0,8496 | **0,79186** |
| C: seleção + SVM | 0,8575 | 0,8548 | 0,9199 | 0,7573 | 0,8031 | **0,8506** | **0,79186** |
| D: PyCaret (CatBoost) | 0,9338 | 0,9408 | 0,9654 | 0,8830 | 0,9111 | 0,8415 | 0,77511 |

**A, B e C fizeram exatamente as mesmas 418 previsões no teste** (os três arquivos `.csv` são iguais). Por isso a
pontuação é a mesma. Enviamos o arquivo uma vez, com o nome da solução A.

### 5.2 Comparativo de todos os modelos testados

Além das quatro soluções, comparamos os seis modelos da seção 3 (cada um com os melhores parâmetros) e o CatBoost da D. Os cinco que não são solução (Regressão Logística, Random Forest, Árvore, KNN e Naive Bayes) foram enviados ao Kaggle em 01/12, só para comparar; a escolha continua vindo da validação cruzada. Cada um foi treinado com o treino inteiro, com a mesma preparação. A coluna **treino − validação** mostra o quanto o modelo decorou o treino. O CatBoost usa o pré-processamento do PyCaret (seção 4.4), por isso não é idêntico ao pipeline dos outros.

| Modelo | Acurácia (treino) | Precisão | Especificidade | Recall | F1 | Validação cruzada | Treino − validação | Kaggle |
|---|---|---|---|---|---|---|---|---|
| **SVM (A, B e C)** | 0,8541 | 0,8533 | 0,9199 | 0,7485 | 0,7975 | **0,8496** | 0,0045 | **0,79186** |
| CatBoost (D) | 0,9338 | 0,9408 | 0,9654 | 0,8830 | 0,9111 | 0,8415 | 0,0923 | 0,77511 |
| Regressão Logística | 0,8552 | 0,8277 | 0,8980 | 0,7865 | 0,8066 | 0,8412 | 0,0140 | 0,77033 |
| Random Forest | 0,8889 | 0,8907 | 0,9381 | 0,8099 | 0,8484 | 0,8394 | 0,0495 | 0,79186 |
| Árvore de Decisão | 0,8709 | 0,8721 | 0,9290 | 0,7778 | 0,8223 | 0,8379 | 0,0330 | 0,78468 |
| KNN | 0,8563 | 0,8147 | 0,8852 | 0,8099 | 0,8123 | 0,8215 | 0,0348 | 0,76315 |
| Naive Bayes | 0,8193 | 0,7257 | 0,7996 | 0,8509 | 0,7833 | 0,8094 | 0,0099 | 0,74880 |

**Como ler as métricas** (a classe positiva é "sobreviveu"): a **precisão** diz, entre os que o modelo previu como sobreviventes, quantos de fato sobreviveram; o **recall**, entre os que sobreviveram, quantos o modelo encontrou; a **especificidade**, entre os que morreram, quantos o modelo acertou; o **F1** é a média harmônica de precisão e recall.

### 5.3 O que a comparação mostra

- **O SVM foi o melhor na validação (0,8496) e quase não decorou o treino** (0,8541, diferença de 0,0045). Por isso ficou como modelo de A, B e C.
- **A Regressão Logística (0,8412)** ficou perto e tem recall maior (0,7865 contra 0,7485): encontra mais sobreviventes, mas erra mais quando diz que alguém sobreviveu (precisão 0,8277 contra 0,8533).
- **Random Forest, Árvore de Decisão e KNN decoram o treino:** a Random Forest acerta 88,9% no treino e 83,9% na validação (diferença de 0,049); a Árvore e o KNN, 0,033 e 0,035. O KNN também foi o pior dos três na validação (0,8215).
- **O Naive Bayes foi o pior (0,8094).** Tem o maior recall (0,8509), mas a menor precisão (0,7257) e a menor especificidade (0,7996): marca gente demais como sobrevivente. Uma explicação provável é que ele supõe colunas independentes, e aqui elas andam juntas (sexo, título e classe). Não testamos isso separadamente.
- **O CatBoost (D) é o que mais decora:** 93,4% no treino e 84,2% na validação (diferença de 0,092), e fez 0,77511 no Kaggle, abaixo do SVM (0,79186).
- **A acurácia de treino sozinha engana:** a Regressão Logística (0,8552) acerta mais no treino que o SVM (0,8541), mas vai pior na validação; o CatBoost é o melhor no treino e o pior no Kaggle entre A, B, C e D.
- **No Kaggle, SVM e Random Forest empataram (0,79186; 331 acertos).** Depois vêm a Árvore (0,78468), o CatBoost (0,77511), a Regressão Logística (0,77033), o KNN (0,76315) e o Naive Bayes (0,74880). O Naive Bayes foi o pior na validação e no Kaggle. A Random Forest empatar com o SVM, mesmo com validação menor (0,8394 contra 0,8496), cabe na variação do teste (cerca de ±0,02, estimada); por isso a escolha continua sendo da validação cruzada.

### 5.4 Treino, validação e Kaggle

| Solução | Treino | Validação cruzada | Kaggle | Treino − validação | Validação − Kaggle |
|---|---|---|---|---|---|
| A: SVM | 0,8541 | 0,8496 | 0,79186 | 0,0045 | 0,0577 |
| B: PCA + SVM | 0,8541 | 0,8496 | 0,79186 | 0,0045 | 0,0577 |
| C: seleção + SVM | 0,8575 | 0,8506 | 0,79186 | 0,0069 | 0,0587 |
| D: PyCaret (CatBoost) | 0,9338 | 0,8415 | 0,77511 | 0,0923 | 0,0664 |

O teste tem 418 passageiros, então **cada acerto vale 0,0024**: A, B e C acertaram 331 e a D, 324. Pela fórmula da proporção, a pontuação de um teste desse tamanho varia cerca de ±0,02 só por sorte (é uma estimativa, não foi medida). Por isso diferenças de poucos acertos entre envios não são conclusivas. O Kaggle ficou cerca de 6 pontos abaixo da validação nas quatro soluções. Não sabemos quanto vem do acaso e quanto vem de termos escolhido fator de outliers, parâmetros e colunas nos mesmos dados da validação.

### 5.5 Evolução dos envios

Os envios das soluções foram feitos em 30/11 e os cinco do comparativo de modelos, em 01/12 (seção 5.2). O histórico completo, com o que mudou em cada um, está em `submissions/LOG.md`. A posição é a da melhor pontuação da equipe no momento do envio (nos demais, o Kaggle não mostra posição própria).

| Envio | Solução | O que mudou | Validação cruzada | Kaggle | Posição da equipe |
|---|---|---|---|---|---|
| 01_A | A | SVM com todas as variáveis | 0,8340 | 0,77751 | 4.669 / 10.929 |
| 02_B | B | LDA (1 componente) + SVM | 0,8274 | 0,77511 | sem posição própria |
| 03_C | C | seleção (RFE, 17 colunas) + SVM | 0,8331 | 0,77511 | sem posição própria |
| 04_D | D | PyCaret: Gradient Boosting | 0,8312 | 0,75358 | sem posição própria |
| 05_A | A | **colunas de grupo** | 0,8489 | 0,78947 | 1.784 / 10.914 |
| 06_B | B | PCA (17 componentes) com grupo | 0,8493 | 0,79186 | 1.557 / 10.914 |
| 08_D | D | PyCaret com grupo: Ridge | 0,8447 | 0,79186 | 1.557 (empate com a B) |
| 09_A | A, B e C | versão final (código reorganizado) | 0,8496 | 0,79186 | 1.566 / cerca de 10.930 |
| 12_D | D | versão final: CatBoost | 0,8415 | 0,77511 | estimada entre 4.683 e 6.815 |
| 13_RegLog | comparativo | Regressão Logística (C = 0,3) | 0,8412 | 0,77033 | sem posição própria |
| 14_RF | comparativo | Random Forest (300 árvores, profundidade 8) | 0,8394 | 0,79186 | sem posição própria |
| 15_Arvore | comparativo | Árvore de Decisão (profundidade 5) | 0,8379 | 0,78468 | sem posição própria |
| 16_KNN | comparativo | KNN (9 vizinhos) | 0,8215 | 0,76315 | sem posição própria |
| 17_NB | comparativo | Naive Bayes | 0,8094 | 0,74880 | sem posição própria |

As colunas de grupo foram a mudança que mais ajudou: a A foi de 0,77751 para 0,78947 e a D, de 0,75358 para 0,79186. Entre as duas fases também mudaram parâmetros e técnicas, então a diferença no Kaggle não mede só as colunas; a medida isolada é a validação (de 0,8301 para 0,8496, seção 2.6). Na versão final, a D passou a escolher o CatBoost pela validação e caiu para 0,77511, abaixo do Ridge da versão anterior (0,79186). Mantivemos a escolha pela validação, e não pela nota do teste.

### 5.6 Colocação no ranking do Kaggle
O Kaggle só mostra a posição da melhor pontuação da equipe. A posição oficial é a do print de 01/12/2026 (ranking com 10.962 equipes). Em 30/11 ela era 1.566, com cerca de 10.930 equipes: a posição muda com o tempo, mesmo sem novo envio nosso. As faixas estimadas vêm do ranking baixado em 01/12/2026.

| Solução | Kaggle | Posição |
|---|---|---|
| A, B e C | 0,79186 | **1.592** (oficial, em 01/12, no print; era 1.566 em 30/11) |
| D | 0,77511 | entre 4.731 e 6.849 (estimada: faixa das equipes com essa pontuação no ranking baixado em 01/12) |
| Random Forest | 0,79186 | entre 1.403 e 1.596 (estimada) |
| Árvore de Decisão | 0,78468 | entre 2.171 e 2.726 (estimada) |
| Regressão Logística | 0,77033 | entre 7.445 e 7.943 (estimada) |
| KNN | 0,76315 | entre 9.121 e 9.465 (estimada) |
| Naive Bayes | 0,74880 | entre 10.281 e 10.355 (estimada) |

Os cinco envios de 01/12 não mudam a posição da equipe, que é a da melhor pontuação (0,79186). As faixas dizem onde cada pontuação ficaria no ranking. Esses envios não têm print: as pontuações vêm do comando `kaggle competitions submissions`.

### 5.7 Prints do Kaggle

Prints de 01/12/2026, depois dos 14 envios. Os dois primeiros listam todos os envios com a pontuação de cada um. O navegador traduziu alguns nomes na tela (por exemplo, `14_RandomForest` aparece como "Floresta aleatória"); os arquivos enviados são os do `LOG.md`.

![Envios, parte 1](prints/03_submissions_1.png)

Envios, parte 1: `06_B`, `08_D`, `09_A` (vale também para B e C), `14`, `05_A`, `15`, `01_A` e `02_B`.

![Envios, parte 2](prints/04_submissions_2.png)

Envios, parte 2: `03_C`, `12_D` (solução D, 0,77511), `13`, `16`, `04_D` e `17`.

![Posição atual da equipe](prints/02_ultimo_ranking.png)

Posição atual: **1.592**, com a melhor pontuação de 0,79186 (o último envio, o Naive Bayes, fez 0,74880).

![Posição em 30/11](prints/01_melhor_ranking.jpg)

Posição em 30/11: **1.566**, quando o último envio era a D (0,77511).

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
- As famílias com 5 ou mais pessoas são poucas, então essas taxas variam muito.

### 6.1 Por que a faixa de 31 a 50 anos sobreviveu mais?
| | 18 a 30 anos | 31 a 50 anos |
|---|---|---|
| Passageiros | 296 | 241 |
| Mulheres | 34,8% | 35,7% |
| Na 1ª classe | 16,6% | 35,7% |
| Na 3ª classe | 58,8% | 38,6% |
| Sobreviveram | 35,5% | 42,3% |
| Taxa com a mesma mistura de sexo e classe | 38,5% | 37,4% |

Não é por ter mais mulheres: a proporção é quase igual. A faixa de 31 a 50 tem **muito mais gente na 1ª classe**. Quando as duas
faixas são comparadas com a mesma mistura de sexo e classe, a vantagem some. O gráfico de idade sozinho engana. Os 177 passageiros
sem idade ficaram de fora (a maioria é da 3ª classe). O porto segue a mesma lógica: em Cherbourg, 51% eram da 1ª classe, contra 20% em
Southampton.

### 6.2 Tarifa 0
15 passageiros do treino (e 2 do teste) têm tarifa 0. Todos são homens, viajavam sozinhos e embarcaram em Southampton; quatro têm o
bilhete `LINE` e outros têm números em sequência. Só 1 sobreviveu (7%, contra 18% dos outros homens adultos), mas são poucos casos. O
arquivo não diz o motivo; **uma hipótese, não confirmada**, é de passagens sem cobrança de um grupo ligado à viagem.

Testamos trocar o 0 pela mediana da classe, criar uma coluna `TarifaZero` e as duas coisas juntas: validação de 0,8502, 0,8495 e
0,8494, contra 0,8496 sem mudar, e nenhuma das 418 previsões do teste mudou. **Mantivemos o dado original.**

### 6.3 Falta de cabine
Falta cabine em 18,5% da 1ª classe, 91,3% da 2ª e 97,6% da 3ª (687 passageiros no total, 70% da 3ª classe). **Não são funcionários:**
o arquivo só tem passageiros, e a cabine não foi anotada, principalmente na 2ª e na 3ª classe. Por isso `TemCabine` funciona como um
sinal de classe: sobreviveram 67% com cabine e 30% sem, mas dentro da mesma classe a diferença é menor (na 1ª, 66,5% contra 47,5%).

## 7. O que a gente concluiu

- **Melhor estratégia: a solução C** (seleção de variáveis + SVM). Ela tem a mesma pontuação de A e B no Kaggle usando 20
  colunas em vez de 31, e a maior validação cruzada. Na acurácia é um **empate** (0,8506 contra 0,8496); o que decide é
  ser mais simples.
- **Reduzir ou selecionar variáveis não mudou o resultado no teste:** A, B e C previram o mesmo.
- **Entre os modelos, o SVM foi o melhor na validação e o que menos decorou o treino; o Naive Bayes foi o pior.** No Kaggle, SVM e Random Forest empataram em 0,79186 e o Naive Bayes ficou em último (0,74880) (seção 5.2 e 5.3).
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
- `resultados/quadro_comparativo.csv` e `resultados/quadro_todos_modelos.csv`: os quadros comparativos.
- Prints do Kaggle (seção 5.7).

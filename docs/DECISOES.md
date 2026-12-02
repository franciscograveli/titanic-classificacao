# Registro de decisões

## 30/11/2026: adotar as colunas de grupo (`GrupoViveu`, `GrupoMorreu`)
**Decisão da dupla:** adotar. **Resultado no Kaggle:** deu certo (ver o fim desta seção).

### O problema
- Soluções até aqui: A 0,77751, B 0,77511, C 0,77511, D 0,75358 no Kaggle. A: 0,8340 na validação cruzada repetida.
- Numa versão simplificada do SVM da A (uma rodada de validação, 147 erros), o maior número de erros estava nas mulheres
  da 3ª classe: 53 erros em 144 (37%). Metade delas sobreviveu, e o modelo previa sobrevivência para 83%.
  Sexo, classe, idade e tarifa não bastavam para separar esses casos.

### O padrão encontrado
Análise exploratória no treino inteiro (serve para formular a hipótese, não para medir o ganho):
- Grupos com 2 ou mais mulheres e meninos (título *Master*) no mesmo bilhete: 64. Em 48 todos sobreviveram, em 14 todos
  morreram e só 2 foram mistos.
- Entre homens adultos no mesmo bilhete, 18 de 22 grupos tiveram resultado uniforme, quase sempre morte (16).
- No teste, 71 das 173 mulheres e meninos têm uma mulher ou menino com o mesmo bilhete no treino.

### Como as colunas são calculadas
Grupo: mesmo bilhete, ou mesmo sobrenome, classe e tarifa. Para cada passageiro, olhamos as **outras** mulheres e os
outros meninos do grupo:
- `GrupoViveu` = 1 se há pelo menos um e mais da metade sobreviveu;
- `GrupoMorreu` = 1 se há pelo menos um e nenhum sobreviveu.

### Proteção contra vazamento
- O passageiro **nunca** usa o próprio resultado.
- Na validação cruzada, só entram os resultados das linhas de **treino daquela parte**.
- No teste, só entram resultados do `train.csv`. Nenhuma lista externa de sobreviventes foi usada.
- Atenção: dentro do treino, a coluna de um passageiro usa o resultado dos colegas de grupo. Por isso, as métricas
  **de treino** devem ser lidas junto com a validação cruzada.

### Teste feito antes de decidir
Validação repetida (5 partes × 10, semente 42), mesmas partes para todas. Parâmetros do SVM sem novo ajuste
(`C=3`, `gamma=0.01`). "Melhor / pior" conta em quantas das 50 partes a estratégia superou ou perdeu da A.

| Estratégia | CV repetida | Diferença | Melhor / pior |
|---|---|---|---|
| SVM com poucas colunas + grupo | 0,8511 | +0,0171 | 46 / 2 |
| **SVM da A + colunas de grupo** | **0,8508** | +0,0168 | 46 / 1 |
| Votação (SVM, Regressão Logística, Random Forest), poucas colunas + grupo | 0,8496 | +0,0156 | 45 / 2 |
| SVM da A + colunas de grupo (só bilhete) | 0,8477 | +0,0137 | 44 / 3 |
| Previsão da A corrigida por regra de grupo | 0,8476 | +0,0136 | 47 / 1 |
| Random Forest, poucas colunas + grupo | 0,8448 | +0,0108 | 37 / 3 |
| Regressão Logística, poucas colunas + grupo | 0,8422 | +0,0082 | 31 / 12 |
| Regra sem modelo: sexo + grupo (bilhete ou sobrenome) | 0,8403 | +0,0063 | 32 / 10 |
| Regra sem modelo: sexo + grupo (só bilhete) | 0,8372 | +0,0031 | 27 / 14 |
| A anterior | 0,8340 | referência | |
| SVM com poucas colunas, sem grupo | 0,8076 | −0,0264 | 1 / 46 |
| Regra: só sexo | 0,7868 | −0,0472 | 0 / 50 |

Nenhuma rede neural foi testada ou usada.

### Por que adotar
1. **Ganho consistente:** +1,7 ponto, melhor que a A em 46 das 50 partes e pior em 1.
2. **O ganho vem da informação nova:** o SVM com poucas colunas vai de 0,8076 sem o grupo para 0,8511 com ele.
3. **Estatística:** t corrigido para partes sobrepostas (Nadeau-Bengio) de 2,93, um indício aproximado de que a
   diferença não é só do sorteio.
4. **Explicável:** quem viajava junto tendia a ter o mesmo destino.

### Por que esta variante e não a de maior nota
"Poucas colunas + grupo" ficou 0,0003 acima, um empate. A escolhida mantém todas as variáveis, o que preserva a
definição da solução A ("sem seleção de variáveis") e deixa a seleção para a solução C.

### Riscos e limites
- Testamos várias estratégias e escolhemos entre as melhores: a nota pode estar **otimista**.
- As soluções anteriores ficaram abaixo da validação no Kaggle. O ganho no teste **não é garantido**.
- A coluna só informa algo para quem tem colega de grupo no treino.
- Em relação ao envio A anterior, o teste dessa variante mudou 12 das 418 previsões. Mudança não é sinônimo de acerto.

### Resultado depois de aplicar (30/11)
| Solução | CV antes → depois | Kaggle antes → depois |
|---|---|---|
| A | 0,8340 → 0,8489 | 0,77751 → 0,78947 |
| B | 0,8274 → 0,8493 | 0,77511 → 0,79186 |
| C | 0,8331 → 0,8495 | 0,77511 → 0,78947 (CSV igual ao de A) |
| D | 0,8312 → 0,8447 | 0,75358 → 0,79186 |

Posição da equipe: de 4.681 / 10.947 para 1.557 / 10.914.

- A busca de parâmetros passou a escolher `gamma=0.03` (CV repetida 0,8489), um pouco abaixo de `gamma=0.01` (0,8508),
  que é o valor da tabela de teste acima. Mantivemos o procedimento; é um empate na prática.
- Entre antes e depois, também mudaram parâmetros e técnicas escolhidas. Por isso, a diferença no Kaggle não mede só as
  colunas de grupo. A medida isolada é a da validação (0,8340 → 0,8508, mesmos parâmetros), reproduzida na seção 2.7 do notebook.
- Na D, o grupo entrou como primeira etapa do pipeline do PyCaret; a validação interna e a refeita com scikit-learn
  coincidiram (0,8259).
- Das outras estratégias da tabela, só a comparação com e sem grupo é reproduzível pelos notebooks; as demais foram um
  teste exploratório feito fora deles.

## 30/11/2026: reorganizar no padrão do trabalho anterior (Spaceship Titanic)
**Motivo (dupla):** o trabalho estava confuso e abaixo do anterior.

**O que mudou:** notebook na ordem das etapas; preparação em pandas com treino e teste juntos; só ficaram como classes o
que aprende com o treino (`IdadeMediana`, `DestinoGrupo`; `SemGrupo` serve só para a comparação); menos comparações;
quadro gerado pelo código; relatório em linguagem da dupla, com seção sobre os passageiros.

**Decisões e o porquê:**
- **Padronizar só as numéricas.** Num teste padronizando também as colunas 0/1, a validação do SVM foi de 0,8463, contra
  0,8516 só com as numéricas (ambos sem remover outliers). Isso não afeta a D, que usa o pré-processamento do PyCaret.
- **`GrupoBilhete` nas 1.309 linhas.** Mesma definição para treino e teste, sem usar `Survived`.
- **Outliers: aplicar fator 8 do IQR na tarifa.** Nenhum fator melhorou (sem remover 0,8516; fator 8 0,8496). Aplicamos
  o mais leve para o modelo final de fato eliminar outliers, como no trabalho anterior. **Não é ganho.**
- **C só com importância da Random Forest** (a anterior comparava quatro técnicas), com os parâmetros da A.
- **D:** mantido o CatBoost escolhido pela validação (0,8415), embora o Ridge da versão anterior tenha ido melhor no
  Kaggle. Trocar pela nota do teste seria escolher pelo teste.
- **Melhor solução: C.** Empata no Kaggle com A e B (previsões iguais) com 20 colunas em vez de 31.

**Ressalva:** as comparações de outliers e de grupo usam o SVM com `C=3`, `gamma=0.01`, valores já conhecidos de testes
anteriores nos mesmos dados; a busca final confirmou esses parâmetros. As validações podem estar um pouco otimistas.

A versão anterior está no commit `d5ad62c`.

## 01/12/2026: revisão dos dados do notebook (idade, tarifa 0, cabine)
**Motivo (dupla):** dados que pareciam estranhos (taxas por sexo e classe, idade, tarifa 0, falta de cabine). Reconferimos
os números do notebook com um cálculo independente: os números do texto conferiram.

**O que a revisão achou e o que mudou:**
- **Tabela de sexo e classe:** cada célula é a taxa **dentro do grupo** (72 de 144 mulheres da 3ª classe = 50%; 47 de 347 homens
  = 14%). O notebook passou a mostrar sobreviveram, total e morreram, com uma explicação.
- **Idade de 31 a 50 anos:** sobrevive mais (42,3% contra 35,5% de 18 a 30), mas **não** por ter mais mulheres (35,7% contra 34,8%).
  Tem muito mais gente na 1ª classe (35,7% contra 16,6%). Com a mesma mistura de sexo e classe, as taxas ficam em 0,374 e 0,385.
  O porto segue a mesma lógica (51% da 1ª classe em Cherbourg, 20% em Southampton).
- **Tarifa (`Fare`):** é o valor do bilhete todo (1ª classe: mediana de 27,7 com 1 pessoa a 150,2 com 4). Os 16 "outliers" do
  fator 8 são da 1ª classe e dividem só 6 bilhetes (mediana por pessoa 45,5). Registramos como limite do critério.
- **Tarifa 0:** 15 passageiros no treino (todos homens, sozinhos, Southampton; só 1 sobreviveu) e 2 no teste. O arquivo não diz o motivo;
  a hipótese de passagens sem cobrança **não está confirmada**. **Decisão: manter o dado original.**

  | Teste (SVM, validação repetida) | Acurácia | Previsões do teste que mudam |
  |---|---|---|
  | Original | 0,8496 | referência |
  | 0 trocado pela mediana da classe (de quem pagou) | 0,8502 | 0 |
  | Só coluna `TarifaZero` | 0,8495 | 0 |
  | Mediana da classe e `TarifaZero` | 0,8494 | 0 |

  Diferença de até 0,0006, bem abaixo da variação entre partes (cerca de 0,02). Foi um teste exploratório feito fora do notebook.
- **Cabine ausente:** 18,5% da 1ª classe, 91,3% da 2ª e 97,6% da 3ª. Não são funcionários: o arquivo só tem passageiros, e a cabine
  não foi anotada. `TemCabine` age como sinal de classe (67% contra 30%; dentro da 1ª classe, 66,5% contra 47,5%).
- **Gráficos que faltavam:** a contagem de sobreviventes e a variância do PCA não estavam salvas nos notebooks (só o texto
  `<Figure size ...>`). Corrigido com `%matplotlib inline` na primeira célula.
- **Textos corrigidos:** a variação entre partes é de cerca de 0,02 (antes 0,025); as colunas de grupo também ficam 0 quando o
  resultado do grupo é misto e no máximo metade sobreviveu; `Embarked` e `Fare` são preenchidos fora do pipeline (sem efeito na
  validação); os pares `Sex_female`/`Sex_male` e `Deck_Ausente`/`TemCabine` são redundantes e a seleção da C os manteve.
- **B igual a A:** o PCA com 20 componentes guarda 99,7% da variância; é a explicação provável de as previsões coincidirem.
  Não testada separadamente.
- **`gamma=0.01` é o menor valor da grade:** com `C=3`, valores menores não melhoraram a validação.

**O que não mudou:** modelos, parâmetros, métricas e os 12 arquivos de `submissions/`. Nenhum envio novo ao Kaggle foi necessário.

## 01/12/2026: comparativo dos resultados no relatório
**Motivo (dupla):** o professor cobrou muito o comparativo dos resultados no trabalho anterior (Spaceship Titanic), e o relatório
só tinha o quadro das quatro soluções.

**O que entrou:**
- **Quadro de todos os modelos** (seção 5.2 do relatório; saída `resultados/quadro_todos_modelos.csv`): os seis modelos da seção 8 do
  notebook e o CatBoost da D, com as cinco métricas de treino, a validação cruzada e a diferença treino − validação. As métricas de
  treino dos seis modelos não existiam; agora o notebook as calcula. O Kaggle só aparece para quem foi enviado (SVM e D).
- **Treino × validação × Kaggle** (5.4) e **evolução dos envios** (5.5), a partir do `submissions/LOG.md`.
- **Como ler as métricas** e a análise de cada modelo (5.3).

**Decisões e o porquê:**
- **Não enviamos os outros modelos ao Kaggle.** O trabalho pede A a D, e o limite é de 10 envios por dia. Ficam como "não enviado",
  sem inventar pontuação nem posição.
- **A variação do teste (cerca de ±0,02) é estimativa** pela fórmula da proporção (418 linhas), não foi medida.
- **A explicação para o Naive Bayes** (colunas dependentes) é provável, não testada; o texto diz isso.

**O que não mudou:** modelos, parâmetros, métricas das quatro soluções e os arquivos de `submissions/`.

## 01/12/2026: envio dos outros modelos ao Kaggle
- **Pedido:** o relatório tinha "não enviado" nos cinco modelos que só tinham validação cruzada; o professor cobrou o comparativo de resultados no trabalho anterior.
- **O que foi feito:** o notebook principal gera uma previsão do teste por modelo (`2026-12-01_13` a `17`), cada um com o melhor parâmetro do `GridSearchCV` e a mesma preparação. Os 5 foram enviados ao Kaggle (14 envios no total) e registrados no `LOG.md`.
- **Resultado (Kaggle):** SVM e Random Forest 0,79186; Árvore 0,78468; CatBoost 0,77511; Regressão Logística 0,77033; KNN 0,76315; Naive Bayes 0,74880.
- **Por que não muda a escolha:** a Random Forest empatou com o SVM, mas a validação dela é menor (0,8394 contra 0,8496) e cada acerto vale 0,0024 (o teste varia cerca de ±0,02, estimado). A decisão continua sendo da validação cruzada.
- **Posição:** a da equipe segue a do melhor envio (0,79186). Era 1.566 em 30/11 e passou a 1.592 em 01/12 (print `02_ultimo_ranking.png`). As posições dos outros modelos são faixas estimadas com o ranking baixado em 01/12.

## 01/12/2026: prints novos
- Os prints antigos foram trocados por quatro novos (`01_melhor_ranking.jpg`, `02_ultimo_ranking.png`, `03_submissions_1.png`, `04_submissions_2.png`). Os dois de envios mostram todos os 14 envios; o navegador traduziu alguns nomes na tela (ex.: "Floresta aleatória").
- Posição oficial usada no relatório e nos slides: **1.592** em 01/12 (10.962 equipes); a de 30/11 (1.566) fica como histórico. A faixa estimada da D foi recalculada com o ranking de 01/12 (4.731 a 6.849).

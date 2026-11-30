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

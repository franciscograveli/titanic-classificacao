> **30/11, versão final:** o trabalho foi reorganizado (ver `DECISOES.md`). O plano abaixo é o histórico; a situação atual está em `CONFERENCIA.md`.

# Plano

Resultados já obtidos aparecem no checklist; o restante é proposta ainda não testada.

## Estratégia
| Solução | O que fazer |
|---|---|
| A: base | Triagem dos modelos por validação cruzada; o escolhido usa todas as variáveis |
| B: redução | Mesmo modelo com LDA (supervisionado, usa `Survived` do treino; com 2 classes gera 1 componente) e com PCA (não supervisionado; testar o nº de componentes). A validação cruzada escolhe |
| C: seleção | Mesmo modelo com técnicas vistas em aula: RFECV, RFE, `SelectKBest`, importância da Random Forest, correlação e eliminação por p-valor |
| D: PyCaret | `setup`, `compare_models`, `tune_model`, `finalize_model`, `predict_model` |

Variáveis novas a testar: título (em `Name`), tamanho da família (`SibSp + Parch + 1`), viaja sozinho,
tamanho do grupo de bilhete, tarifa por pessoa, deck (1ª letra de `Cabin`) e cabine ausente.

Atenção na D: o PyCaret tem separação e pré-processamento próprios. Configurar a validação o mais parecida possível
com a das outras soluções e dizer no relatório o que ficou diferente.

## Outliers
Usar o que for melhor na validação cruzada. Comparar: sem tratamento; limites por IQR (1,5) limitando o valor;
remoção por IQR; remoção por média ± 2,5 desvios. IQR e desvios são os critérios da aula (lá se substitui pela média ou se
remove). Limites calculados e linhas removidas só no treino de cada parte (para remover, `Pipeline` do `imblearn`).

## Métricas
O enunciado pede as métricas no treino. Mostrar também a acurácia de validação cruzada, que é a que compara os modelos.
Especificidade = VN / (VN + FP), calculada pela matriz de confusão.

## Checklist
- [x] Dados em `data/`
- [x] Técnicas de aula levantadas (ver `CONTEXTO.md`)
- [ ] Perguntas ao professor: limite de modelos? ranking é o geral do Kaggle? como mostrar a colocação de cada método?
- [x] Credencial do Kaggle em `~/.kaggle/kaggle.json` (autenticação testada em 30/11)
- [x] Envio pelo CLI funciona (antes do 1º envio, listar os envios retornava erro 400)
- [x] Enviadas em 30/11: A 0,77751, B 0,77511, C 0,77511, D 0,75358
- [x] EDA
- [x] NaN, outliers, categóricas, escala, variáveis novas
- [x] Versão 1 (sem colunas de grupo): A, B, C e D enviadas (melhor: 0,77751)
- [x] Versão final com colunas de grupo (ver `DECISOES.md`): CV 0,8489 / 0,8493 / 0,8495 / 0,8447; Kaggle A 0,78947, B 0,79186, D 0,79186; C igual à A
- [x] Conferência com o enunciado (`CONFERENCIA.md`)
- [x] Apresentação em HTML (`relatorio/apresentacao.html`)
- Histórico da versão 1:
- [x] Solução A: SVM (`C=3`, `gamma=0.01`, RBF), sem tratar outliers; CV repetida 0,8340
- [x] Solução B: LDA (1 componente), SVM `C=10`, `gamma=0.1`; CV repetida 0,8274 (PCA com 14: 0,8269)
- [x] Solução C: RFE com Random Forest (29 → 17 colunas), SVM `C=3`, `gamma=0.01`; CV repetida 0,8331
- [x] Solução D: PyCaret, Gradient Boosting; CV repetida 0,8312
- [x] CSVs gerados e validados (`./run.sh check`)
- [x] Prints: pontuação das quatro soluções e posição no ranking (30/11)
- [x] Relatório técnico em markdown, com nomes, prints e conclusão
- [x] `./run.sh exec` roda do zero (30/11, quatro notebooks)
- [ ] Entrega no SIGAA até 04/12/2026

## Situação do ambiente
- Docker (Python 3.11): testado com dados sintéticos: `setup`, `compare_models`, `tune_model`, `finalize_model`, `predict_model`.
- **Google Colab: não testado.** O PyCaret 3.3.2 declara suporte só a Python 3.9–3.11; se o Colab usar versão mais nova,
  a solução D pode não rodar lá. O enunciado não exige Colab. Rodar no Docker e entregar o `.ipynb` já executado.

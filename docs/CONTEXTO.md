# Contexto: trabalhos anteriores

Caminhos relativos a `Documents/dev/if/`.

| Origem | O que serve | O que não serve |
|---|---|---|
| `mlearning/spaceship-data-analys` (TP II) | Estrutura: notebook, quadro comparativo, um CSV por modelo, relatório com prints | Regras de NaN, variáveis e modelos treinados (outro dataset) |
| `VD/spaceship-titanic-streamlit` | Mesmo notebook do TP II, mais o app (trabalho de VD) | App e Ngrok: este enunciado não pede |
| `machine-learning` (TP I, regressão) | Modelo de harness: enunciado em markdown, plano, log de envios | Regras e métrica (regressão, MAE) |

## Material das aulas
https://github.com/mramgti/ML (slides e datasets; o código está nos Colabs ligados no README). Consultado em 30/11/2026.
Os slides são creditados ao Prof. Gustavo Willam Pereira.

| Tema | O que aparece em aula |
|---|---|
| Outliers (Colab de regressão, Rent House) | IQR 1,5 e média ± 2,5 desvios; substituir pela média ou remover |
| Categóricas e escala | Mapeamento, `cat.codes`, `get_dummies`, `OneHotEncoder`; `StandardScaler`, `MinMaxScaler` |
| Redução | PCA (variância acumulada) e LDA, com Random Forest |
| Seleção | Pearson e Spearman com p-valor, eliminação backward (OLS), `SelectKBest(chi2)`, `RFE`, `RFECV`, importância da RF |
| Otimização | `GridSearchCV` |
| Métricas | Matriz de confusão, precisão, recall, F1, especificidade `VN/(VN+FP)`, ROC/AUC |
| PyCaret | Só exemplo de regressão: `setup`, `compare_models`, `create_model`, `finalize_model`, `predict_model` |

Cuidados ao reaproveitar:
- Alguns Colabs (Pipeline e PyCaret) usam `fit_transform` no teste. Aqui o ajuste é só no treino.
- No slide da aula 13, as descrições de *backward* e *forward* estão trocadas: *forward* começa vazio e adiciona;
  *backward* começa com todas e remove.

## Lições do projeto Spaceship
- Escala e seleção de variáveis foram ajustadas antes da validação cruzada, o que pode deixá-la otimista. Aqui: `Pipeline`.
- Faltou `requirements.txt` no repositório do app. Aqui as versões ficam fixadas.
- Números diferentes entre README/PDF e notebook. Aqui o relatório copia o quadro gerado pelo notebook.

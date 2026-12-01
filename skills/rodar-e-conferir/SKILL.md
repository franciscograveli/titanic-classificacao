---
name: rodar-e-conferir
description: Executa os notebooks do Titanic do zero no Docker e confere resultados, CSVs e consistência dos textos. Use depois de qualquer mudança em notebooks ou preparação.
---

# Rodar e conferir

1. `./run.sh build` (só na primeira vez ou se `requirements.txt` mudar).
2. `./run.sh exec`: roda primeiro o notebook B, que grava `resultados/solucao_B.csv`, e depois o principal, que gera
   `resultados/quadro_comparativo.csv` e `resultados/quadro_todos_modelos.csv`.
3. `./run.sh check`: confere formato e as 418 linhas dos CSVs.

## Conferências
- Nenhuma célula com erro.
- Rodar de novo gera os mesmos CSVs.
- Comparar os CSVs entre si e com os anteriores (quantas linhas mudam). Previsões iguais devem ser ditas no relatório.
- Os textos dos notebooks, do relatório e dos slides citam os mesmos números e parâmetros das saídas.
- A preparação do notebook B é igual à do principal.

## Cuidados que já deram problema
- Ler nomes de colunas da própria etapa (`feature_names_in_`): a padronização muda a ordem das colunas.
- Antes do PyCaret, encerrar os processos paralelos (`get_reusable_executor().shutdown`) e usar `n_jobs=1`; sem isso o
  notebook travou.
- Nas avaliações da D, usar `scoring='accuracy'` e `error_score='raise'`.

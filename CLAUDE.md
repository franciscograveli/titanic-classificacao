# Trabalho Prático III: Classificação (Titanic / Kaggle)

Aprendizado de Máquina, IF Sudeste MG, Prof. Maycon Ramos. Dupla.
Competição: https://www.kaggle.com/competitions/titanic (alvo `Survived`, métrica Kaggle: acurácia).
**Entrega: 04/12/2026 no SIGAA.** O repositório fica em `VD/` só por organização; a disciplina não é Visualização de Dados.

## Leia primeiro
- `docs/REQUISITOS.md`: enunciado, o que já foi atendido e o que falta. `docs/enunciado.pdf` é a fonte oficial.
- `docs/DECISOES.md`: o que foi decidido e por quê.
- `submissions/LOG.md`: histórico de envios. Consulte antes de sugerir um experimento.

## Skills
Os procedimentos do projeto estão em `skills/` (o link `.claude/skills` aponta para lá). As regras deste arquivo valem
para todas elas.
- `rodar-e-conferir`: depois de mudar notebooks ou preparação.
- `enviar-ao-kaggle`: antes de qualquer envio.
- `relatorio-e-apresentacao`: ao mudar resultados, textos, gráficos ou slides.

## Como responder
- Em português. Explique o **porquê** de cada técnica: o trabalho precisa ser entendido e defendido.
- Código e comentários simples, em português, no estilo dos trabalhos anteriores.

## Regras (não violar)
- **Sem vazamento:** a lista real de sobreviventes do Titanic é pública. Nunca usá-la, nem datasets externos com `Survived` do teste, nem para ajustar o modelo.
- Nenhuma estatística usa o alvo do teste. Tudo que aprende dos dados (imputação, encoder, escala, PCA/LDA, seleção)
  fica **dentro de um `Pipeline`**, ajustado em cada parte da validação cruzada. Variável baseada em `Survived`
  (ex.: sobrevivência da família) é calculada só com o treino de cada parte.
- Outliers: remover ou limitar **só no treino**. A submissão tem sempre as 418 linhas.
- As soluções A, B e C usam **o mesmo modelo**, o mesmo tratamento e a mesma validação.
- **A decisão vem da validação cruzada** (`StratifiedKFold(5, shuffle=True, random_state=42)`; usar repetida para comparar
  diferenças pequenas). O Kaggle só confirma.
- Nunca inventar métrica, pontuação ou posição. O que não foi executado fica como "pendente".

## Envios ao Kaggle
O assistente envia pelo CLI (`.venv/bin/kaggle`, credencial em `~/.kaggle/kaggle.json`; nunca ler nem copiar esse arquivo).
Limite: 10 envios por dia, então não gastar à toa.
- Antes de enviar: ler o `LOG.md`, rodar `./run.sh check` e ter a acurácia de validação cruzada.
- Só enviar com uma pergunta clara (solução ainda sem pontuação ou ganho relevante na validação cruzada).
- Não enviar previsões idênticas às de um envio anterior. Anotar quantas linhas mudam em relação a ele.
- Registrar no `LOG.md` todo envio, inclusive os que pioraram ou falharam, com o que mudou e a conclusão.
- O CLI não gera print: os prints da colocação são tirados no site.

## Ambiente
Python 3.11 no Docker (o PyCaret 3.3.2 declara suporte a 3.9–3.11).
- `./run.sh build`: constrói a imagem
- `./run.sh lab`: JupyterLab em http://localhost:8888
- `./run.sh exec`: executa os notebooks do zero (confirma que roda de ponta a ponta)
- `./run.sh check`: valida os CSVs de `submissions/`
- `./run.sh shell`: terminal no container

## Convenções
- Entregável: **dois** notebooks (pedido da dupla). `notebooks/titanic.ipynb` (EDA, preparação, soluções A, C e D) e
  `notebooks/titanic_pca_lda.ipynb` (solução B). A preparação do B é copiada do principal: ao mudar uma, mudar a outra.
  Não criar outros notebooks sem a dupla pedir.
- Estilo: o do trabalho anterior (github.com/franciscograveli/spaceship-data-analys): etapas em ordem, pandas simples,
  textos na voz da dupla. Executar o B antes do principal (o quadro lê `resultados/solucao_B.csv`).
- Decisões de estratégia e o porquê delas ficam em `docs/DECISOES.md`.
- O notebook acha os dados por caminho relativo (`../data/`) ou `/content/` (Colab). Sem caminho fixo da máquina.
- Submissões: `submissions/AAAA-MM-DD_NN_solucao.csv`, colunas `PassengerId,Survived`. Cada envio ganha uma linha no `LOG.md`.
- **Não apagar** `CLAUDE.md`, `README.md`, CSVs de `submissions/`, o log nem prints antigos: o professor pode avaliar o
  processo por eles.
- Relatório em `relatorio/relatorio_tecnico.md`; prints em `relatorio/prints/`.

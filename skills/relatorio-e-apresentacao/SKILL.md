---
name: relatorio-e-apresentacao
description: Regras para atualizar o relatório técnico e a apresentação HTML do Titanic e conferir o visual. Use ao mudar resultados, textos, gráficos ou slides.
---

# Relatório e apresentação

Arquivos em `relatorio/`: `relatorio_tecnico.md`, `relatorio_tecnico.html` e `apresentacao.html`. Os dois HTMLs são
arquivos únicos, sem recursos externos, e são editados diretamente. Ao mudar um número, mudar nos três.

## Texto
- Voz da dupla, simples e direta. Explicar o porquê.
- Nunca inventar métrica ou posição; marcar estimativas. Dizer também o que piorou.

## Gráficos (com a skill `dataviz`)
- Cada gráfico tem **como ler** e **o que concluímos**.
- Barras começam no zero. Para diferenças pequenas, usar gráfico de pontos e avisar **eixo ampliado**.
- Mesma paleta nos dois HTMLs; cor destaca a escolha, e o texto não depende só da cor.

## Slides
- Ocupam a janela real: **não** usar quadro fixo ampliado com `transform: scale` (ficou ruim).
- Tamanhos em `rem`, com a fonte base proporcional à janela.
- Prints recortados na parte que importa.

## Conferir
- Ver os slides no navegador e em 1280×720 e 1024×768, sem cortes nem sobreposição.
- Testar setas, clique no print e `Esc`. Tela cheia: tecla `f`.

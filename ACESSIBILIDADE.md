# Acessibilidade · Owl.bi

Meta: WCAG 2.2 nível AA, no jogo, na ementa e nas páginas de aula.

## Teste automático (roda no CI, PR só entra com zero problemas)

`testes/acessibilidade.mjs` roda o axe-core (regras WCAG 2.0, 2.1 e 2.2 A/AA e boas práticas) no computador (1280 px), num iPhone 13 emulado e numa tela de 320 px, em todas as telas: início (primeira visita e com progresso), ajustes, janela de entrar, lição (cartão, escolha com retorno de erro, número com pistas, "Revisar conceito"), cada tipo de bancada (classificar, ordenar, árvore de métricas, chave/duplicatas, estrela e medida, inclusive depois de interagir e com retorno de erro), fim de lição, revisão, caderno, coleção, diagnóstico, certificado, ementa, uma página de aula e a 404. Também confere rolagem horizontal e alvos de toque menores que 24 px.

## Decisões

- **O céu do observatório é enfeite; o botão diz tudo.** Cada constelação tem um botão com nome, estado ("concluído", "você está aqui", "abre em ordem", "em breve") e progresso. O desenho fica escondido do leitor de tela.
- **Nenhuma bancada depende de arrastar.** Árvore: toque na vaga e depois na métrica. Estrela: "Ligar ao fato" e a coluna. Medida: seletores nativos. Tudo funciona com teclado, e cada desenho (constelação do modelo, árvore) tem um resumo em texto que é anunciado.
- **Cor nunca é o único sinal.** Linha repetida ganha ⚠, linha marcada ganha ✕ e risco, chave ganha 🔑, e o retorno sempre vem em texto ("Com o filtro “B”, sua medida dá…").
- **Nome acessível começa pelo texto visível** (WCAG 2.5.3) nas vagas da árvore.
- **Movimento:** ajuste "Animações" no jogo e respeito a "reduzir movimento" do sistema; nada pisca rápido e não há cronômetro.
- **Contraste:** textos sobre o papel creme usam azul #24396A, ciano escuro #1E6878 e ouro escuro #7A5410; sobre o céu, creme #F4EAD6 e ouro #F0C76A.
- **Texto maior e alto contraste** nos Ajustes.
- Tabelas de dados são tabelas de verdade (`<table>`, `<caption>`, `<th scope>`), com rolagem própria e foco.

Testes com pessoas e com leitores de tela reais ainda são necessários antes de declarar conformidade total.

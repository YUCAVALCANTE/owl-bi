# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conteúdo, tradução, acessibilidade, ideia de lição).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`.
3. Onde fica cada coisa:
   - lições e desafios: `ferramentas/gerar_conteudo.py` (rode `python3 ferramentas/gerar_conteudo.py` para regravar `conteudo/`);
   - HTML do jogo: `ferramentas/gerar_pagina.py`; ementa: `conteudo/site.json` + `scripts/gerar.py`; arte: `ferramentas/arte.py`;
   - páginas de aula: `python3 ferramentas/gerar_aulas.py`;
   - o jogo: `js/jogo/` e `css/jogo.css`; o motor de medidas fica em `js/jogo/bi.js` e as bancadas de BI em `js/jogo/bancadas-bi.js`;
4. Sirva a pasta (`python3 -m http.server 8765`), instale `npm i --no-save playwright axe-core` e rode `node testes/conteudo.test.mjs`, `node testes/e2e.js`, `node testes/jogo.mjs` e `node testes/acessibilidade.mjs`. O check `conteudo` do CI precisa passar.

Regras de conteúdo: todo texto em português e inglês; começar fácil e subir aos poucos; três pistas por exercício (pergunta, onde olhar, exemplo resolvido); toda bancada conferida pelo `testes/conteudo.test.mjs` (a medida certa passa em todos os filtros e a armadilha é pega); cor nunca como único sinal; tudo jogável só com teclado; linguagem simples, sem jargão antes da hora. O currículo segue o GDD do Owl.bi no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.

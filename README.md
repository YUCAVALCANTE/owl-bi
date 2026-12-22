# Owl.bi

**See beyond the numbers.** Curso de Business Intelligence grátis, jogando: https://yucavalcante.com/owl-bi/

No Observatório Mercúrio, organizações chegam com perguntas e painéis cheios de números bonitos. Com a coruja **Owl**, você aprende a perguntar antes de calcular, separa métrica de vaidade de indicador que move decisão, acha a chave de cada tabela, caça duplicatas, monta o modelo estrela como uma constelação e escreve medidas que continuam certas em qualquer filtro. Serve para Power BI, Looker e Tableau. Português e inglês.

Faz parte da [Code Fauna](https://yucavalcante.com/code-fauna/), coleção gratuita e open source de jogos para aprender tecnologia. O design do curso está no [GDD do Owl.bi](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/owl-bi.md).

## O que já dá para jogar

Os 12 mundos do GDD (48 lições, 11 desafios e o projeto final, uns 10 h): **Pergunta** (pergunta de negócio, vaidade × indicador, árvore de métricas, objetivo mensurável), **Dados** (linha e grão, chave, duplicatas, qualidade), **Modelo** (fato × dimensão, esquema estrela, o filtro desce, por que não uma tabela gigante), **Medidas** (soma e contagem, média ponderada, contagem distinta, contexto de filtro), **Tempo** (tabela calendário, YTD, MoM e YoY, períodos equivalentes), **Painel** (gráfico certo, hierarquia, eixos honestos, acessibilidade), **DAX** (contexto de linha, CALCULATE, ALL, SUMX), **Fatores** (volume, preço, mix e a ponte de variação), **Previsão** (linha de base, sazonalidade, cenários, MAPE), **História** (mensagem, segmentação, recomendação, síntese executiva), **Governança** (dicionário, linhagem, segurança por linha, qualidade) e **Inteligência** (o caso da Rede Mercúrio e o projeto final da Distribuidora Andrômeda, avaliado pela rubrica do GDD: compreensão 20%, aplicação 30%, transferência 30%, justificativa 20%; aprova com 80% e todos os critérios essenciais, e dá para refazer).

Bancadas próprias do BI: árvore de métricas, busca de chave e caça a duplicatas com o total mudando, constelação estrela (escolher o fato e ligar cada dimensão pela coluna certa, deixando tabelas intrusas de fora) e montador de medidas com segmentador, conferido contra a resposta em **todos** os filtros.

## Estrutura

- `index.html` (o jogo, gerado por `ferramentas/gerar_pagina.py`) e `js/jogo/` (módulos ES, sem etapa de build). `js/jogo/bi.js` é o motor de medidas (puro, testado no Node); `js/jogo/bancadas-bi.js` desenha as bancadas.
- `conteudo/` é gerado por `ferramentas/gerar_conteudo.py` (lições, desafios e os 12 mundos, PT e EN). Não edite os JSON à mão.
- `ferramentas/arte.py`: a Owl, a Lia (morcega aprendiz), o Sr. Otávio (jabuti diretor), o ícone e os glifos, em SVG.
- `ementa/` (site da ementa, gerado por `scripts/gerar.py` a partir de `conteudo/site.json`) e `aulas/` (16 páginas de aula para busca, `ferramentas/gerar_aulas.py`).
- `supabase/esquema.sql`: tabela `progresso_bi` e a linha do certificado (sigla OBI), no projeto Supabase comum da Code Fauna.

Depois de mudar conteúdo ou arte, rode os geradores (`gerar_conteudo.py`, `gerar_pagina.py`, `scripts/gerar.py`, `gerar_aulas.py`); o CI confere se está tudo em dia.

## Testes

```
python3 -m http.server 8765        # na raiz (crie code-fauna/js/medicao.js vazio, como o CI)
npm i --no-save playwright axe-core
node testes/conteudo.test.mjs      # motor de BI e cada bancada do conteúdo
node testes/e2e.js http://localhost:8765/
node testes/jogo.mjs http://localhost:8765/            # joga as 20 missões de ponta a ponta
node testes/acessibilidade.mjs http://localhost:8765/  # axe, WCAG 2.2 AA, computador, celular e 320 px
```

Acessibilidade em [ACESSIBILIDADE.md](ACESSIBILIDADE.md) e auditoria de interface em [AUDITORIA-UIUX.md](AUDITORIA-UIUX.md).

## Licenças

Código sob AGPL-3.0 (`LICENSE`); conteúdo educacional e arte sob CC BY-NC-SA 4.0 (`LICENSE-CONTEUDO`). O nome Owl.bi, a coruja Owl e a marca Code Fauna seguem a [política de marca da Code Fauna](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md). A biblioteca de login supabase-js 2.119.2, usada só na conta opcional, é MIT (em `js/vendor/`).

# Auditoria de UI/UX · Owl.bi (primeira versão)

Régua: o modelo de experiência da Code Fauna (Coral.py e Silk.web) e a identidade própria do jogo. Capturas em `docs/capturas/` (geradas com `PRINTS=pasta node testes/jogo.mjs`, que guarda uma imagem de cada bancada resolvida e de cada fim de lição).

## Identidade

- **Lugar, não lista:** o início é o céu do Observatório Mercúrio. Os 12 mundos são constelações num caminho em zigue-zague (um ato por fileira), cada uma com desenho próprio; concluídas ficam douradas, a atual pulsa, as futuras ficam apagadas. O telescópio gira até o mundo escolhido e a Owl, pousada na cúpula, comenta.
- **Mascote:** a Owl é uma coruja-orelhuda caramelo de cachecol azul com broche de estrela, olhos que seguem o ponteiro, piscam, tufos que mexem e reações (feliz, festa, erro, pensando). Lia é uma morcega aprendiz (segura um gráfico de barras) e o Sr. Otávio é um jabuti de óculos e gravata. O GDD só define a Owl; as espécies dos outros foram escolhidas para casar com a noite do observatório.
- **Duas texturas:** o céu (azul-noite, ouro, ciano) para o mundo do jogo, e papel de relatório creme com grade de pontos para leitura e exercícios. Títulos em DM Serif Display, texto em IBM Plex Sans, números em IBM Plex Mono (todas servidas pelo próprio site).
- **Bancadas com cara de BI:** árvore de métricas como organograma dourado sobre o céu; o modelo estrela como uma constelação (o fato vira o astro do centro e cada dimensão ligada acende uma linha 1 → *); medida montada num painel escuro com cartão de KPI e segmentador; duplicatas com o total do painel caindo a cada linha marcada.

## Fluxo

- Primeira visita: a Owl se apresenta em três falas curtas e o cartão "Começar a jornada" leva à primeira lição (2 min). Depois, "Continuar a jornada".
- Lição em tela focada, um passo por vez, barra de progresso no topo e botão fixo embaixo. Antes das bancadas principais há uma previsão com grau de certeza. Pistas em três degraus. Pergunta errada volta no fim.
- Fim de lição: estrelas acendem em volta da Owl e duas estrelas cadentes cruzam; XP, acertos de primeira, sequência, regra para o caderno e conquista nova.
- Retorno de erro diz onde e quanto: "Com o filtro “B”, sua medida dá R$ 15,00, mas a pergunta pede R$ 13,33" (e o segmentador pula para o filtro que denunciou o erro).

## Celular e 320 px

- O céu tem um desenho próprio para tela estreita (3 colunas, observatório embaixo, balão ao lado da Owl).
- A árvore de métricas vira um índice recuado, sem rolagem lateral. As fichas da estrela ficam em duas colunas.
- Topo enxuto (só o ícone da marca), alvos de pelo menos 24 px (a maioria 40 a 48 px), nada rola de lado em 320 px (conferido pelo teste de acessibilidade).

## Pendências conhecidas

- Mundos 05 a 12 jogáveis desde dezembro de 2026, com sete bancadas novas (período, gráfico, painel, DAX, ponte, previsão e segmentar), auditadas com axe no computador, no celular e em 320 px.
- Sons são sintetizados (celesta e eco de cúpula); não há trilha musical.

## Observatório inteiro (14/12)

Pedido: nada de "monte de quadrado" embaixo do céu. A identidade agora ocupa todas as telas.

- Fundo de todas as telas: céu noturno com poeira de estrelas e anéis de carta celeste (o papel pontilhado bege saiu).
- Início: o céu sem moldura se dissolve na página; embaixo, a mesa de madeira do astrônomo com o bilhete da próxima missão preso por uma tacha, os instrumentos de latão (astrolábio = nível, luneta que se estica = XP, fases da lua = dias seguidos) e os objetos da mesa como atalhos (mapa celeste = revisão, diário = caderno, gaveta de espécimes = coleção, pergaminho com selo = certificado, bússola = já sei um pouco).
- Mundo escolhido: carta celeste de vidro escuro com moldura de latão; cada lição é uma estrela da constelação, ligadas em ordem; concluídas em ouro, a próxima pulsa com a Owl pousada, e ela voa até a nova estrela quando você avança.
- Lição, missão e páginas internas: pergaminho com moldura dupla sobre o céu; topo e rodapé em vidro escuro; botões principais em latão. A Owl fica pousada na borda das páginas (caderno, coleção, diagnóstico, certificado) com uma fala.
- Capturas: `node ferramentas/prints-telas.mjs http://localhost:8766/ pasta` (computador e celular, todas as telas).
- Acessibilidade: axe sem problemas em computador, celular e 320 px.

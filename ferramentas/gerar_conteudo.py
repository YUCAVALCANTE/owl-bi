#!/usr/bin/env python3
"""Owl.bi · conteúdo do jogo: os 12 mundos, com lições, desafios e o projeto final
(mundos 01 a 04 aqui; 05 a 08 em mundos_05_08.py; 09 a 12 e o projeto em mundos_09_12.py).

Fonte única do conteúdo jogável. Gera conteudo/mundos.json e conteudo/licoes/<id>.json:
    python3 ferramentas/gerar_conteudo.py            # grava os arquivos
    python3 ferramentas/gerar_conteudo.py --conferir # só confere se estão em dia (CI)

Uma lição tem cartões (uma ideia por tela, botão "Entendi") e exercícios (uma pergunta por tela, "Verificar").
Tipos de exercício lidos por js/jogo/licao.js:
    escolha   { pergunta, opcoes: [{texto, ok, fb}] }
    numero    { pergunta, valor, tol, unidade, erros: [{valor, fb}] }
    bancada   { pergunta, previsao?, bancada: {tipo, ...} }  (tipos em js/jogo/bancadas.js e js/jogo/bancadas-bi.js)
Bancadas de BI: dados (tabela de olhar), arvore (árvore de métricas), linhas (chave ou duplicatas), estrela (esquema
estrela como constelação) e medida (montar a medida e conferir em todos os filtros do segmentador).
Todo exercício tem pistas em três degraus (pergunta orientadora, exemplo parcial, demonstração comentada, como no GDD)
e uma explicação depois do acerto. O desafio de cada mundo é a transferência: um caso novo, sem cartões.

Didática (pesquisa de dezembro de 2026, registrada na decisão do hub):
- Kimball: modelar em quatro passos (processo de negócio, grão, dimensões, fatos), declarando o grão antes de tudo;
- guia de esquema estrela do Power BI (Microsoft Learn): fato no centro, dimensões em volta, relação 1:N e filtro que
  desce da dimensão para o fato; evitar a tabela única achatada;
- árvores de métricas e o teste da métrica de vaidade ("se cair pela metade, o que você faz diferente?");
- a missão demonstrativa do GDD (o KPI inflado: R$ 13,33 por unidade, não R$ 15) vira a lição 04.2.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "conteudo"


from conteudo_base import *  # noqa: F401,F403  (P, op, cartao, esc, num, banc, prev, erro, pistas, col, tabela, dados, classificar, ordenar...)


# ===================================================================================================
# MUNDO 01 · BRIEF (PERGUNTA)
# ===================================================================================================
l_pergunta = {
    "id": "a-pergunta-antes-do-numero", "mundo": "01", "tipo": "licao", "minutos": 2, "quem": Q_OWL,
    "titulo": P("A pergunta antes do número", "The question before the number"),
    "seo": {"slug": "pergunta-de-negocio-business-intelligence",
            "titulo": P("Pergunta de negócio em BI: comece pela decisão (aula grátis)", "Business questions in BI: start from the decision (free lesson)"),
            "descricao": P("Antes de qualquer painel, a pergunta: que decisão esse número vai mudar? Aprenda a transformar um pedido vago numa pergunta de negócio, com exercícios grátis.",
                           "Before any dashboard, the question: which decision will this number change? Learn to turn a vague request into a business question, with free exercises.")},
    "cartoes": [
        cartao(P("Bem-vinda ao **Observatório Mercúrio**! Eu sou a Owl. Aqui chegam pedidos de empresas, e o primeiro é da Padaria Lua Nova: “queremos um painel com tudo”.",
                 "Welcome to the **Mercury Observatory**! I'm Owl. Requests from companies land here, and the first one is from Lua Nova Bakery: “we want a dashboard with everything”."), quem=Q_OWL),
        cartao(P("Antes de qualquer gráfico, eu faço uma pergunta só: **que decisão esse número vai ajudar a tomar?** Um painel sem pergunta é um céu cheio de estrelas sem mapa.",
                 "Before any chart, I ask just one thing: **which decision will this number help make?** A dashboard with no question is a sky full of stars with no map."),
               titulo=P("Primeiro a decisão", "Decision first"),
               termo=(P("Pergunta de negócio", "Business question"), P("A dúvida concreta que alguém precisa responder para decidir algo. Os números vêm depois, para responder a ela.", "The concrete doubt someone needs answered to decide something. Numbers come after, to answer it."))),
        cartao(P("Eu já ia fazer vinte gráficos… Então eu pergunto à dona da padaria o que ela quer **decidir**?", "I was about to make twenty charts… So I ask the bakery owner what she wants to **decide**?"), quem=Q_LIA),
    ],
    "exercicios": [
        esc(P("A dona da padaria explica: “quero saber se vale a pena abrir aos domingos”. Qual é a **pergunta de negócio**?", "The bakery owner explains: “I want to know if it's worth opening on Sundays”. What is the **business question**?"), [
            op("Abrir aos domingos dá mais lucro do que custa?", "Does opening on Sundays bring in more profit than it costs?", True,
               "Isso: é uma dúvida que leva a uma decisão (abrir ou não).", "Right: it's a doubt that leads to a decision (open or not)."),
            op("Quantos pães a padaria vendeu aos domingos desde que abriu?", "How many loaves has the bakery sold on Sundays since the day it first opened?", False,
               "Conta pães, mas não diz se o domingo dá lucro.", "It counts loaves, but it doesn't say whether Sunday makes a profit."),
            op("Qual vai ser a cor do painel?", "What colour will the dashboard be?", False,
               "Cor é detalhe de apresentação; a pergunta vem antes.", "Colour is a presentation detail; the question comes first.")],
            pistas(("Ela quer decidir o quê?", "What does she want to decide?"),
                   ("A pergunta boa termina numa escolha: abrir ou não abrir.", "A good question ends in a choice: open or not."),
                   ("Demonstração: “vale abrir aos domingos?” vira **“abrir aos domingos dá mais lucro do que custa?”**, que dá para responder com números.", "Walkthrough: “is it worth opening on Sundays?” becomes **“does opening on Sundays bring in more profit than it costs?”**, which numbers can answer.")),
            P("A pergunta de negócio aponta para uma decisão. Agora dá para escolher os números certos.", "The business question points to a decision. Now we can pick the right numbers.")),
        esc(P("Qual número ajuda **de verdade** a responder essa pergunta?", "Which number **really** helps answer that question?"), [
            op("Lucro de um domingo: vendas menos o custo de abrir", "Profit of one Sunday: sales minus the cost of opening", True,
               "Esse número responde direto: se for positivo, vale abrir.", "This number answers directly: if it's positive, it's worth opening."),
            op("Seguidores da padaria nas redes sociais", "The bakery's social media followers", False,
               "Seguidores não mudam a conta de abrir ou não no domingo.", "Followers don't change the maths of opening on Sunday or not."),
            op("Total de pães vendidos aos domingos em toda a história", "Total loaves ever sold on Sundays in the bakery's history", False,
               "Já separa os domingos, mas não mostra os custos.", "It already separates Sundays, but it doesn't show the costs.")],
            pistas(("O que precisa ser verdade para valer a pena abrir?", "What must be true for opening to be worth it?"),
                   ("Pense em entrada e saída de dinheiro no domingo.", "Think about money coming in and going out on Sunday."),
                   ("Demonstração: vale a pena se as vendas do domingo forem maiores que o custo extra. Esse número é o **lucro do domingo**.", "Walkthrough: it's worth it if Sunday sales exceed the extra cost. That number is **Sunday profit**.")),
            P("Um bom indicador mudaria a decisão se fosse diferente.", "A good indicator would change the decision if it were different.")),
        banc(P("A Lia trouxe uma lista de números. Separe os que **ajudam a decidir** sobre os domingos dos que **não mudam a decisão**.", "Lia brought a list of numbers. Separate the ones that **help decide** about Sundays from the ones that **don't change the decision**."),
             classificar([
                 (P("Vendas médias num domingo de teste", "Average sales on a trial Sunday"), "ajuda", None),
                 (P("Custo extra com a equipe no domingo", "Extra staff cost on Sunday"), "ajuda", None),
                 (P("Curtidas na foto do bolo de domingo", "Likes on the Sunday cake photo"), "nao", P("Curtidas não pagam a equipe do domingo.", "Likes don't pay the Sunday staff.")),
                 (P("Quantos anos a padaria tem", "How old the bakery is"), "nao", P("A idade da padaria não muda a conta do domingo.", "The bakery's age doesn't change the Sunday maths.")),
             ], SIM_NAO),
             pistas(("Para cada número, pergunte: se ele mudasse, a decisão mudaria?", "For each number, ask: if it changed, would the decision change?"),
                    ("Vendas e custos entram na conta do lucro; o resto é curiosidade.", "Sales and costs go into the profit maths; the rest is curiosity."),
                    ("Demonstração: **vendas** e **custo extra** ajudam a decidir; curtidas e idade da padaria não mudam nada.", "Walkthrough: **sales** and **extra cost** help decide; likes and the bakery's age change nothing.")),
             P("Pronto: você já filtra números pela decisão que eles ajudam a tomar.", "Done: you already filter numbers by the decision they help make."), quem=Q_LIA),
    ],
    "diario": P("Antes do número, a pergunta: **que decisão ele vai mudar?**", "Before the number, the question: **which decision will it change?**"),
}

l_vaidade = {
    "id": "metrica-de-vaidade", "mundo": "01", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Métrica de vaidade", "Vanity metrics"),
    "seo": {"slug": "metrica-de-vaidade-vs-metrica-acionavel",
            "titulo": P("Métrica de vaidade vs. métrica acionável: como diferenciar (aula grátis)", "Vanity vs. actionable metrics: how to tell them apart (free lesson)"),
            "descricao": P("Seguidores e totais acumulados enganam. Aprenda o teste da métrica de vaidade e troque números bonitos por indicadores que guiam decisões, com exercícios grátis.",
                           "Followers and all-time totals mislead. Learn the vanity-metric test and swap pretty numbers for indicators that guide decisions, with free exercises.")},
    "cartoes": [
        cartao(P("Tem número que só sobe e deixa todo mundo feliz: total de visitas, seguidores, downloads acumulados. Bonito no painel, mas não diz **o que fazer**. É a **métrica de vaidade**.",
                 "Some numbers only go up and make everyone happy: total visits, followers, all-time downloads. Pretty on a dashboard, but they don't say **what to do**. That's a **vanity metric**."),
               titulo=P("O número que só sobe", "The number that only goes up"),
               termo=(P("Métrica de vaidade", "Vanity metric"), P("Número que impressiona mas não orienta nenhuma ação. Costuma ser um total acumulado.", "A number that impresses but guides no action. Often an all-time total."))),
        cartao(P("O teste que eu uso: **se esse número caísse pela metade, o que eu faria diferente?** Se a resposta é “nada”, é vaidade. A métrica **acionável** liga causa e efeito, e quase sempre é uma taxa ou um valor por período.",
                 "The test I use: **if this number dropped by half, what would I do differently?** If the answer is “nothing”, it's vanity. An **actionable** metric links cause and effect, and is almost always a rate or a value per period."),
               titulo=P("O teste da metade", "The half test"),
               termo=(P("Métrica acionável", "Actionable metric"), P("Número que, se mudar, muda uma decisão. Exemplo: taxa de conversão por semana.", "A number that, if it changes, changes a decision. Example: weekly conversion rate."))),
        cartao(P("Toda vez que me mostram um total acumulado, eu pergunto: **comparado com o quê?**", "Every time someone shows me an all-time total, I ask: **compared to what?**"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Separe as métricas de **vaidade** das **acionáveis**.", "Separate the **vanity** metrics from the **actionable** ones."),
             classificar([
                 (P("Total de visitas desde a inauguração", "Total visits since opening"), "vaidade", P("É acumulado: nunca cai, então não avisa quando algo piora.", "It's cumulative: it never falls, so it never warns you when something gets worse.")),
                 (P("Taxa de visitas que viram pedido, por semana", "Weekly rate of visits that turn into orders"), "acao", P("Se cair, você investiga o site ou o preço: é acionável.", "If it drops, you check the website or the price: it's actionable.")),
                 (P("Seguidores nas redes", "Social media followers"), "vaidade", P("Seguidores sobem sem que ninguém compre nada.", "Followers grow without anyone buying anything.")),
                 (P("Clientes que voltaram em 30 dias (%)", "Customers who came back within 30 days (%)"), "acao", P("Mede se as pessoas gostaram a ponto de voltar.", "It measures whether people liked it enough to come back.")),
                 (P("Pedidos atrasados por semana", "Late orders per week"), "acao", P("Se sobe, você mexe na entrega: é acionável.", "If it rises, you fix delivery: it's actionable.")),
             ], VAIDADE),
             pistas(("Aplique o teste da metade em cada uma.", "Apply the half test to each one."),
                     ("Totais acumulados e seguidores quase sempre são vaidade; taxas por período quase sempre são acionáveis.", "All-time totals and followers are almost always vanity; rates per period are almost always actionable."),
                     ("Demonstração: **total de visitas** e **seguidores** são vaidade; **conversão semanal**, **clientes que voltaram** e **pedidos atrasados** são acionáveis.", "Walkthrough: **total visits** and **followers** are vanity; **weekly conversion**, **returning customers** and **late orders** are actionable.")),
             P("Taxa ou valor por período costuma ser acionável; total acumulado costuma ser vaidade.", "A rate or value per period is usually actionable; an all-time total is usually vanity.")),
        esc(P("Eu adorei: nossos **downloads acumulados** só sobem! O app está ótimo, né?", "I love it: our **all-time downloads** keep going up! The app is doing great, right?"), [
            op("Não dá para saber: um acumulado nunca cai, então não mostra se este mês foi bom ou ruim", "Can't tell: a cumulative total never falls, so it doesn't show whether this month was good or bad", True,
               "Exato. Compare downloads por mês, ou quantos usam o app de verdade.", "Exactly. Compare downloads per month, or how many people actually use the app."),
            op("Sim: se o número total de downloads sobe todo mês, é porque cada vez mais gente está gostando do app", "Yes: if the total number of downloads goes up every month, it's because more and more people like the app", False,
               "Um acumulado sobe até num mês péssimo, com um download só.", "A cumulative total rises even in a terrible month with a single download."),
            op("Não, porque downloads são sempre números falsos", "No, because downloads are always fake numbers", False,
               "Os números podem ser verdadeiros; o problema é que o acumulado não compara nada.", "The numbers can be real; the problem is that the total compares nothing.")],
            pistas(("Um acumulado pode cair?", "Can a cumulative total go down?"),
                   ("Se nunca cai, ele avisaria um mês ruim?", "If it never falls, would it warn you about a bad month?"),
                   ("Demonstração: 10.000 downloads em janeiro e 10.010 em fevereiro: o acumulado subiu, mas fevereiro teve só 10. **Acumulado não compara.**", "Walkthrough: 10,000 downloads in January and 10,010 in February: the total went up, but February had only 10. **Totals don't compare.**")),
            P("Para avaliar, compare períodos: por mês, por semana, contra a meta.", "To evaluate, compare periods: per month, per week, against the goal."), quem=Q_LIA),
        esc(P("Como transformar “**total de visitas ao site**” numa métrica acionável?", "How do you turn “**total website visits**” into an actionable metric?"), [
            op("Porcentagem das visitas que viraram pedido, por semana", "Percentage of visits that became orders, per week", True,
               "Agora o número cai quando o site atrapalha, e isso pede uma ação.", "Now the number falls when the website gets in the way, and that calls for action."),
            op("Total de visitas em letras maiores, no topo do painel", "Total visits in bigger letters, at the top of the dashboard", False,
               "Tamanho não muda o que o número diz.", "Size doesn't change what the number says."),
            op("Total de visitas somado com o de seguidores", "Total visits added to followers", False,
               "Somar duas vaidades dá uma vaidade maior.", "Adding two vanities gives a bigger vanity.")],
            pistas(("O que transforma um total em algo que pode piorar?", "What turns a total into something that can get worse?"),
                   ("Divida por algo e olhe por período.", "Divide it by something and look per period."),
                   ("Demonstração: visitas → **pedidos ÷ visitas, por semana**. Se cair de 5% para 3%, você sabe que precisa agir.", "Walkthrough: visits → **orders ÷ visits, per week**. If it drops from 5% to 3%, you know you need to act.")),
            P("Uma razão por período transforma um número bonito num sinal de ação.", "A ratio per period turns a pretty number into a signal for action.")),
    ],
    "diario": P("Teste da metade: se o número caísse pela metade, o que você faria diferente? Se nada, é **vaidade**.", "Half test: if the number dropped by half, what would you do differently? If nothing, it's **vanity**."),
}

ARV_RECEITA = {
    "tipo": "arvore", "op": "×",
    "raiz": {"texto": P("**Receita** da semana", "Weekly **revenue**"), "filhos": [
        {"vaga": "v1", "filhos": [{"texto": P("Visitas", "Visits")}, {"vaga": "v3"}]},
        {"vaga": "v2"}]},
    "opcoes": [{"id": "pedidos", "texto": P("Pedidos", "Orders")},
               {"id": "ticket", "texto": P("Ticket médio", "Average order value"), "fb": P("O ticket médio multiplica os pedidos para dar a receita.", "Average order value multiplies orders to give revenue.")},
               {"id": "conversao", "texto": P("Taxa de conversão", "Conversion rate"), "fb": P("A conversão multiplica as visitas para dar os pedidos.", "Conversion multiplies visits to give orders.")},
               {"id": "seguidores", "texto": P("Seguidores", "Followers"), "fb": P("Seguidores não entram na conta da receita: é a métrica de vaidade da lista.", "Followers aren't part of the revenue maths: that's the vanity metric in the list.")}],
    "solucao": {"v1": "pedidos", "v2": "ticket", "v3": "conversao"},
    "ok": P("Receita = Pedidos × Ticket médio, e Pedidos = Visitas × Conversão. Cada ramo é uma alavanca.", "Revenue = Orders × Average order value, and Orders = Visits × Conversion. Each branch is a lever."),
}

l_arvore = {
    "id": "a-arvore-de-metricas", "mundo": "01", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("A árvore de métricas", "The metric tree"),
    "seo": {"slug": "arvore-de-metricas-kpi",
            "titulo": P("Árvore de métricas: como desdobrar um KPI (aula grátis)", "Metric tree: how to break down a KPI (free lesson)"),
            "descricao": P("Receita = pedidos × ticket médio; pedidos = visitas × conversão. Monte uma árvore de métricas e descubra qual alavanca mexer, praticando grátis e do zero.",
                           "Revenue = orders × average order value; orders = visits × conversion. Build a metric tree and find which lever to pull, practising for free from zero.")},
    "cartoes": [
        cartao(P("Um objetivo grande, como a **receita**, é feito de pedaços menores. Receita = **pedidos × ticket médio**. E pedidos = **visitas × taxa de conversão**.",
                 "A big goal, like **revenue**, is made of smaller pieces. Revenue = **orders × average order value**. And orders = **visits × conversion rate**."),
               titulo=P("Do grande para o pequeno", "From big to small"),
               termo=(P("Árvore de métricas", "Metric tree"), P("Desenho que desdobra o indicador principal nas métricas que o formam, como galhos de uma árvore.", "A diagram that breaks the main indicator down into the metrics that make it up, like branches of a tree.")),
               formula=P("Receita = Pedidos × Ticket médio", "Revenue = Orders × Average order value")),
        cartao(P("A árvore mostra **onde mexer**. Se a receita caiu, você desce pelos galhos: foram menos visitas? Menos conversão? Pedidos mais baratos? Cada galho é uma alavanca com dono.",
                 "The tree shows **where to act**. If revenue fell, you go down the branches: fewer visits? Less conversion? Cheaper orders? Each branch is a lever with an owner."),
               titulo=P("Galhos são alavancas", "Branches are levers"),
               termo=(P("Ticket médio", "Average order value"), P("Quanto cada pedido vale, em média: receita ÷ número de pedidos.", "How much each order is worth on average: revenue ÷ number of orders."))),
    ],
    "exercicios": [
        num(P("A loja online da padaria teve **2.000 visitas** na semana e **5%** viraram pedido. Quantos pedidos?", "The bakery's online shop had **2,000 visits** this week and **5%** turned into orders. How many orders?"),
            100, pistas(("Pedidos = visitas × conversão.", "Orders = visits × conversion."),
                        ("5% é o mesmo que 0,05.", "5% is the same as 0.05."),
                        ("Demonstração: 2.000 × 0,05 = **100** pedidos.", "Walkthrough: 2,000 × 0.05 = **100** orders.")),
            P("2.000 visitas × 5% = 100 pedidos.", "2,000 visits × 5% = 100 orders."),
            erros=[erro(10000, "Você multiplicou por 5 em vez de 5%. Cinco por cento é 0,05.", "You multiplied by 5 instead of 5%. Five percent is 0.05."),
                   erro(400, "Essa seria uma divisão. A conversão multiplica as visitas.", "That would be a division. Conversion multiplies the visits.")], unidade=P("pedidos", "orders")),
        num(P("Esses **100 pedidos** tiveram ticket médio de **R$ 30**. Qual foi a receita da semana?", "Those **100 orders** had an average order value of **$30**. What was the week's revenue?"),
            3000, pistas(("Receita = pedidos × ticket médio.", "Revenue = orders × average order value."),
                         ("Multiplique 100 por 30.", "Multiply 100 by 30."),
                         ("Demonstração: 100 × 30 = **3.000**.", "Walkthrough: 100 × 30 = **3,000**.")),
            P("Receita = 100 × R$ 30 = R$ 3.000.", "Revenue = 100 × $30 = $3,000."), unidade=P("R$", "$")),
        banc(P("Complete a árvore da receita da padaria.", "Complete the bakery's revenue tree."), ARV_RECEITA,
             pistas(("O que, multiplicado pelo ticket médio, dá a receita?", "What, multiplied by average order value, gives revenue?"),
                    ("Embaixo de Pedidos ficam Visitas e o que transforma visita em pedido.", "Under Orders go Visits and what turns a visit into an order."),
                    ("Demonstração: Receita → **Pedidos** × **Ticket médio**; Pedidos → Visitas × **Taxa de conversão**. Seguidores ficam de fora.", "Walkthrough: Revenue → **Orders** × **Average order value**; Orders → Visits × **Conversion rate**. Followers stay out.")),
             P("Com a árvore, uma queda na receita vira uma pergunta precisa: qual galho caiu?", "With the tree, a drop in revenue becomes a precise question: which branch fell?"),
             previsao=prev(P("Se a conversão cair de 5% para 4% (e o resto ficar igual), a receita…", "If conversion drops from 5% to 4% (and everything else stays the same), revenue…"),
                           [P("cai 20%", "falls 20%"), P("cai 1%", "falls 1%"), P("não muda", "doesn't change")], 0,
                           P("4 é 80% de 5: os pedidos caem 20%, e a receita cai junto, porque tudo se multiplica.", "4 is 80% of 5: orders fall 20%, and revenue falls with them, because everything multiplies."))),
        esc(P("A receita caiu este mês. Com a árvore na mão, onde você olha **primeiro**?", "Revenue fell this month. With the tree in hand, where do you look **first**?"), [
            op("Nos dois galhos de cima: caíram os pedidos ou o ticket médio?", "At the two top branches: did orders or average order value fall?", True,
               "Isso: desça galho por galho até achar o que mudou.", "Right: go down branch by branch until you find what changed."),
            op("No número de seguidores", "At the number of followers", False,
               "Seguidores nem estão na árvore da receita.", "Followers aren't even in the revenue tree."),
            op("Em todos os números ao mesmo tempo", "At every number at the same time", False,
               "A árvore existe para não precisar olhar tudo de uma vez.", "The tree exists so you don't have to look at everything at once.")],
            pistas(("A árvore vai do geral para o específico.", "The tree goes from general to specific."),
                   ("Comece pelos galhos logo abaixo da receita.", "Start with the branches right below revenue."),
                   ("Demonstração: receita caiu → pedidos caíram? Se sim, desça: visitas ou conversão? **Um nível por vez.**", "Walkthrough: revenue fell → did orders fall? If so, go down: visits or conversion? **One level at a time.**")),
            P("Desça a árvore um nível por vez: a causa aparece rápido.", "Go down the tree one level at a time: the cause shows up fast.")),
    ],
    "diario": P("Receita = Pedidos × Ticket médio; Pedidos = Visitas × Conversão. A árvore mostra **onde mexer**.", "Revenue = Orders × Average order value; Orders = Visits × Conversion. The tree shows **where to act**."),
}

l_objetivo = {
    "id": "objetivo-mensuravel", "mundo": "01", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Objetivo mensurável", "A measurable goal"),
    "seo": {"slug": "objetivo-mensuravel-meta-kpi",
            "titulo": P("Como escrever um objetivo mensurável com KPI e meta (aula grátis)", "How to write a measurable goal with a KPI and target (free lesson)"),
            "descricao": P("“Vender mais” não se mede. Aprenda a escrever objetivos com métrica, ponto de partida, meta e prazo, do jeito que um painel consegue acompanhar. Grátis e do zero.",
                           "“Sell more” can't be measured. Learn to write goals with a metric, a baseline, a target and a deadline, the way a dashboard can track. Free and from zero.")},
    "cartoes": [
        cartao(P("“Queremos vender mais” não cabe num painel: mais quanto, comparado com quando, até quando? Um **objetivo mensurável** tem quatro peças: **métrica**, **de onde parte**, **aonde quer chegar** e **até quando**.",
                 "“We want to sell more” doesn't fit on a dashboard: more by how much, compared to when, by when? A **measurable goal** has four pieces: **metric**, **starting point**, **target** and **deadline**."),
               titulo=P("Quatro peças", "Four pieces"),
               termo=(P("Objetivo mensurável", "Measurable goal"), P("Métrica + ponto de partida + meta + prazo. Exemplo: recompra de 20% para 25% até junho.", "Metric + starting point + target + deadline. Example: repeat purchase from 20% to 25% by June."))),
        cartao(P("Exemplo da Lua Nova: **aumentar a taxa de recompra de 20% para 25% até junho**. Agora todo mundo sabe o que conta como sucesso, e o painel só precisa mostrar esse caminho.",
                 "Lua Nova example: **raise the repeat-purchase rate from 20% to 25% by June**. Now everyone knows what counts as success, and the dashboard only needs to show that path."),
               titulo=P("Um exemplo inteiro", "A complete example"),
               termo=(P("Linha de base", "Baseline"), P("O valor de hoje, de onde a meta parte. Sem ela, “10% a mais” não quer dizer nada.", "Today's value, where the target starts from. Without it, “10% more” means nothing."))),
    ],
    "exercicios": [
        esc(P("Qual destes é um objetivo **mensurável**?", "Which of these is a **measurable** goal?"), [
            op("Reduzir o tempo médio de entrega de 50 para 40 minutos até março", "Cut average delivery time from 50 to 40 minutes by March", True,
               "Tem métrica, ponto de partida, meta e prazo.", "It has a metric, a starting point, a target and a deadline."),
            op("Melhorar bastante a experiência do cliente em todas as entregas", "Greatly improve the customer experience across all of the deliveries", False,
               "Bonito, mas como saber se melhorou? Falta a métrica.", "Nice, but how would you know it improved? The metric is missing."),
            op("Ser a melhor padaria do bairro", "Be the best bakery in the neighbourhood", False,
               "“Melhor” em quê, medido como, até quando?", "“Best” at what, measured how, by when?")],
            pistas(("Procure as quatro peças: métrica, partida, meta e prazo.", "Look for the four pieces: metric, start, target, deadline."),
                   ("Qual frase tem números e uma data?", "Which sentence has numbers and a date?"),
                   ("Demonstração: “tempo médio de entrega” (métrica), “50” (partida), “40” (meta), “março” (prazo): **as quatro estão lá**.", "Walkthrough: “average delivery time” (metric), “50” (start), “40” (target), “March” (deadline): **all four are there**.")),
            P("Métrica, partida, meta e prazo: com as quatro, dá para acompanhar no painel.", "Metric, start, target and deadline: with all four, a dashboard can track it.")),
        banc(P("Monte o objetivo da Lua Nova na ordem certa.", "Put Lua Nova's goal in the right order."),
             ordenar([P("Aumentar", "Raise"), P("a taxa de recompra", "the repeat-purchase rate"), P("de 20%", "from 20%"), P("para 25%", "to 25%"), P("até junho", "by June")], [3, 1, 4, 0, 2]),
             pistas(("Comece pelo verbo.", "Start with the verb."),
                    ("Depois vem a métrica, e então de onde parte e aonde chega.", "Then comes the metric, then where it starts and where it ends."),
                    ("Demonstração: **Aumentar · a taxa de recompra · de 20% · para 25% · até junho**.", "Walkthrough: **Raise · the repeat-purchase rate · from 20% · to 25% · by June**.")),
             P("Verbo, métrica, partida, meta e prazo: a receita de um objetivo que se mede.", "Verb, metric, start, target and deadline: the recipe for a goal you can measure.")),
        esc(P("O diretor escreveu: “aumentar as vendas em 10%”. O que ainda falta?", "The director wrote: “increase sales by 10%”. What's still missing?"), [
            op("A linha de base e o prazo: 10% a mais do que quando, e até quando?", "The baseline and the deadline: 10% more than when, and by when?", True,
               "Isso. “10% a mais que o mesmo trimestre do ano passado, até dezembro” já dá para medir.", "Right. “10% more than the same quarter last year, by December” can be measured."),
            op("Nada: ele já diz o que vai mudar e quanto, e isso basta para medir", "Nothing: it already says what will change and by how much, enough to measure", False,
               "Sem partida e prazo, qualquer número pode virar sucesso.", "Without a start and a deadline, any number can be called a success."),
            op("Um gráfico de pizza", "A pie chart", False,
               "O gráfico vem depois. Primeiro o objetivo precisa ficar completo.", "The chart comes later. First the goal must be complete.")],
            pistas(("Compare com as quatro peças.", "Compare it with the four pieces."),
                   ("Tem métrica (vendas) e meta (+10%). E o resto?", "It has a metric (sales) and a target (+10%). And the rest?"),
                   ("Demonstração: faltam **a base** (comparado com qual período?) e **o prazo** (até quando?).", "Walkthrough: missing **the baseline** (compared with which period?) and **the deadline** (by when?).")),
            P("Comparado com quê e até quando: sem isso, a meta escorrega.", "Compared to what and by when: without that, the target slips."), quem=Q_OTAVIO),
    ],
    "diario": P("Objetivo mensurável = **métrica + partida + meta + prazo**.", "Measurable goal = **metric + start + target + deadline**."),
}

d_brief = {
    "id": "desafio-livraria-orbita", "mundo": "01", "tipo": "desafio", "minutos": 6, "quem": Q_OWL,
    "titulo": P("Desafio: a Livraria Órbita", "Challenge: Orbit Bookshop"),
    "exercicios": [
        esc(P("Novo pedido no observatório. A Livraria Órbita escreve: “queremos mais gente lendo, façam um painel”. Qual é a melhor **pergunta de negócio**?", "New request at the observatory. Orbit Bookshop writes: “we want more people reading, make a dashboard”. What's the best **business question**?"), [
            op("O clube de leitura está trazendo leitores que voltam todo mês?", "Is the reading club bringing in readers who come back every month?", True,
               "Ela leva a uma decisão: manter, mudar ou ampliar o clube.", "It leads to a decision: keep, change or expand the club."),
            op("Quantos livros existem no mundo?", "How many books exist in the world?", False,
               "Curioso, mas nada que a livraria possa decidir.", "Curious, but nothing the bookshop can decide on."),
            op("Quantas pessoas curtiram a página da livraria nas redes este mês?", "How many people liked the bookshop's page on social media this month?", False,
               "Curtir não é ler: é métrica de vaidade.", "Liking isn't reading: it's a vanity metric.")],
            pistas(("Qual pergunta termina numa escolha da livraria?", "Which question ends in a choice the bookshop can make?"),
                   ("Ler mais tem a ver com pessoas que voltam para pegar livros.", "Reading more is about people who come back for books."),
                   ("Demonstração: **“o clube traz leitores que voltam?”** leva a manter ou mudar o clube. As outras não mudam nada.", "Walkthrough: **“does the club bring readers who come back?”** leads to keeping or changing the club. The others change nothing.")),
            P("A pergunta certa já aponta para o indicador: leitores que voltam.", "The right question already points to the indicator: returning readers.")),
        banc(P("Separe as métricas da livraria em **vaidade** e **acionáveis**.", "Sort the bookshop's metrics into **vanity** and **actionable**."),
             classificar([
                 (P("Livros cadastrados no acervo desde a fundação", "Books catalogued since the bookshop was founded"), "vaidade", P("O acervo só cresce; não diz se alguém está lendo.", "The catalogue only grows; it doesn't say whether anyone is reading.")),
                 (P("Leitores que voltaram no mês (%)", "Readers who came back this month (%)"), "acao", None),
                 (P("Livros emprestados por leitor ativo, por mês", "Books borrowed per active reader, per month"), "acao", None),
                 (P("Curtidas na página", "Page likes"), "vaidade", P("Curtidas não emprestam livros.", "Likes don't borrow books.")),
             ], VAIDADE),
             pistas(("Teste da metade em cada uma.", "Half test on each one."),
                    ("O que é acumulado, e o que é taxa por mês?", "What's cumulative, and what's a monthly rate?"),
                    ("Demonstração: **acervo** e **curtidas** são vaidade; **leitores que voltaram** e **livros por leitor** são acionáveis.", "Walkthrough: **catalogue** and **likes** are vanity; **returning readers** and **books per reader** are actionable.")),
             P("Totais e curtidas impressionam; taxas por mês orientam.", "Totals and likes impress; monthly rates guide.")),
        banc(P("Monte a árvore de **livros emprestados por mês**. Repare que um dos galhos **soma** em vez de multiplicar.", "Build the tree for **books borrowed per month**. Notice that one branch **adds up** instead of multiplying."),
             {"tipo": "arvore", "op": "×",
              "raiz": {"texto": P("**Livros emprestados** no mês", "**Books borrowed** this month"), "filhos": [
                  {"vaga": "v1", "op": "+", "filhos": [{"vaga": "v3"}, {"texto": P("Leitores novos", "New readers")}]},
                  {"vaga": "v2"}]},
              "opcoes": [{"id": "ativos", "texto": P("Leitores ativos no mês", "Active readers this month")},
                         {"id": "porleitor", "texto": P("Livros por leitor", "Books per reader"), "fb": P("Livros por leitor multiplica os leitores ativos.", "Books per reader multiplies the active readers.")},
                         {"id": "voltaram", "texto": P("Leitores que voltaram", "Returning readers"), "fb": P("Quem voltou soma com os novos para dar os ativos.", "Returning readers add to new ones to give the active readers.")},
                         {"id": "curtidas", "texto": P("Curtidas na página", "Page likes"), "fb": P("Curtidas não entram na conta dos empréstimos.", "Likes don't enter the loans maths.")}],
              "solucao": {"v1": "ativos", "v2": "porleitor", "v3": "voltaram"}},
             pistas(("Livros emprestados = quantas pessoas × quantos livros cada uma.", "Books borrowed = how many people × how many books each."),
                    ("Leitores ativos são os que voltaram mais os novos.", "Active readers are the returning ones plus the new ones."),
                    ("Demonstração: Livros → **Leitores ativos** × **Livros por leitor**; Leitores ativos → **Leitores que voltaram** + Leitores novos.", "Walkthrough: Books → **Active readers** × **Books per reader**; Active readers → **Returning readers** + New readers.")),
             P("Árvores misturam multiplicação e soma: o importante é que cada galho componha o de cima.", "Trees mix multiplication and addition: what matters is that each branch builds the one above.")),
        esc(P("Qual objetivo a livraria deve assumir?", "Which goal should the bookshop adopt?"), [
            op("Aumentar os leitores que voltam de 30% para 40% do total até o fim do semestre", "Raise returning readers from 30% to 40% of the total by the end of the semester", True,
               "Métrica acionável, partida, meta e prazo. Perfeito.", "Actionable metric, start, target and deadline. Perfect."),
            op("Chegar a 10 mil curtidas na página da livraria antes do fim do semestre, com posts diários", "Reach 10,000 likes on the bookshop's page before the end of the semester, with daily posts", False,
               "Tem número, mas a métrica é de vaidade.", "It has a number, but the metric is vanity."),
            op("Fazer as pessoas lerem mais", "Get people to read more", False,
               "É o desejo, não um objetivo que se mede.", "That's the wish, not a goal you can measure.")],
            pistas(("Lembre das quatro peças.", "Remember the four pieces."),
                   ("A métrica também precisa ser acionável.", "The metric also has to be actionable."),
                   ("Demonstração: **leitores que voltam, de 30% para 40%, até o fim do semestre**: acionável e completo.", "Walkthrough: **returning readers, from 30% to 40%, by the end of the semester**: actionable and complete.")),
            P("Pergunta, métricas acionáveis, árvore e objetivo: o briefing está pronto para virar dados.", "Question, actionable metrics, tree and goal: the brief is ready to become data."), quem=Q_OTAVIO),
    ],
    "diario": P("Briefing completo: pergunta de negócio → métricas acionáveis → árvore → objetivo mensurável.", "Complete brief: business question → actionable metrics → tree → measurable goal."),
}

# ===================================================================================================
# MUNDO 02 · DATA (DADOS)
# ===================================================================================================
T_ITENS = tabela(P("Itens vendidos", "Items sold"),
                 [col("pedido", "Pedido", "Order"), col("item", "Item", "Item"), col("qtd", "Qtd", "Qty", "num"), col("valor", "Valor", "Amount", "moeda")],
                 [["101", P("Pão francês", "French roll"), 10, 8.0], ["101", P("Café", "Coffee"), 1, 12.0], ["102", P("Bolo de fubá", "Cornmeal cake"), 1, 25.0],
                  ["103", P("Pão francês", "French roll"), 6, 4.8], ["103", P("Sonho", "Custard doughnut"), 2, 9.0], ["104", P("Café", "Coffee"), 2, 24.0]])

l_linha = {
    "id": "o-que-e-uma-linha", "mundo": "02", "tipo": "licao", "minutos": 3, "quem": Q_OWL,
    "titulo": P("O que é uma linha?", "What is a row?"),
    "seo": {"slug": "grao-da-tabela-granularidade-dados",
            "titulo": P("Grão da tabela (granularidade): o que cada linha representa (aula grátis)", "Table grain (granularity): what each row represents (free lesson)"),
            "descricao": P("Antes de somar, descubra o grão: cada linha é uma venda, um item ou um dia? Entenda granularidade de dados com exercícios grátis, sem programar.",
                           "Before adding things up, find the grain: is each row a sale, an item or a day? Understand data granularity with free exercises, no coding.")},
    "cartoes": [
        cartao(P("Antes de somar qualquer coisa, eu pergunto à tabela: **o que cada linha representa?** Uma venda? Um item de uma venda? Um dia de uma loja? Essa resposta é o **grão**.",
                 "Before adding anything up, I ask the table: **what does each row represent?** A sale? One item of a sale? One day of one store? That answer is the **grain**."),
               titulo=P("Uma linha é o quê?", "A row is what?"),
               termo=(P("Grão", "Grain"), P("O que uma linha da tabela representa. Exemplo: “um item de um pedido”.", "What one row of the table represents. Example: “one item of an order”."))),
        cartao(P("Olhe o pedido **101**: ele aparece em duas linhas, uma para o pão e outra para o café. Então aqui cada linha é **um item de um pedido**, não um pedido inteiro.",
                 "Look at order **101**: it appears on two rows, one for the roll and one for the coffee. So here each row is **one item of an order**, not a whole order."),
               titulo=P("O pedido que aparece duas vezes", "The order that appears twice"), bancada=dados(T_ITENS)),
    ],
    "exercicios": [
        esc(P("Nesta tabela, cada linha é…", "In this table, each row is…"), [
            op("um item de um pedido", "one item of an order", True, "Isso: o mesmo pedido pode ocupar várias linhas.", "Right: the same order can take several rows."),
            op("um pedido inteiro", "a whole order", False, "O pedido 101 aparece em duas linhas, então a linha é menor que o pedido.", "Order 101 appears on two rows, so a row is smaller than an order."),
            op("um dia de vendas", "a day of sales", False, "Não há coluna de data, e os pedidos aparecem separados.", "There's no date column, and orders appear separately.")],
            pistas(("Procure um pedido que se repete.", "Look for an order that repeats."),
                   ("Se o mesmo pedido aparece duas vezes, o que muda entre as linhas?", "If the same order appears twice, what changes between the rows?"),
                   ("Demonstração: o 101 tem uma linha para o pão e outra para o café: **cada linha é um item de um pedido**.", "Walkthrough: 101 has one row for the roll and one for the coffee: **each row is one item of an order**.")),
            P("O grão é a primeira coisa a descobrir numa tabela nova.", "The grain is the first thing to find out in a new table."), bancada=dados(T_ITENS)),
        num(P("Quantos **pedidos** diferentes existem nesta tabela?", "How many different **orders** are in this table?"), 4,
            pistas(("Não conte as linhas: conte os números de pedido diferentes.", "Don't count rows: count the distinct order numbers."),
                   ("Os números são 101, 102, 103 e…", "The numbers are 101, 102, 103 and…"),
                   ("Demonstração: 101, 102, 103 e 104 = **4 pedidos**, em 6 linhas.", "Walkthrough: 101, 102, 103 and 104 = **4 orders**, in 6 rows.")),
            P("6 linhas, 4 pedidos. Contar linhas aqui daria pedidos a mais.", "6 rows, 4 orders. Counting rows here would overstate orders."),
            erros=[erro(6, "6 é o número de linhas. Os pedidos 101 e 103 têm duas linhas cada.", "6 is the number of rows. Orders 101 and 103 have two rows each.")],
            unidade=P("pedidos", "orders"), bancada=dados(T_ITENS)),
        esc(P("A Lia somou a coluna **Valor** e disse que é a receita desses pedidos. Está certo?", "Lia added up the **Amount** column and said it's the revenue of these orders. Is she right?"), [
            op("Sim: cada linha é um item com o seu valor, e somar os itens dá a receita", "Yes: each row is an item with its amount, and adding the items gives revenue", True,
               "Isso. O grão de item permite somar valores; contar pedidos é que pede cuidado.", "Right. An item grain lets you add amounts; counting orders is what needs care."),
            op("Não: cada pedido só pode entrar uma vez, então é preciso somar uma linha de cada um", "No: each order can only count once, so you should add up just one row from each of them", False,
               "Assim você perderia o café do pedido 101.", "That way you'd lose the coffee in order 101."),
            op("Não: valores nunca podem ser somados", "No: amounts can never be added", False,
               "Valores podem, sim, ser somados quando cada linha é uma parte diferente.", "Amounts can be added when each row is a different part.")],
            pistas(("Cada linha tem um valor diferente de algo diferente?", "Does each row have an amount for something different?"),
                   ("Pense no pedido 101: pão (R$ 8) e café (R$ 12).", "Think of order 101: roll ($8) and coffee ($12)."),
                   ("Demonstração: pedido 101 = 8 + 12 = 20. Somar todas as linhas dá a receita de todos os itens: **pode somar**.", "Walkthrough: order 101 = 8 + 12 = 20. Adding all rows gives the revenue of every item: **you can add**.")),
            P("Com o grão claro, você sabe o que pode somar e o que precisa contar diferente.", "With a clear grain, you know what can be added and what must be counted differently."), quem=Q_LIA),
    ],
    "diario": P("**Grão** = o que uma linha representa. Descubra antes de somar ou contar.", "**Grain** = what a row represents. Find it before adding or counting."),
}

T_CLIENTES = tabela(P("Clientes", "Customers"),
                    [col("id", "ClienteId", "CustomerId"), col("nome", "Nome", "Name"), col("cidade", "Cidade", "City"), col("desde", "Cliente desde", "Customer since", "ano")],
                    [["C01", "Ana Souza", "Recife", 2023], ["C02", "Bruno Lima", "Natal", 2024], ["C03", "Ana Souza", "Recife", 2024],
                     ["C04", "Carla Dias", "Natal", 2025], ["C05", "Diego Rocha", "Recife", 2023]])
T_PRODUTOS = tabela(P("Produtos", "Products"),
                    [col("produto", "Produto", "Product"), col("codigo", "Código", "Code"), col("categoria", "Categoria", "Category"), col("preco", "Preço", "Price", "moeda")],
                    [[P("Pão francês", "French roll"), "P-01", P("Pães", "Breads"), 0.8], [P("Sonho", "Custard doughnut"), "P-02", P("Doces", "Sweets"), 4.5],
                     [P("Bolo de fubá", "Cornmeal cake"), "P-03", P("Doces", "Sweets"), 25.0], [P("Café", "Coffee"), "P-04", P("Bebidas", "Drinks"), 12.0]])

l_chaves = {
    "id": "chaves", "mundo": "02", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Chaves", "Keys"),
    "seo": {"slug": "chave-primaria-o-que-e",
            "titulo": P("O que é chave primária: a coluna que identifica cada linha (aula grátis)", "What a primary key is: the column that identifies each row (free lesson)"),
            "descricao": P("Por que o nome do cliente não serve de chave e o código serve? Aprenda chave primária com tabelas de verdade, sem programar, grátis e do zero.",
                           "Why a customer's name can't be a key but a code can? Learn primary keys with real tables, no coding, free and from zero.")},
    "cartoes": [
        cartao(P("Para não confundir uma linha com outra, cada tabela precisa de uma **chave**: uma coluna cujo valor **nunca se repete e nunca fica vazio**. Ela é o RG da linha.",
                 "So one row is never mistaken for another, every table needs a **key**: a column whose value **never repeats and is never blank**. It's the row's ID card."),
               titulo=P("O RG da linha", "The row's ID card"),
               termo=(P("Chave primária", "Primary key"), P("Coluna que identifica cada linha sozinha: única e sempre preenchida.", "A column that identifies each row on its own: unique and always filled in."))),
        cartao(P("Nome parece bom, mas existem duas **Ana Souza** na cidade. Códigos criados para isso (como **C01**, **C02**) são a escolha segura. Às vezes a chave é a combinação de duas colunas, como pedido + item.",
                 "A name seems fine, but there are two **Ana Souza**s in town. Codes made for this (like **C01**, **C02**) are the safe choice. Sometimes the key is a combination of two columns, like order + item."),
               titulo=P("Nome não é chave", "A name isn't a key")),
    ],
    "exercicios": [
        esc(P("Qual destas colunas pode ser a **chave** de uma tabela de clientes?", "Which of these columns can be the **key** of a customer table?"), [
            op("Um código de cliente criado pelo sistema", "A customer code created by the system", True, "Feito para ser único e nunca vazio.", "Made to be unique and never blank."),
            op("O nome do cliente", "The customer's name", False, "Duas pessoas podem ter o mesmo nome.", "Two people can share the same name."),
            op("A cidade em que o cliente mora hoje", "The city where the customer lives today", False, "Muitos clientes moram na mesma cidade.", "Many customers live in the same city.")],
            pistas(("A chave não pode se repetir.", "A key can't repeat."),
                   ("Qual delas foi feita para ser diferente em cada cliente?", "Which one was made to be different for each customer?"),
                   ("Demonstração: nomes e cidades se repetem; **o código do cliente** é único por construção.", "Walkthrough: names and cities repeat; **the customer code** is unique by design.")),
            P("Chave boa é única e sempre preenchida.", "A good key is unique and always filled in.")),
        banc(P("Toque no título da coluna que identifica **cada cliente sozinha**.", "Tap the header of the column that identifies **each customer on its own**."),
             {"tipo": "linhas", "modo": "chave", "chave": "id", **T_CLIENTES,
              "fb": {"nome": P("Ana Souza aparece duas vezes: são duas clientes diferentes com o mesmo nome.", "Ana Souza appears twice: two different customers with the same name.")},
              "ok": P("ClienteId: C01 a C05, sem repetir. É a chave.", "CustomerId: C01 to C05, no repeats. That's the key.")},
             pistas(("Procure a coluna em que nenhum valor aparece duas vezes.", "Look for the column where no value appears twice."),
                    ("Nome e cidade já têm repetidos. E as outras?", "Name and city already have repeats. What about the others?"),
                    ("Demonstração: **ClienteId** vai de C01 a C05 sem repetir; “Cliente desde” repete 2023 e 2024.", "Walkthrough: **CustomerId** goes from C01 to C05 without repeating; “Customer since” repeats 2023 and 2024.")),
             P("A coluna feita para identificar é a chave; as outras descrevem.", "The column made to identify is the key; the others describe.")),
        banc(P("Agora na tabela de produtos: qual coluna é a chave? Cuidado, mais de uma coluna não se repete **hoje**.", "Now the product table: which column is the key? Careful, more than one column doesn't repeat **today**."),
             {"tipo": "linhas", "modo": "chave", "chave": "codigo", **T_PRODUTOS,
              "fb": {"produto": P("Hoje não repete, mas amanhã pode chegar um “Pão francês integral” com o mesmo nome curto, ou o nome mudar.", "It doesn't repeat today, but tomorrow a product with the same short name may arrive, or the name may change."),
                     "preco": P("Dois produtos podem custar o mesmo amanhã. Preço descreve, não identifica.", "Two products may cost the same tomorrow. Price describes, it doesn't identify.")},
              "ok": P("Código: criado para identificar, não muda quando o nome ou o preço mudam.", "Code: created to identify, doesn't change when the name or price changes.")},
             pistas(("Não basta não repetir hoje: a chave nunca pode repetir.", "Not repeating today isn't enough: a key can never repeat."),
                    ("Qual coluna foi criada só para identificar?", "Which column was created just to identify?"),
                    ("Demonstração: nome e preço podem coincidir no futuro; **Código** (P-01, P-02…) é a chave.", "Walkthrough: name and price may coincide in the future; **Code** (P-01, P-02…) is the key.")),
             P("Chave é feita para identificar, não para descrever: por isso não muda.", "A key is made to identify, not to describe: that's why it doesn't change.")),
    ],
    "diario": P("**Chave** = coluna única e sempre preenchida, criada para identificar. Nome e preço descrevem, não identificam.", "**Key** = a unique, always-filled column created to identify. Name and price describe, they don't identify."),
}

T_COMETA = tabela(P("Vendas da Loja Cometa", "Comet Store sales"),
                  [col("id", "VendaId", "SaleId"), col("dia", "Dia", "Day"), col("cliente", "Cliente", "Customer"), col("valor", "Valor", "Amount", "moeda")],
                  [["V101", P("02/03", "Mar 2"), "Ana", 120], ["V102", P("02/03", "Mar 2"), "Bruno", 80], ["V103", P("03/03", "Mar 3"), "Carla", 200],
                   ["V103", P("03/03", "Mar 3"), "Carla", 200], ["V104", P("04/03", "Mar 4"), "Diego", 60], ["V105", P("05/03", "Mar 5"), "Ana", 120],
                   ["V106", P("05/03", "Mar 5"), "Elisa", 150], ["V106", P("05/03", "Mar 5"), "Elisa", 150]])

l_duplicatas = {
    "id": "duplicatas", "mundo": "02", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Duplicatas", "Duplicates"),
    "seo": {"slug": "dados-duplicados-como-encontrar",
            "titulo": P("Dados duplicados: como encontrar e por que inflam o total (aula grátis)", "Duplicate data: how to find it and why it inflates totals (free lesson)"),
            "descricao": P("Uma venda exportada duas vezes faz a receita parecer maior. Aprenda a achar linhas duplicadas pela chave e a corrigir o total, com exercícios grátis.",
                           "A sale exported twice makes revenue look bigger. Learn to find duplicate rows by key and fix the total, with free exercises.")},
    "cartoes": [
        cartao(P("Às vezes o sistema manda a mesma venda **duas vezes**: a exportação rodou de novo, alguém clicou duas vezes. A soma fica maior do que a real, e o painel comemora um dinheiro que não existe.",
                 "Sometimes the system sends the same sale **twice**: the export ran again, someone clicked twice. The sum gets bigger than reality, and the dashboard celebrates money that doesn't exist."),
               titulo=P("A venda que apareceu duas vezes", "The sale that showed up twice"),
               termo=(P("Duplicata", "Duplicate"), P("Linha que repete outra que representa o mesmo acontecimento. Infla somas e contagens.", "A row that repeats another one representing the same event. It inflates sums and counts."))),
        cartao(P("A pista é a **chave**: a mesma VendaId em duas linhas, com tudo igual, é a mesma venda repetida. Mas cuidado: mesmo cliente e mesmo valor com chaves **diferentes** podem ser duas compras de verdade.",
                 "The clue is the **key**: the same SaleId on two rows, with everything equal, is the same sale repeated. But careful: same customer and same amount with **different** keys can be two real purchases."),
               titulo=P("Siga a chave", "Follow the key")),
    ],
    "exercicios": [
        banc(P("A Loja Cometa mandou as vendas de março. Marque as linhas **duplicadas** (a segunda aparição de cada venda) e veja o total mudar.", "Comet Store sent March sales. Mark the **duplicate** rows (the second appearance of each sale) and watch the total change."),
             {"tipo": "linhas", "modo": "marcar", **T_COMETA, "alvo": [3, 7],
              "total": {"c": "valor", "rotulo": P("Receita do painel", "Dashboard revenue")},
              "fb": P("Procure VendaId repetida. A Ana compra duas vezes, mas com VendaIds diferentes: são duas compras.", "Look for repeated SaleIds. Ana buys twice, but with different SaleIds: those are two purchases."),
              "ok": P("V103 e V106 estavam em dobro. A receita real é bem menor.", "V103 and V106 were doubled. The real revenue is much lower.")},
             pistas(("Leia a coluna VendaId de cima para baixo.", "Read the SaleId column from top to bottom."),
                    ("Duas VendaIds aparecem duas vezes cada.", "Two SaleIds appear twice each."),
                    ("Demonstração: marque a **segunda V103** e a **segunda V106**. A Ana (V101 e V105) comprou duas vezes de verdade.", "Walkthrough: mark the **second V103** and the **second V106**. Ana (V101 and V105) really bought twice.")),
             P("Duplicata se acha pela chave repetida, não por valores parecidos.", "Duplicates are found by a repeated key, not by similar values."),
             previsao=prev(P("Se houver vendas duplicadas, a receita que o painel mostra está…", "If there are duplicate sales, the revenue the dashboard shows is…"),
                           [P("maior do que a real", "higher than reality"), P("menor do que a real", "lower than reality"), P("igual à real", "the same as reality")], 0,
                           P("Cada duplicata soma de novo um valor que já tinha sido contado.", "Each duplicate adds again an amount that was already counted."))),
        num(P("Sem as duplicatas, qual é a **receita real** de março?", "Without the duplicates, what is March's **real revenue**?"), 730,
            pistas(("Some só uma vez cada VendaId.", "Add each SaleId only once."),
                   ("O total com duplicatas era 1.080. Quanto valiam as duas linhas a mais?", "The total with duplicates was 1,080. How much were the two extra rows worth?"),
                   ("Demonstração: 1.080 − 200 (V103 extra) − 150 (V106 extra) = **730**.", "Walkthrough: 1,080 − 200 (extra V103) − 150 (extra V106) = **730**.")),
            P("O painel mostrava 1.080; a receita real era 730. O painel estava 48% acima do real.", "The dashboard showed 1,080; the real revenue was 730. The dashboard was 48% above reality."),
            erros=[erro(1080, "Esse é o total com as duplicatas.", "That's the total with the duplicates."),
                   erro(610, "Você tirou a Ana também (V105), mas ela comprou duas vezes de verdade.", "You removed Ana too (V105), but she really bought twice.")],
            unidade=P("R$", "$"), bancada=dados(T_COMETA)),
        esc(P("Duas linhas: mesmo cliente, mesmo valor, mesmo dia, mas **VendaIds diferentes**. São duplicatas?", "Two rows: same customer, same amount, same day, but **different SaleIds**. Are they duplicates?"), [
            op("Não dá para afirmar: podem ser duas compras reais. Confira na origem antes de apagar", "Can't say for sure: they may be two real purchases. Check the source before deleting", True,
               "Isso. Chaves diferentes indicam vendas diferentes; só a origem confirma um erro.", "Right. Different keys mean different sales; only the source can confirm an error."),
            op("Sim: se cliente, valor e dia são iguais, é a mesma venda registrada duas vezes no sistema", "Yes: if customer, amount and day are the same, it is one sale recorded twice in the system", False,
               "Duas pessoas pedindo o mesmo café no mesmo dia é normal.", "Two people ordering the same coffee on the same day is normal."),
            op("Sim, e é melhor apagar as duas", "Yes, and it's best to delete both", False,
               "Apagar as duas tira dinheiro real do total.", "Deleting both removes real money from the total.")],
            pistas(("O que identifica uma venda?", "What identifies a sale?"),
                   ("Se a chave é diferente, o sistema registrou duas vendas.", "If the key is different, the system recorded two sales."),
                   ("Demonstração: VendaIds diferentes = **duas vendas registradas**. Só a origem (o caixa, o sistema) diz se uma é erro.", "Walkthrough: different SaleIds = **two recorded sales**. Only the source (the till, the system) can say if one is an error.")),
            P("Na dúvida, investigue a origem: apagar dado real é tão ruim quanto somar duplicata.", "When in doubt, check the source: deleting real data is as bad as adding a duplicate."), quem=Q_OTAVIO),
    ],
    "diario": P("**Duplicata** = mesma chave repetida para o mesmo acontecimento. Infla o total; ache pela chave, confirme na origem.", "**Duplicate** = the same key repeated for the same event. It inflates totals; find it by key, confirm at the source."),
}

T_PESOS = tabela(P("Pesagens", "Weigh-ins"), [col("lote", "Lote", "Batch"), col("kg", "Farinha (kg)", "Flour (kg)", "num")],
                 [["L1", 10], ["L2", 20], ["L3", None], ["L4", 30]])

l_qualidade = {
    "id": "qualidade-e-contexto", "mundo": "02", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Qualidade e contexto", "Quality and context"),
    "seo": {"slug": "qualidade-de-dados-problemas-comuns",
            "titulo": P("Qualidade de dados: vazios, unidades e categorias bagunçadas (aula grátis)", "Data quality: blanks, units and messy categories (free lesson)"),
            "descricao": P("Valores vazios, unidades misturadas, “SP” e “São Paulo” na mesma coluna e mês incompleto: aprenda a checar a qualidade dos dados antes do painel. Grátis.",
                           "Blank values, mixed units, “NY” and “New York” in the same column and an incomplete month: learn to check data quality before the dashboard. Free.")},
    "cartoes": [
        cartao(P("Dado chega sujo. Os problemas mais comuns: **valor vazio**, **unidade misturada** (kg e g na mesma coluna), **categoria escrita de jeitos diferentes** (“SP”, “sp”, “São Paulo”) e **valor impossível** (idade 230).",
                 "Data arrives dirty. The most common problems: **blank values**, **mixed units** (kg and g in the same column), **categories written in different ways** (“NY”, “ny”, “New York”) and **impossible values** (age 230)."),
               titulo=P("Quatro sujeiras clássicas", "Four classic kinds of dirt"),
               termo=(P("Qualidade de dados", "Data quality"), P("Quanto os dados são completos, coerentes e corretos para a pergunta que você quer responder.", "How complete, consistent and correct the data is for the question you want to answer."))),
        cartao(P("E tem o **contexto**: o mês ainda não acabou? Venda cancelada conta? Um número só faz sentido junto com o que ele **não** mostra. Eu sempre pergunto de onde o dado veio e quando foi carregado.",
                 "And there's **context**: has the month finished? Do cancelled sales count? A number only makes sense alongside what it **doesn't** show. I always ask where the data came from and when it was loaded."),
               titulo=P("O que o número não mostra", "What the number doesn't show")),
    ],
    "exercicios": [
        banc(P("Classifique cada problema encontrado na base da Loja Cometa.", "Classify each problem found in Comet Store's data."),
             classificar([
                 (P("Cidade: “recife”, “Recife” e “REC” na mesma coluna", "City: “recife”, “Recife” and “REC” in the same column"), "categoria", None),
                 (P("Peso: 2 (em kg) e 2000 (em g) na mesma coluna", "Weight: 2 (in kg) and 2000 (in g) in the same column"), "unidade", None),
                 (P("Valor da venda em branco", "Sale amount left blank"), "vazio", None),
                 (P("Idade do cliente: 230 anos", "Customer age: 230 years"), "impossivel", None),
             ], [("vazio", P("Vazio", "Blank")), ("unidade", P("Unidade", "Unit")), ("categoria", P("Categoria", "Category")), ("impossivel", P("Impossível", "Impossible"))]),
             pistas(("Leia cada problema e pergunte: falta algo, mistura algo ou não pode existir?", "Read each problem and ask: is something missing, mixed or impossible?"),
                    ("Nomes diferentes para a mesma cidade é problema de categoria.", "Different names for the same city is a category problem."),
                    ("Demonstração: cidade → **categoria**; kg e g → **unidade**; em branco → **vazio**; 230 anos → **impossível**.", "Walkthrough: city → **category**; kg and g → **unit**; blank → **blank**; 230 years → **impossible**.")),
             P("Dar nome ao problema é o primeiro passo para corrigir.", "Naming the problem is the first step to fixing it.")),
        num(P("O lote L3 ficou **sem pesagem**. Qual é a média de farinha por lote **pesado**?", "Batch L3 has **no weigh-in**. What is the average flour per **weighed** batch?"), 20,
            pistas(("O vazio não é zero: é “não sei”.", "Blank isn't zero: it's “I don't know”."),
                    ("Some os pesos que existem e divida por quantos lotes têm peso.", "Add the weights that exist and divide by how many batches have a weight."),
                    ("Demonstração: (10 + 20 + 30) ÷ 3 = **20**. Contar o vazio como zero daria 15, uma média falsa.", "Walkthrough: (10 + 20 + 30) ÷ 3 = **20**. Counting the blank as zero would give 15, a false average.")),
            P("Ferramentas de BI ignoram o vazio na média. Tratar vazio como zero puxa a média para baixo.", "BI tools ignore blanks in averages. Treating blank as zero drags the average down."),
            erros=[erro(15, "Você contou o vazio como zero: 60 ÷ 4. O lote L3 não pesou zero; ele não foi pesado.", "You counted the blank as zero: 60 ÷ 4. Batch L3 didn't weigh zero; it wasn't weighed.")],
            unidade="kg", bancada=dados(T_PESOS)),
        esc(P("A receita de março caiu 40% em relação a fevereiro! A base foi carregada hoje, **dia 18 de março**. O que você responde?", "March revenue fell 40% compared with February! The data was loaded today, **March 18**. What do you answer?"), [
            op("Março ainda não acabou: compare os primeiros 18 dias de cada mês", "March isn't over yet: compare the first 18 days of each month", True,
               "Isso. Comparar mês incompleto com mês cheio sempre parece queda.", "Right. Comparing an incomplete month with a full one always looks like a drop."),
            op("Precisamos cortar custos imediatamente", "We need to cut costs immediately", False,
               "A queda pode nem existir: o mês ainda está pela metade.", "The drop may not even exist: the month is only half done."),
            op("Os dados de fevereiro estão errados", "February's data is wrong", False,
               "Fevereiro está completo; quem está pela metade é março.", "February is complete; March is the one that's half done.")],
            pistas(("Até que dia vão os dados de março?", "Up to which day does March data go?"),
                   ("Fevereiro tem o mês inteiro; março, só 18 dias.", "February has the whole month; March, only 18 days."),
                   ("Demonstração: compare **1 a 18 de março com 1 a 18 de fevereiro**. Período igual, comparação justa.", "Walkthrough: compare **March 1–18 with February 1–18**. Equal period, fair comparison.")),
            P("Contexto primeiro: de quando é o dado e o que ainda não chegou.", "Context first: when the data is from and what hasn't arrived yet."), quem=Q_OTAVIO),
    ],
    "diario": P("Antes do painel: procure **vazios, unidades misturadas, categorias bagunçadas e valores impossíveis**, e pergunte o **contexto**.", "Before the dashboard: look for **blanks, mixed units, messy categories and impossible values**, and ask about **context**."),
}

T_EXPORT = tabela(P("Exportação da Loja Cometa", "Comet Store export"),
                  [col("id", "VendaId", "SaleId"), col("item", "Item", "Item"), col("qtd", "Qtd", "Qty", "num"), col("valor", "Valor", "Amount", "moeda")],
                  [["V201", P("Telescópio", "Telescope"), 1, 900], ["V201", P("Tripé", "Tripod"), 1, 150], ["V202", P("Mapa celeste", "Star chart"), 2, 60],
                   ["V203", P("Telescópio", "Telescope"), 1, 900], ["V202", P("Mapa celeste", "Star chart"), 2, 60], ["V204", P("Binóculo", "Binoculars"), 1, 300],
                   ["V204", P("Binóculo", "Binoculars"), 1, 300], ["V205", P("Mapa celeste", "Star chart"), 1, 30]])

d_data = {
    "id": "desafio-exportacao-cometa", "mundo": "02", "tipo": "desafio", "minutos": 7, "quem": Q_OWL,
    "titulo": P("Desafio: a exportação da Cometa", "Challenge: the Comet export"),
    "exercicios": [
        esc(P("A Loja Cometa vende instrumentos de astronomia. Nesta exportação, qual é o **grão**?", "Comet Store sells astronomy gear. In this export, what is the **grain**?"), [
            op("Um item de uma venda", "One item of a sale", True, "A V201 tem duas linhas: telescópio e tripé.", "V201 has two rows: telescope and tripod."),
            op("Uma venda inteira", "A whole sale", False, "A V201 ocupa duas linhas, uma por item.", "V201 takes two rows, one per item."),
            op("Um cliente", "A customer", False, "Nem há coluna de cliente nesta tabela.", "There isn't even a customer column in this table.")],
            pistas(("Procure uma venda em mais de uma linha com itens diferentes.", "Look for a sale on more than one row with different items."),
                   ("Compare as duas linhas da V201.", "Compare the two V201 rows."),
                   ("Demonstração: V201 = telescópio + tripé, em duas linhas: **cada linha é um item de uma venda**.", "Walkthrough: V201 = telescope + tripod, on two rows: **each row is one item of a sale**.")),
            P("Grão de item: a mesma VendaId pode aparecer várias vezes sem ser duplicata.", "Item grain: the same SaleId can appear several times without being a duplicate."), bancada=dados(T_EXPORT)),
        banc(P("Agora marque as linhas **duplicadas**. Atenção: com grão de item, VendaId repetida **não basta**. Duplicata é a linha inteira igual a outra.", "Now mark the **duplicate** rows. Careful: with an item grain, a repeated SaleId **isn't enough**. A duplicate is a whole row equal to another."),
             {"tipo": "linhas", "modo": "marcar", **T_EXPORT, "alvo": [4, 6],
              "total": {"c": "valor", "rotulo": P("Receita do painel", "Dashboard revenue")},
              "fb": P("A V201 tem dois itens diferentes (telescópio e tripé): não é duplicata. Procure linhas idênticas em tudo.", "V201 has two different items (telescope and tripod): not a duplicate. Look for rows identical in everything."),
              "ok": P("A segunda V202 (mapa celeste ×2) e a segunda V204 (binóculo) eram cópias.", "The second V202 (star chart ×2) and the second V204 (binoculars) were copies.")},
             pistas(("Compare linha por linha: VendaId, item, quantidade e valor.", "Compare row by row: SaleId, item, quantity and amount."),
                    ("A V202 e a V204 aparecem duas vezes com tudo igual.", "V202 and V204 appear twice with everything equal."),
                    ("Demonstração: marque a **segunda V202** (linha 5) e a **segunda V204** (linha 7). A V201 fica: são itens diferentes.", "Walkthrough: mark the **second V202** (row 5) and the **second V204** (row 7). V201 stays: they're different items.")),
             P("A chave desta tabela é a combinação venda + item, não a VendaId sozinha.", "This table's key is the sale + item combination, not SaleId alone.")),
        num(P("Sem as duplicatas, qual é a **receita real**?", "Without the duplicates, what is the **real revenue**?"), 2340,
            pistas(("O total com duplicatas é 2.700.", "The total with duplicates is 2,700."),
                   ("Tire uma V202 (60) e uma V204 (300).", "Remove one V202 (60) and one V204 (300)."),
                   ("Demonstração: 2.700 − 60 − 300 = **2.340**.", "Walkthrough: 2,700 − 60 − 300 = **2,340**.")),
            P("Receita real: 2.340.", "Real revenue: 2,340."),
            erros=[erro(2700, "Esse total ainda tem as duas cópias.", "That total still has the two copies."),
                   erro(2190, "Você tirou também o tripé da V201, que é um item de verdade.", "You also removed V201's tripod, which is a real item.")],
            unidade=P("R$", "$"), bancada=dados(T_EXPORT)),
        num(P("E o **ticket médio por venda**, sem duplicatas (receita ÷ número de vendas diferentes)?", "And the **average sale value**, without duplicates (revenue ÷ number of distinct sales)?"), 468,
            pistas(("Quantas VendaIds diferentes existem?", "How many distinct SaleIds are there?"),
                    ("São V201 a V205.", "They're V201 to V205."),
                    ("Demonstração: 2.340 ÷ 5 vendas = **468**.", "Walkthrough: 2,340 ÷ 5 sales = **468**.")),
            P("Dividir pelo número de linhas (6 sem as cópias) daria 390: o grão de item engana quem conta linhas.", "Dividing by the number of rows (6 without the copies) would give 390: the item grain fools whoever counts rows."),
            erros=[erro(390, "Você dividiu por 6 linhas. Uma venda pode ter vários itens: divida pelas 5 vendas.", "You divided by 6 rows. One sale can have several items: divide by the 5 sales."),
                   erro(337.5, "Isso é o total com duplicatas dividido por 8 linhas.", "That's the total with duplicates divided by 8 rows.")],
            unidade=P("R$", "$"), bancada=dados(T_EXPORT)),
    ],
    "diario": P("Dados limpos: descubra o grão, ache a chave (às vezes composta), tire as duplicatas e só então calcule.", "Clean data: find the grain, find the key (sometimes composite), remove duplicates and only then calculate."),
}

# ===================================================================================================
# MUNDO 03 · MODEL (MODELO)
# ===================================================================================================
def tb(id_, nome, colunas, chave=None, **kw):
    t = {"id": id_, "nome": nome, "colunas": colunas}
    if chave:
        t["chave"] = chave
    t.update(kw)
    return t


C_PRODID, C_LOJAID, C_CLIID, C_DATA = "ProdutoId", "LojaId", "ClienteId", P("Data", "Date")
PROD_ID, LOJA_ID, CLI_ID = P("ProdutoId", "ProductId"), P("LojaId", "StoreId"), P("ClienteId", "CustomerId")
CANAL_ID = P("CanalId", "ChannelId")
F_VENDAS = tb("vendas", P("Vendas", "Sales"), [P("VendaId", "SaleId"), C_DATA, PROD_ID, LOJA_ID, CLI_ID, P("Quantidade", "Quantity"), P("Valor", "Amount")])
D_PRODUTOS = tb("produtos", P("Produtos", "Products"), [PROD_ID, P("Nome", "Name"), P("Categoria", "Category")], chave=PROD_ID, liga=PROD_ID,
                fbCentro=P("Produtos descreve **o quê** foi vendido. No centro vai a tabela dos acontecimentos, com quantidade e valor.", "Products describes **what** was sold. The centre holds the table of events, with quantity and amount."))
D_LOJAS = tb("lojas", P("Lojas", "Stores"), [LOJA_ID, P("Cidade", "City"), P("Gerente", "Manager")], chave=LOJA_ID, liga=LOJA_ID,
             fbCentro=P("Lojas descreve **onde** a venda aconteceu. Ela orbita o fato.", "Stores describes **where** the sale happened. It orbits the fact."))
D_CLIENTES = tb("clientes", P("Clientes", "Customers"), [CLI_ID, P("Nome", "Name"), P("Desde", "Since")], chave=CLI_ID, liga=CLI_ID,
                fbCentro=P("Clientes descreve **quem** comprou. É uma dimensão.", "Customers describes **who** bought. It's a dimension."))
D_CAL = tb("calendario", P("Calendário", "Calendar"), [C_DATA, P("Mês", "Month"), P("Ano", "Year")], chave=C_DATA, liga=C_DATA,
           fbCentro=P("Calendário descreve **quando**. Toda estrela tem uma, mas ela fica em volta.", "Calendar describes **when**. Every star has one, but it sits around the centre."))

l_fato = {
    "id": "fato-ou-dimensao", "mundo": "03", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Fato ou dimensão?", "Fact or dimension?"),
    "seo": {"slug": "tabela-fato-e-dimensao",
            "titulo": P("Tabela fato e tabela dimensão: a diferença (aula grátis)", "Fact table vs dimension table: the difference (free lesson)"),
            "descricao": P("Fato guarda os acontecimentos e seus números; dimensão descreve quem, o quê, onde e quando. Aprenda modelagem dimensional do zero, com exercícios grátis.",
                           "Facts hold events and their numbers; dimensions describe who, what, where and when. Learn dimensional modelling from zero, with free exercises.")},
    "cartoes": [
        cartao(P("Hora de montar o modelo. Toda pergunta de negócio tem dois lados: **o que aconteceu** (uma venda, uma visita, com números como quantidade e valor) e **o que descreve** o acontecimento (quem, o quê, onde, quando).",
                 "Time to build the model. Every business question has two sides: **what happened** (a sale, a visit, with numbers like quantity and amount) and **what describes** the event (who, what, where, when)."),
               titulo=P("Dois lados de toda pergunta", "Two sides of every question"),
               termo=(P("Tabela fato", "Fact table"), P("Guarda os acontecimentos do negócio, um por linha, com os números que se somam (quantidade, valor).", "Holds the business events, one per row, with the numbers that get added up (quantity, amount)."))),
        cartao(P("As **dimensões** são as tabelas que descrevem: Produtos (o quê), Clientes (quem), Lojas (onde), Calendário (quando). É por elas que você **filtra e agrupa**: vendas por categoria, por cidade, por mês.",
                 "**Dimensions** are the tables that describe: Products (what), Customers (who), Stores (where), Calendar (when). They're what you **filter and group** by: sales by category, by city, by month."),
               titulo=P("Quem, o quê, onde, quando", "Who, what, where, when"),
               termo=(P("Tabela dimensão", "Dimension table"), P("Descreve uma coisa do negócio (produto, cliente, loja, data), uma linha por coisa, para filtrar e agrupar.", "Describes one business thing (product, customer, store, date), one row per thing, to filter and group by."))),
        cartao(P("O método clássico tem quatro passos: escolher o **processo** (vendas), declarar o **grão** (um item vendido), escolher as **dimensões** e só então os **fatos**, os números.",
                 "The classic method has four steps: choose the **process** (sales), declare the **grain** (one item sold), choose the **dimensions** and only then the **facts**, the numbers."),
               titulo=P("Os quatro passos", "The four steps"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Cada tabela da Rede Nebulosa é **fato** ou **dimensão**?", "Is each Nebula Network table a **fact** or a **dimension**?"),
             classificar([
                 (P("Vendas (uma linha por item vendido, com quantidade e valor)", "Sales (one row per item sold, with quantity and amount)"), "fato", None),
                 (P("Produtos (nome, categoria, marca)", "Products (name, category, brand)"), "dim", P("Produtos descreve o quê: é dimensão.", "Products describes what: it's a dimension.")),
                 (P("Clientes (nome, cidade, desde quando)", "Customers (name, city, since when)"), "dim", P("Clientes descreve quem: é dimensão.", "Customers describes who: it's a dimension.")),
                 (P("Calendário (data, mês, ano, feriado)", "Calendar (date, month, year, holiday)"), "dim", P("Calendário descreve quando: é dimensão.", "Calendar describes when: it's a dimension.")),
                 (P("Visitas ao site (uma linha por visita, com duração)", "Website visits (one row per visit, with duration)"), "fato", P("Cada linha é um acontecimento com um número: é fato.", "Each row is an event with a number: it's a fact.")),
             ], FATO_DIM),
             pistas(("Pergunte: a linha é um acontecimento ou uma coisa?", "Ask: is the row an event or a thing?"),
                    ("Acontecimentos têm data e números que se somam.", "Events have a date and numbers that get added up."),
                    ("Demonstração: **Vendas** e **Visitas** são acontecimentos (fatos); Produtos, Clientes e Calendário descrevem (dimensões).", "Walkthrough: **Sales** and **Visits** are events (facts); Products, Customers and Calendar describe (dimensions).")),
             P("Acontecimento com números = fato. Descrição para filtrar = dimensão.", "Event with numbers = fact. Description to filter by = dimension.")),
        banc(P("E as colunas de uma venda? Cada uma é um **número do fato** ou uma **descrição de dimensão**?", "What about the columns of a sale? Is each one a **fact number** or a **dimension description**?"),
             classificar([
                 (P("Quantidade", "Quantity"), "fato", None),
                 (P("Valor da venda", "Sale amount"), "fato", None),
                 (P("Nome do cliente", "Customer name"), "dim", P("O nome descreve quem comprou.", "The name describes who bought.")),
                 (P("Categoria do produto", "Product category"), "dim", P("Categoria descreve o produto; serve para agrupar.", "Category describes the product; it's used to group.")),
                 (P("Cidade da loja", "Store city"), "dim", P("Cidade descreve onde.", "City describes where.")),
             ], [("fato", P("Número do fato", "Fact number")), ("dim", P("Descrição", "Description"))]),
             pistas(("Dá para somar?", "Can you add it up?"),
                    ("Quantidade e valor se somam; nome e cidade, não.", "Quantity and amount add up; name and city don't."),
                    ("Demonstração: **Quantidade** e **Valor** são números do fato; nome, categoria e cidade são descrições.", "Walkthrough: **Quantity** and **Amount** are fact numbers; name, category and city are descriptions.")),
             P("Números que se somam moram no fato; textos para filtrar moram nas dimensões.", "Numbers that add up live in the fact; text to filter by lives in the dimensions.")),
        esc(P("Pergunta do diretor: “quanto vendemos **por categoria**?” A categoria vem de qual tabela?", "The director asks: “how much did we sell **by category**?” Which table does category come from?"), [
            op("Da dimensão Produtos", "From the Products dimension", True, "A categoria descreve o produto; o valor vem do fato Vendas.", "Category describes the product; the amount comes from the Sales fact."),
            op("Do fato Vendas", "From the Sales fact", False, "O fato tem o valor; a categoria é descrição do produto.", "The fact has the amount; category is a description of the product."),
            op("Da dimensão Calendário", "From the Calendar dimension", False, "Calendário descreve quando, não o tipo de produto.", "Calendar describes when, not the kind of product.")],
            pistas(("Categoria descreve o quê?", "Category describes what?"),
                    ("Qual dimensão fala de produtos?", "Which dimension talks about products?"),
                    ("Demonstração: “por categoria” = agrupar por uma coluna de **Produtos**; “quanto vendemos” = somar o valor de **Vendas**.", "Walkthrough: “by category” = group by a **Products** column; “how much we sold” = add up the **Sales** amount.")),
            P("Toda pergunta “X por Y”: X sai do fato, Y sai de uma dimensão.", "Every “X by Y” question: X comes from the fact, Y from a dimension."), quem=Q_OTAVIO),
    ],
    "diario": P("**Fato** = acontecimentos com números. **Dimensão** = quem, o quê, onde, quando. “X por Y”: X do fato, Y da dimensão.", "**Fact** = events with numbers. **Dimension** = who, what, where, when. “X by Y”: X from the fact, Y from the dimension."),
}

EST_1 = {"tipo": "estrela", "escolherFato": True, "fato": {**F_VENDAS, "ligaveis": [P("VendaId", "SaleId"), C_DATA, PROD_ID, LOJA_ID, CLI_ID, P("Valor", "Amount")]},
         "dims": [D_PRODUTOS, D_LOJAS, D_CLIENTES], "ordemFato": [1, 0, 2, 3]}
EST_2 = {"tipo": "estrela", "fato": {**tb("vendas", P("Vendas", "Sales"), [C_DATA, PROD_ID, LOJA_ID, P("Quantidade", "Quantity"), P("Valor", "Amount")]),
                                     "ligaveis": [C_DATA, PROD_ID, LOJA_ID, P("Quantidade", "Quantity")]},
         "dims": [D_CAL, D_PRODUTOS, D_LOJAS],
         "intrusas": [tb("folha", P("Folha de pagamento", "Payroll"), [P("FuncionárioId", "EmployeeId"), P("Mês", "Month"), P("Salário", "Salary")],
                         fb=P("A folha de pagamento não tem nenhuma chave em comum com Vendas: é outro processo, com o seu próprio fato. Ela fica fora desta estrela.", "Payroll shares no key with Sales: it's another process, with its own fact. It stays out of this star."))]}

l_estrela = {
    "id": "a-constelacao-estrela", "mundo": "03", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("A constelação estrela", "The star constellation"),
    "seo": {"slug": "esquema-estrela-star-schema-power-bi",
            "titulo": P("Esquema estrela (star schema) no Power BI: como montar (aula grátis)", "Star schema in Power BI: how to build one (free lesson)"),
            "descricao": P("Monte um esquema estrela de verdade: a tabela fato no centro, as dimensões em volta e cada uma ligada pela chave. Modelagem de dados para BI, grátis e sem programar.",
                           "Build a real star schema: the fact table in the centre, dimensions around it, each connected by its key. Data modelling for BI, free and with no coding.")},
    "cartoes": [
        cartao(P("Agora a minha parte preferida. Ponha o fato no centro e as dimensões em volta, cada uma ligada por uma linha. Olhe para o desenho: é uma **constelação**! Por isso o nome: **esquema estrela**.",
                 "Now my favourite part. Put the fact in the centre and the dimensions around it, each connected by a line. Look at the drawing: it's a **constellation**! That's where the name comes from: **star schema**."),
               titulo=P("Uma estrela no céu dos dados", "A star in the data sky"),
               termo=(P("Esquema estrela", "Star schema"), P("Modelo com a tabela fato no centro e as dimensões em volta, cada uma ligada diretamente ao fato.", "A model with the fact table in the centre and the dimensions around it, each connected directly to the fact."))),
        cartao(P("A linha da constelação é feita pela **chave**: a dimensão Produtos tem **ProdutoId** como chave, e o fato Vendas tem uma coluna **ProdutoId** que aponta para ela. Essa coluna do fato se chama **chave estrangeira**.",
                 "The constellation line is made by the **key**: the Products dimension has **ProductId** as its key, and the Sales fact has a **ProductId** column pointing to it. That fact column is called a **foreign key**."),
               titulo=P("A linha é a chave", "The line is the key"),
               termo=(P("Chave estrangeira", "Foreign key"), P("Coluna do fato que guarda a chave de uma dimensão, ligando as duas tabelas.", "A column in the fact that holds a dimension's key, connecting the two tables."))),
    ],
    "exercicios": [
        banc(P("Monte a constelação da Rede Nebulosa: primeiro escolha a tabela do **centro**, depois ligue cada dimensão pela chave.", "Build Nebula Network's constellation: first choose the **centre** table, then connect each dimension by its key."), EST_1,
             pistas(("No centro fica a tabela que tem números e várias colunas terminadas em Id.", "The centre holds the table with numbers and several columns ending in Id."),
                    ("Cada dimensão liga pela coluna do fato que tem o nome da chave dela.", "Each dimension connects through the fact column named after its key."),
                    ("Demonstração: **Vendas** no centro; Produtos por **ProdutoId**, Lojas por **LojaId**, Clientes por **ClienteId**.", "Walkthrough: **Sales** in the centre; Products by **ProductId**, Stores by **StoreId**, Customers by **CustomerId**.")),
             P("Fato no centro, dimensões em volta, cada linha feita por uma chave: a constelação estrela.", "Fact in the centre, dimensions around it, each line made by a key: the star constellation.")),
        esc(P("Em Vendas, qual coluna é a **chave estrangeira** que aponta para Lojas?", "In Sales, which column is the **foreign key** pointing to Stores?"), [
            op("LojaId", "StoreId", True, "Ela guarda a chave da loja em cada venda.", "It holds the store's key in each sale."),
            op("Valor da venda", "Sale amount", False, "Valor é um número do fato, não aponta para nada.", "Amount is a fact number; it doesn't point to anything."),
            op("VendaId", "SaleId", False, "VendaId é a chave da própria venda.", "SaleId is the sale's own key.")],
            pistas(("A chave estrangeira tem o nome da chave da dimensão.", "The foreign key has the name of the dimension's key."),
                    ("A chave de Lojas é…", "The key of Stores is…"),
                    ("Demonstração: Lojas tem chave **LojaId**; em Vendas, a coluna **LojaId** aponta para ela.", "Walkthrough: Stores has key **StoreId**; in Sales, the **StoreId** column points to it.")),
            P("A chave estrangeira é a ponta da linha que fica no fato.", "The foreign key is the end of the line that sits in the fact.")),
        banc(P("Outra estrela, agora com o **Calendário**. Uma das tabelas da bandeja **não pertence** a esta constelação: deixe-a de fora.", "Another star, now with the **Calendar**. One of the tables in the tray **doesn't belong** to this constellation: leave it out."), EST_2,
             pistas(("Toda dimensão precisa de uma coluna em comum com o fato.", "Every dimension needs a column in common with the fact."),
                    ("Procure a tabela que não compartilha nenhuma coluna com Vendas.", "Look for the table that shares no column with Sales."),
                    ("Demonstração: Calendário por **Data**, Produtos por **ProdutoId**, Lojas por **LojaId**; a **Folha de pagamento** fica fora: “Nenhuma: não liga”.", "Walkthrough: Calendar by **Date**, Products by **ProductId**, Stores by **StoreId**; **Payroll** stays out: “None: doesn't connect”.")),
             P("Uma estrela é um processo de negócio. Outro processo (a folha) ganha a sua própria estrela.", "A star is one business process. Another process (payroll) gets its own star.")),
    ],
    "diario": P("**Esquema estrela**: fato no centro, dimensões em volta; cada linha liga a **chave** da dimensão à **chave estrangeira** do fato.", "**Star schema**: fact in the centre, dimensions around; each line connects the dimension's **key** to the fact's **foreign key**."),
}

T_PROD3 = tabela(P("Produtos", "Products"), [col("id", "ProdutoId", "ProductId"), col("nome", "Nome", "Name"), col("cat", "Categoria", "Category")],
                 [["P1", P("Pão francês", "French roll"), P("Pães", "Breads")], ["P2", P("Bolo de fubá", "Cornmeal cake"), P("Bolos", "Cakes")],
                  ["P3", P("Bolo de cenoura", "Carrot cake"), P("Bolos", "Cakes")], ["P4", P("Café", "Coffee"), P("Bebidas", "Drinks")]])
T_VEND3 = tabela(P("Vendas", "Sales"), [col("id", "VendaId", "SaleId"), col("prod", "ProdutoId", "ProductId"), col("valor", "Valor", "Amount", "moeda")],
                 [["V1", "P1", 8], ["V2", "P2", 25], ["V3", "P3", 30], ["V4", "P2", 25], ["V5", "P4", 12]])

l_filtro = {
    "id": "o-filtro-desce", "mundo": "03", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("O filtro desce", "The filter flows down"),
    "seo": {"slug": "relacionamento-um-para-muitos-power-bi",
            "titulo": P("Relacionamento um para muitos e direção do filtro (aula grátis)", "One-to-many relationships and filter direction (free lesson)"),
            "descricao": P("Um produto, muitas vendas: entenda a cardinalidade 1:N e por que o filtro desce da dimensão para o fato num modelo de BI. Exercícios grátis, sem programar.",
                           "One product, many sales: understand 1:N cardinality and why filters flow from dimension to fact in a BI model. Free exercises, no coding.")},
    "cartoes": [
        cartao(P("Cada linha da constelação tem um sentido. Na dimensão Produtos, o P2 aparece **uma vez**; em Vendas, ele aparece **muitas vezes**, uma por venda. É uma relação **um para muitos** (1 → *).",
                 "Each constellation line has a direction. In the Products dimension, P2 appears **once**; in Sales, it appears **many times**, once per sale. It's a **one-to-many** relationship (1 → *)."),
               titulo=P("Um para muitos", "One to many"),
               termo=(P("Cardinalidade", "Cardinality"), P("Quantas linhas de um lado combinam com quantas do outro. Na estrela, dimensão (1) para fato (muitos).", "How many rows on one side match how many on the other. In a star, dimension (1) to fact (many)."))),
        cartao(P("E o **filtro desce** pela linha, do 1 para o muitos: escolha a categoria “Bolos” em Produtos e só as vendas de bolos ficam no fato. É assim que um clique no painel recalcula tudo.",
                 "And the **filter flows down** the line, from the one to the many: pick the “Cakes” category in Products and only cake sales remain in the fact. That's how one click on a dashboard recalculates everything."),
               titulo=P("O filtro desce", "The filter flows down"),
               termo=(P("Direção do filtro", "Filter direction"), P("Da dimensão para o fato: filtrar a dimensão restringe as linhas do fato ligadas a ela.", "From dimension to fact: filtering the dimension restricts the fact rows linked to it."))),
    ],
    "exercicios": [
        esc(P("O produto P2 aparece quantas vezes em **Produtos**? E em **Vendas**?", "How many times does product P2 appear in **Products**? And in **Sales**?"), [
            op("Uma vez em Produtos; pode aparecer muitas vezes em Vendas", "Once in Products; it can appear many times in Sales", True, "Um produto, muitas vendas: 1 → *.", "One product, many sales: 1 → *."),
            op("Muitas vezes nas duas tabelas, uma para cada venda feita", "Many times in both tables, one for each sale that was made", False, "Na dimensão, cada produto tem uma linha só.", "In the dimension, each product has a single row."),
            op("Uma vez nas duas tabelas", "Once in both tables", False, "Um produto pode ser vendido muitas vezes.", "A product can be sold many times.")],
            pistas(("A dimensão tem uma linha por coisa.", "The dimension has one row per thing."),
                    ("O fato tem uma linha por acontecimento.", "The fact has one row per event."),
                    ("Demonstração: P2 tem **1 linha** em Produtos e **2 vendas** (V2 e V4) em Vendas.", "Walkthrough: P2 has **1 row** in Products and **2 sales** (V2 and V4) in Sales.")),
            P("Dimensão: uma linha por coisa. Fato: muitas linhas por coisa.", "Dimension: one row per thing. Fact: many rows per thing."), bancada=dados(T_VEND3)),
        num(P("Filtrando a categoria **Bolos** em Produtos, quanto soma o **Valor** das vendas que sobram?", "Filtering the **Cakes** category in Products, what is the sum of **Amount** for the remaining sales?"), 80,
            pistas(("Quais produtos são bolos?", "Which products are cakes?"),
                    ("P2 e P3. Agora procure as vendas desses produtos.", "P2 and P3. Now find the sales of those products."),
                    ("Demonstração: V2 (P2) 25 + V3 (P3) 30 + V4 (P2) 25 = **80**.", "Walkthrough: V2 (P2) 25 + V3 (P3) 30 + V4 (P2) 25 = **80**.")),
            P("O filtro desceu de Produtos para Vendas: ficaram só V2, V3 e V4.", "The filter flowed from Products to Sales: only V2, V3 and V4 remained."),
            erros=[erro(55, "Você pegou só o P2 uma vez e o P3. O P2 foi vendido duas vezes (V2 e V4).", "You took P2 once plus P3. P2 was sold twice (V2 and V4)."),
                   erro(100, "Esse é o total de tudo. O filtro deixa só as vendas de bolos.", "That's the total of everything. The filter keeps only cake sales.")],
            unidade=P("R$", "$"), bancada=dados(T_PROD3)),
        esc(P("E se o **P2 aparecesse duas vezes** em Produtos (duas linhas com a mesma chave)?", "What if **P2 appeared twice** in Products (two rows with the same key)?"), [
            op("A relação deixa de ser 1 para muitos e as vendas do P2 podem ser contadas em dobro", "The relationship is no longer one-to-many and P2's sales may be counted twice", True,
               "Por isso a chave da dimensão precisa ser única.", "That's why the dimension key must be unique."),
            op("Nada muda", "Nothing changes", False, "A chave repetida quebra a relação 1 → *.", "A repeated key breaks the 1 → * relationship."),
            op("As vendas do P2 somem", "P2's sales disappear", False, "Elas não somem; o risco é contar a mais.", "They don't disappear; the risk is counting them too many times.")],
            pistas(("Lembra o que é chave?", "Remember what a key is?"),
                    ("Se o P2 tiver duas linhas, cada venda do P2 combina com quantas?", "If P2 has two rows, how many does each P2 sale match?"),
                    ("Demonstração: cada venda do P2 casa com **duas** linhas de produto: o total do P2 pode **dobrar**. Chave da dimensão: sempre única.", "Walkthrough: each P2 sale matches **two** product rows: P2's total may **double**. Dimension key: always unique.")),
            P("A dimensão do lado 1 precisa de chave única, senão o modelo conta errado.", "The dimension on the one side needs a unique key, otherwise the model counts wrong."), quem=Q_OTAVIO),
    ],
    "diario": P("Relação **1 → ***: uma linha na dimensão, muitas no fato. O **filtro desce** da dimensão para o fato.", "**1 → *** relationship: one row in the dimension, many in the fact. The **filter flows down** from dimension to fact."),
}

l_gigante = {
    "id": "por-que-nao-uma-tabela-gigante", "mundo": "03", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Por que não uma tabela gigante?", "Why not one giant table?"),
    "seo": {"slug": "por-que-usar-esquema-estrela-tabela-unica",
            "titulo": P("Esquema estrela ou tabela única? Por que modelar (aula grátis)", "Star schema or one flat table? Why model (free lesson)"),
            "descricao": P("Uma tabela gigante repete descrições em cada linha, fica inconsistente e difícil de manter. Entenda por que o esquema estrela é o padrão em BI, com exercícios grátis.",
                           "One giant table repeats descriptions on every row, becomes inconsistent and hard to maintain. Understand why the star schema is the BI standard, with free exercises.")},
    "cartoes": [
        cartao(P("Por que separar em várias tabelas? Junta tudo numa só e pronto!", "Why split into several tables? Just put everything in one!"), quem=Q_LIA),
        cartao(P("Na tabela gigante, cada venda carrega o nome do produto, a categoria, a cidade e o gerente da loja. Com 100 mil vendas, “Recife” fica escrito 30 mil vezes. Se o gerente muda, são milhares de linhas para trocar, e basta esquecer uma para os números brigarem.",
                 "In the giant table, every sale carries the product name, the category, the store's city and manager. With 100,000 sales, “Recife” is written 30,000 times. If the manager changes, that's thousands of rows to update, and forgetting one is enough for the numbers to disagree."),
               titulo=P("A tabela gigante", "The giant table"),
               termo=(P("Tabela achatada", "Flat table"), P("Uma tabela só com fatos e descrições misturados, repetindo as descrições em cada linha.", "A single table mixing facts and descriptions, repeating the descriptions on every row."))),
        cartao(P("Na estrela, cada descrição mora **uma vez** na sua dimensão, e o fato guarda só chaves e números. As ferramentas de BI são feitas para esse desenho: ficam mais rápidas e as medidas, mais simples.",
                 "In the star, each description lives **once** in its dimension, and the fact keeps only keys and numbers. BI tools are built for this design: they get faster and measures get simpler."),
               titulo=P("Cada coisa no seu lugar", "Everything in its place")),
    ],
    "exercicios": [
        esc(P("A loja L1 mudou de gerente. Na **tabela gigante**, com 5.000 vendas dessa loja, quantas linhas você precisa atualizar? E na **estrela**?", "Store L1 changed manager. In the **giant table**, with 5,000 sales from that store, how many rows do you need to update? And in the **star**?"), [
            op("5.000 na tabela gigante; 1 na estrela (a linha da L1 em Lojas)", "5,000 in the giant table; 1 in the star (L1's row in Stores)", True, "Na estrela, o gerente mora numa linha só.", "In the star, the manager lives in a single row."),
            op("1 nas duas", "1 in both", False, "Na gigante, o gerente está escrito em cada venda da loja.", "In the giant table, the manager is written on every sale of the store."),
            op("5.000 nas duas", "5,000 in both", False, "Na estrela, as vendas guardam só a LojaId, não o gerente.", "In the star, sales keep only the StoreId, not the manager.")],
            pistas(("Onde o nome do gerente está escrito em cada modelo?", "Where is the manager's name written in each model?"),
                    ("Na estrela, Vendas só tem LojaId.", "In the star, Sales only has StoreId."),
                    ("Demonstração: gigante = gerente em **cada uma das 5.000 vendas**; estrela = gerente **uma vez** em Lojas.", "Walkthrough: giant = manager on **each of the 5,000 sales**; star = manager **once** in Stores.")),
            P("Guardar cada descrição uma vez evita trabalho e inconsistência.", "Storing each description once avoids work and inconsistency.")),
        banc(P("Cada frase descreve a **estrela** ou a **tabela gigante**?", "Does each sentence describe the **star** or the **giant table**?"),
             classificar([
                 (P("Cada descrição fica guardada uma vez só", "Each description is stored only once"), "estrela", None),
                 (P("Repete o nome da cidade em cada venda", "Repeats the city name on every sale"), "gigante", None),
                 (P("Mudar um gerente muda uma linha", "Changing a manager changes one row"), "estrela", None),
                 (P("Fácil aparecer “SP” numa linha e “São Paulo” em outra", "Easy for “NY” to appear on one row and “New York” on another"), "gigante", P("Com a mesma descrição escrita mil vezes, alguma sai diferente.", "With the same description written a thousand times, one comes out different.")),
             ], [("estrela", P("Estrela", "Star")), ("gigante", P("Tabela gigante", "Giant table"))]),
             pistas(("Onde as descrições se repetem?", "Where do descriptions repeat?"),
                    ("Repetição traz retrabalho e inconsistência.", "Repetition brings rework and inconsistency."),
                    ("Demonstração: “uma vez só” e “muda uma linha” = **estrela**; “repete a cidade” e “SP/São Paulo” = **gigante**.", "Walkthrough: “only once” and “changes one row” = **star**; “repeats the city” and “NY/New York” = **giant**.")),
             P("A estrela troca repetição por chaves: menos trabalho, menos erro.", "The star swaps repetition for keys: less work, fewer errors.")),
        esc(P("Existe também o **floco de neve**: a dimensão Produtos se divide em Produtos → Categorias → Departamentos. Para um painel de BI, o que costuma ser melhor?", "There's also the **snowflake**: the Products dimension splits into Products → Categories → Departments. For a BI dashboard, what's usually better?"), [
            op("Manter a estrela: juntar categoria e departamento dentro de Produtos", "Keep the star: put category and department inside Products", True,
               "Menos tabelas e menos saltos deixam o modelo mais simples e rápido.", "Fewer tables and fewer hops make the model simpler and faster."),
            op("Dividir cada dimensão no máximo de tabelas possível, para não repetir nenhum texto", "Split every dimension into as many tables as possible, so that no text is ever repeated", False,
               "Cada divisão a mais é um salto a mais para o filtro.", "Each extra split is one more hop for the filter."),
            op("Voltar para a tabela gigante", "Go back to the giant table", False,
               "A gigante tem os problemas de repetição que você acabou de ver.", "The giant table has the repetition problems you just saw.")],
            pistas(("Pense em quantos saltos o filtro faz até o fato.", "Think about how many hops the filter makes to reach the fact."),
                    ("O guia de modelagem do Power BI recomenda estrela.", "The Power BI modelling guide recommends a star."),
                    ("Demonstração: Produtos com as colunas Categoria e Departamento = **uma dimensão, um salto**. Isso é a estrela.", "Walkthrough: Products with Category and Department columns = **one dimension, one hop**. That's the star.")),
            P("Para BI, a regra é estrela: dimensões largas, fato estreito.", "For BI, the rule is star: wide dimensions, narrow fact."), quem=Q_OTAVIO),
    ],
    "diario": P("Estrela > tabela gigante: cada descrição mora **uma vez** na sua dimensão; o fato guarda só **chaves e números**.", "Star > giant table: each description lives **once** in its dimension; the fact keeps only **keys and numbers**."),
}

EST_DESAFIO = {"tipo": "estrela", "escolherFato": True,
               "perguntaFato": P("A exportação virou cinco tabelas. Qual vai no centro?", "The export became five tables. Which one goes in the centre?"),
               "fato": {**tb("vendas", P("Vendas", "Sales"), [C_DATA, PROD_ID, LOJA_ID, CANAL_ID, P("Quantidade", "Quantity"), P("Valor", "Amount")]),
                        "ligaveis": [C_DATA, PROD_ID, LOJA_ID, CANAL_ID, P("Valor", "Amount")]},
               "dims": [D_CAL, D_PRODUTOS, D_LOJAS,
                        tb("canais", P("Canais", "Channels"), [CANAL_ID, P("Canal", "Channel")], chave=CANAL_ID, liga=CANAL_ID,
                           fbCentro=P("Canais descreve **por onde** a venda veio (loja, site, app). É dimensão.", "Channels describes **through where** the sale came (store, website, app). It's a dimension."))],
               "intrusas": [tb("metas", P("Metas mensais", "Monthly targets"), [LOJA_ID, P("Mês", "Month"), P("Meta", "Target")],
                               fb=P("Metas tem outro grão (uma linha por loja e mês) e números próprios: é outro fato, não uma dimensão desta estrela. Ela entra no modelo depois, ligada às dimensões, não ao fato Vendas.", "Targets has a different grain (one row per store and month) and its own numbers: it's another fact, not a dimension of this star. It joins the model later, linked to the dimensions, not to the Sales fact."),
                               fbCentro=P("Metas tem outro grão (loja e mês). O centro desta estrela são as vendas.", "Targets has a different grain (store and month). The centre of this star is sales."))],
               "ordemFato": [2, 0, 1, 5, 3, 4],
               "ok": P("Constelação da Rede Nebulosa completa: Vendas no centro, quatro dimensões em volta, e as Metas guardadas para uma estrela vizinha.", "Nebula Network constellation complete: Sales in the centre, four dimensions around, and Targets kept for a neighbouring star.")}

d_model = {
    "id": "desafio-rede-nebulosa", "mundo": "03", "tipo": "desafio", "minutos": 7, "quem": Q_OWL,
    "titulo": P("Desafio: o modelo da Rede Nebulosa", "Challenge: the Nebula Network model"),
    "exercicios": [
        esc(P("A Rede Nebulosa mandou uma exportação com uma linha por **item vendido em cada pedido**, com data, produto, loja, canal, quantidade e valor. Qual é o **grão** do fato?", "Nebula Network sent an export with one row per **item sold in each order**, with date, product, store, channel, quantity and amount. What is the fact's **grain**?"), [
            op("Um item vendido num pedido", "One item sold in an order", True, "O grão vem da própria descrição da exportação.", "The grain comes straight from the export's description."),
            op("Um pedido", "One order", False, "Um pedido com três itens vira três linhas.", "An order with three items becomes three rows."),
            op("Um dia por loja", "One day per store", False, "Isso seria um fato resumido, não estas linhas.", "That would be a summarised fact, not these rows.")],
            pistas(("O que uma linha representa, segundo a exportação?", "What does a row represent, according to the export?"),
                    ("Leia de novo: “uma linha por…”.", "Read again: “one row per…”."),
                    ("Demonstração: “uma linha por item vendido em cada pedido” = **grão de item**. Declarar o grão é o passo 2 de Kimball.", "Walkthrough: “one row per item sold in each order” = **item grain**. Declaring the grain is Kimball's step 2.")),
            P("Grão declarado: agora as dimensões e os fatos se encaixam nele.", "Grain declared: now dimensions and facts fit into it.")),
        banc(P("Monte a constelação. Uma das tabelas tem outro grão e **não** é dimensão desta estrela.", "Build the constellation. One of the tables has a different grain and is **not** a dimension of this star."), EST_DESAFIO,
             pistas(("No centro: a tabela com números e várias chaves.", "In the centre: the table with numbers and several keys."),
                    ("Calendário por Data, Produtos, Lojas e Canais pelas suas Ids. E as Metas?", "Calendar by Date, Products, Stores and Channels by their Ids. And Targets?"),
                    ("Demonstração: **Vendas** no centro; liga Calendário (**Data**), Produtos (**ProdutoId**), Lojas (**LojaId**), Canais (**CanalId**); Metas: “**Nenhuma: não liga**”.", "Walkthrough: **Sales** in the centre; connect Calendar (**Date**), Products (**ProductId**), Stores (**StoreId**), Channels (**ChannelId**); Targets: “**None: doesn't connect**”.")),
             P("Tabelas com grão diferente viram fatos diferentes, que compartilham dimensões.", "Tables with a different grain become different facts that share dimensions.")),
        esc(P("No painel, alguém filtra **Cidade = Recife** na dimensão Lojas. O que acontece com a medida de receita?", "On the dashboard, someone filters **City = Recife** in the Stores dimension. What happens to the revenue measure?"), [
            op("Ela soma só as vendas das lojas de Recife", "It adds up only the sales of Recife stores", True, "O filtro desce de Lojas para Vendas pela LojaId.", "The filter flows from Stores to Sales through StoreId."),
            op("Nada, porque a cidade não está em Vendas", "Nothing, because the city isn't in Sales", False, "Não precisa estar: a relação leva o filtro até lá.", "It doesn't need to be: the relationship carries the filter there."),
            op("Ela filtra as lojas, mas o total continua o de todas", "It filters the stores, but the total stays the same", False, "O filtro chega ao fato e muda o total.", "The filter reaches the fact and changes the total.")],
            pistas(("Para que serve a linha entre Lojas e Vendas?", "What is the line between Stores and Sales for?"),
                    ("O filtro desce do 1 para o muitos.", "The filter flows from the one to the many."),
                    ("Demonstração: Recife → as LojaIds de Recife → **só as vendas dessas lojas** entram na soma.", "Walkthrough: Recife → Recife's StoreIds → **only those stores' sales** go into the sum.")),
            P("Modelo pronto: as perguntas “X por Y” funcionam com um clique.", "Model ready: “X by Y” questions work with one click."), quem=Q_OTAVIO),
    ],
    "diario": P("Modelar: processo → **grão** → dimensões → fatos. Grão diferente = outro fato, que compartilha dimensões.", "Modelling: process → **grain** → dimensions → facts. Different grain = another fact that shares dimensions."),
}

# ===================================================================================================
# MUNDO 04 · MEASURES (MEDIDAS)
# ===================================================================================================
T_V4 = tabela(P("Vendas", "Sales"),
              [col("loja", "Loja", "Store"), col("pedido", "Pedido", "Order"), col("cliente", "Cliente", "Customer"), col("un", "Unidades", "Units", "num"), col("receita", "Receita", "Revenue", "moeda")],
              [["A", "1001", "Ana", 3, 30], ["A", "1001", "Ana", 1, 12], ["A", "1002", "Bruno", 2, 20],
               ["B", "1003", "Carla", 5, 60], ["B", "1004", "Ana", 1, 15], ["B", "1004", "Ana", 2, 24]])
T_KPI = tabela(P("Lojas", "Stores"), [col("loja", "Loja", "Store"), col("un", "Unidades", "Units", "num"), col("preco", "Preço", "Price", "moeda"), col("receita", "Receita", "Revenue", "moeda")],
               [[P("Loja A", "Store A"), 100, 10, 1000], [P("Loja B", "Store B"), 50, 20, 1000]])
T_KPI_C = tabela(P("Lojas", "Stores"), [col("loja", "Loja", "Store"), col("un", "Unidades", "Units", "num"), col("preco", "Preço", "Price", "moeda"), col("receita", "Receita", "Revenue", "moeda")],
                 [[P("Loja A", "Store A"), 100, 10, 1000], [P("Loja B", "Store B"), 50, 20, 1000], [P("Loja C", "Store C"), 0, None, 0]])
PRECO_MEDIO = {"div": [{"f": "SOMA", "c": "receita"}, {"f": "SOMA", "c": "un"}]}


def medida(t, alvo, nome, inicial, funcoes=("SOMA", "MEDIA", "CONTLINHAS", "CONTDISTINTA"), filtro="loja", razao=False, ok=None, fb=None, formato=None):
    d = {"tipo": "medida", **t, "alvo": alvo, "nome": nome, "inicial": inicial, "funcoes": list(funcoes), "filtro": filtro, "razao": razao}
    if ok:
        d["ok"] = ok
    if fb:
        d["fb"] = fb
    if formato:
        d["formato"] = formato
    return d


l_soma = {
    "id": "soma-e-contagem", "mundo": "04", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Soma e contagem", "Sums and counts"),
    "seo": {"slug": "medidas-power-bi-soma-contagem",
            "titulo": P("Medidas no Power BI: SUM, COUNTROWS e contagem (aula grátis)", "Power BI measures: SUM, COUNTROWS and counts (free lesson)"),
            "descricao": P("Uma medida responde a uma pergunta e se recalcula a cada filtro. Pratique SUM, COUNTROWS e contagem distinta num montador de medidas, grátis e do zero.",
                           "A measure answers a question and recalculates with every filter. Practise SUM, COUNTROWS and distinct counts in a measure builder, free and from zero.")},
    "cartoes": [
        cartao(P("Com o modelo pronto, chegou a hora das **medidas**: cálculos com nome que respondem a uma pergunta. “Receita” é a soma da coluna Receita de Vendas, e ela se recalcula sozinha quando você filtra uma loja.",
                 "With the model ready, it's time for **measures**: named calculations that answer a question. “Revenue” is the sum of the Sales Revenue column, and it recalculates by itself when you filter a store."),
               titulo=P("Um cálculo com nome", "A named calculation"),
               termo=(P("Medida", "Measure"), P("Cálculo com nome (Receita, Pedidos, Ticket médio) que se recalcula para cada filtro do painel.", "A named calculation (Revenue, Orders, Average order value) that recalculates for each dashboard filter.")),
               formula=P("Receita = SUM(Vendas[Receita])", "Revenue = SUM(Sales[Revenue])")),
        cartao(P("Três funções resolvem muita coisa: **SUM** (soma) soma uma coluna, **COUNTROWS** (contar linhas) conta as linhas e **DISTINCTCOUNT** (contagem distinta) conta valores diferentes. No Power BI, o nome das funções é em inglês mesmo com o programa em português, e a vírgula separa as partes da fórmula. Lembra do grão? Aqui um pedido pode ter várias linhas.",
                 "Three functions solve a lot: **SUM** adds up a column, **COUNTROWS** counts rows and **DISTINCTCOUNT** counts different values. In Power BI, function names are in English in every language of the program, and by default a comma separates the parts of a formula. Remember the grain? Here one order can have several rows."),
               titulo=P("Somar e contar", "Adding and counting"), bancada=dados(T_V4)),
    ],
    "exercicios": [
        banc(P("Monte a medida **Receita**. Ela começa contando linhas; troque a função e a coluna até ela somar a receita. Depois teste o segmentador de lojas.", "Build the **Revenue** measure. It starts out counting rows; change the function and column until it adds up revenue. Then try the store slicer."),
             medida(T_V4, {"f": "SOMA", "c": "receita"}, P("Receita", "Revenue"), {"f": "CONTLINHAS"},
                    ok=P("SUM(Vendas[Receita]): 161 no total, 62 na loja A e 99 na B. A mesma medida serve para todos os filtros.", "SUM(Sales[Revenue]): 161 in total, 62 in store A and 99 in B. The same measure works for every filter.")),
             pistas(("Receita é um valor que se soma.", "Revenue is a value that gets added up."),
                    ("Escolha a função SUM e a coluna Receita.", "Choose the SUM function and the Revenue column."),
                    ("Demonstração: **SUM(Vendas[Receita])** = 30 + 12 + 20 + 60 + 15 + 24 = 161.", "Walkthrough: **SUM(Sales[Revenue])** = 30 + 12 + 20 + 60 + 15 + 24 = 161.")),
             P("Escreva a medida uma vez; o filtro escolhe as linhas.", "Write the measure once; the filter picks the rows.")),
        banc(P("Agora a medida **Pedidos**: quantos pedidos diferentes houve? Cuidado com o grão.", "Now the **Orders** measure: how many different orders were there? Mind the grain."),
             medida(T_V4, {"f": "CONTDISTINTA", "c": "pedido"}, P("Pedidos", "Orders"), {"f": "CONTLINHAS"},
                    ok=P("DISTINCTCOUNT(Vendas[Pedido]) = 4. COUNTROWS daria 6, porque os pedidos 1001 e 1004 têm duas linhas.", "DISTINCTCOUNT(Sales[Order]) = 4. COUNTROWS would give 6, because orders 1001 and 1004 have two rows."),
                    fb=P("Contar linhas conta itens. Para pedidos, conte os números de pedido diferentes.", "Counting rows counts items. For orders, count the different order numbers.")),
             pistas(("Um pedido pode ter mais de uma linha?", "Can an order have more than one row?"),
                    ("Você quer contar números de pedido diferentes.", "You want to count different order numbers."),
                    ("Demonstração: **DISTINCTCOUNT(Vendas[Pedido])**: 1001, 1002, 1003 e 1004 = 4.", "Walkthrough: **DISTINCTCOUNT(Sales[Order])**: 1001, 1002, 1003 and 1004 = 4.")),
             P("O grão decide a função: linha não é pedido quando o pedido tem vários itens.", "The grain decides the function: a row isn't an order when the order has several items.")),
        esc(P("Qual a diferença entre **COUNTROWS(Vendas)** e **DISTINCTCOUNT(Vendas[Cliente])**?", "What's the difference between **COUNTROWS(Sales)** and **DISTINCTCOUNT(Sales[Customer])**?"), [
            op("A primeira conta compras (linhas); a segunda conta pessoas diferentes", "The first counts purchases (rows); the second counts different people", True, "A Ana aparece três vezes, mas é uma cliente.", "Ana appears three times, but she's one customer."),
            op("São iguais", "They're the same", False, "Se um cliente compra várias vezes, os números diferem.", "If a customer buys several times, the numbers differ."),
            op("A segunda soma os clientes; a primeira conta quantas lojas venderam", "The second adds up the customers; the first counts how many stores sold", False, "Nomes não se somam; a contagem distinta conta quantos são.", "Names don't add up; a distinct count counts how many there are.")],
            pistas(("Quantas linhas tem a Ana?", "How many rows does Ana have?"),
                    ("Contar linhas conta cada compra dela; contar distintos conta ela uma vez.", "Counting rows counts each purchase; counting distinct counts her once."),
                    ("Demonstração: 6 linhas, mas só **3 clientes** (Ana, Bruno, Carla).", "Walkthrough: 6 rows, but only **3 customers** (Ana, Bruno, Carla).")),
            P("COUNTROWS conta acontecimentos; DISTINCTCOUNT conta coisas diferentes.", "COUNTROWS counts events; DISTINCTCOUNT counts different things."), bancada=dados(T_V4)),
    ],
    "diario": P("**Medida** = cálculo com nome que se recalcula por filtro. SUM soma; COUNTROWS conta linhas; DISTINCTCOUNT conta valores diferentes.", "**Measure** = named calculation that recalculates per filter. SUM adds; COUNTROWS counts rows; DISTINCTCOUNT counts different values."),
}

l_kpi = {
    "id": "o-kpi-inflado", "mundo": "04", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("O KPI inflado", "The inflated KPI"),
    "seo": {"slug": "media-ponderada-preco-medio-kpi",
            "titulo": P("Preço médio certo: média ponderada vs. média simples (aula grátis)", "The right average price: weighted vs. simple average (free lesson)"),
            "descricao": P("Loja A vende 100 a R$ 10, loja B vende 50 a R$ 20: o preço médio é R$ 13,33, não R$ 15. Aprenda média ponderada e razões em BI, com exercícios grátis.",
                           "Store A sells 100 at $10, store B sells 50 at $20: the average price is $13.33, not $15. Learn weighted averages and ratios in BI, with free exercises.")},
    "cartoes": [
        cartao(P("Caso clássico do observatório. **Loja A** vendeu 100 unidades a R$ 10. **Loja B** vendeu 50 unidades a R$ 20. O painel diz: preço médio **R$ 15**. Ele calculou a média dos dois preços.",
                 "A classic observatory case. **Store A** sold 100 units at $10. **Store B** sold 50 units at $20. The dashboard says: average price **$15**. It averaged the two prices."),
               titulo=P("O painel que exagerou", "The dashboard that exaggerated"), bancada=dados(T_KPI)),
        cartao(P("Mas a loja A vendeu o dobro de unidades! O preço médio **por unidade** é a receita total dividida pelas unidades: R$ 2.000 ÷ 150 = **R$ 13,33**. É a **média ponderada**: cada preço pesa pelo que vendeu. Na fórmula, **DIVIDE** é dividir.",
                 "But store A sold twice as many units! The average price **per unit** is total revenue divided by units: $2,000 ÷ 150 = **$13.33**. It's the **weighted average**: each price weighs by how much it sold. In the formula, **DIVIDE** does the division."),
               titulo=P("Cada preço com o seu peso", "Each price with its weight"),
               termo=(P("Média ponderada", "Weighted average"), P("Média em que cada valor pesa pela sua quantidade. Em BI: soma do numerador ÷ soma do denominador.", "An average where each value weighs by its quantity. In BI: sum of numerator ÷ sum of denominator.")),
               formula=P("Preço médio = DIVIDE(SUM(Lojas[Receita]), SUM(Lojas[Unidades]))", "Average price = DIVIDE(SUM(Stores[Revenue]), SUM(Stores[Units]))")),
    ],
    "exercicios": [
        num(P("Qual é a **receita total** das duas lojas?", "What is the **total revenue** of both stores?"), 2000,
            pistas(("Receita de cada loja = unidades × preço.", "Each store's revenue = units × price."),
                   ("A: 100 × 10. B: 50 × 20.", "A: 100 × 10. B: 50 × 20."),
                   ("Demonstração: 1.000 + 1.000 = **2.000**.", "Walkthrough: 1,000 + 1,000 = **2,000**.")),
            P("R$ 2.000 de receita, em 150 unidades.", "$2,000 in revenue, across 150 units."), unidade=P("R$", "$"), bancada=dados(T_KPI)),
        num(P("Qual é o **preço médio por unidade**? (Use duas casas decimais.)", "What is the **average price per unit**? (Use two decimal places.)"), 13.33,
            pistas(("Preço médio por unidade = receita total ÷ unidades totais.", "Average price per unit = total revenue ÷ total units."),
                   ("2.000 ÷ 150.", "2,000 ÷ 150."),
                   ("Demonstração: 2.000 ÷ 150 = **13,33**. A média simples (10 + 20) ÷ 2 = 15 ignora que a loja A vendeu o dobro.", "Walkthrough: 2,000 ÷ 150 = **13.33**. The simple average (10 + 20) ÷ 2 = 15 ignores that store A sold twice as much.")),
            P("R$ 13,33, não R$ 15: o painel inflava o preço em 12,5%.", "$13.33, not $15: the dashboard inflated the price by 12.5%."),
            erros=[erro(15, "Essa é a média simples dos preços. Cada loja vendeu quantidades diferentes: divida a receita total pelas unidades.", "That's the simple average of the prices. The stores sold different amounts: divide total revenue by units.")],
            tol=0.01, unidade=P("R$", "$"), bancada=dados(T_KPI)),
        banc(P("Conserte a medida do painel. Ela usa **AVERAGE(Preço)**: veja que ela até acerta com cada loja filtrada, e erra no total. Faça a razão certa.", "Fix the dashboard measure. It uses **AVERAGE(Price)**: notice it's even right with each store filtered, and wrong in the total. Build the right ratio."),
             medida(T_KPI, PRECO_MEDIO, P("Preço médio", "Average price"), {"f": "MEDIA", "c": "preco"}, funcoes=("SOMA", "MEDIA"), razao=True,
                    ok=P("DIVIDE(SUM(Receita), SUM(Unidades)): R$ 13,33 no total e o preço certo em cada loja.", "DIVIDE(SUM(Revenue), SUM(Units)): $13.33 in total and the right price in each store."),
                    fb=P("Use “Dividir por outra medida”: SUM da Receita no numerador e SUM das Unidades no denominador.", "Use “Divide by another measure”: SUM of Revenue on top and SUM of Units at the bottom.")),
             pistas(("O total precisa pesar cada loja pelas unidades.", "The total has to weigh each store by its units."),
                    ("Toque em “Dividir por outra medida”.", "Tap “Divide by another measure”."),
                    ("Demonstração: numerador **SUM(Receita)**, denominador **SUM(Unidades)** = 2.000 ÷ 150 = 13,33.", "Walkthrough: numerator **SUM(Revenue)**, denominator **SUM(Units)** = 2,000 ÷ 150 = 13.33.")),
             P("Razão em BI: some o de cima, some o de baixo, depois divida. Nunca tire a média de médias.", "Ratios in BI: add the top, add the bottom, then divide. Never average averages."),
             previsao=prev(P("Com o filtro só na **Loja A**, a medida AVERAGE(Preço) mostra…", "With the filter on **Store A** only, the AVERAGE(Price) measure shows…"),
                           [P("R$ 10, o preço certo da loja A", "$10, store A's right price"), P("R$ 15, a média das três linhas", "$15, the average of the three rows"), P("R$ 13,33", "$13.33")], 0,
                           P("Com uma loja só, média e média ponderada coincidem. O erro só aparece no total: por isso ele engana tanto.", "With a single store, average and weighted average match. The error only shows in the total: that's why it fools people so well."))),
    ],
    "diario": P("Preço médio = **soma da receita ÷ soma das unidades** (R$ 13,33), não a média dos preços (R$ 15). Não tire média de médias.", "Average price = **sum of revenue ÷ sum of units** ($13.33), not the average of prices ($15). Don't average averages."),
}

T_COMPRAS = tabela(P("Compras", "Purchases"), [col("n", "Compra", "Purchase"), col("cliente", "Cliente", "Customer")],
                   [["1", "Ana"], ["2", "Bruno"], ["3", "Ana"], ["4", "Carla"], ["5", "Diego"], ["6", "Bruno"], ["7", "Ana"]])

l_distinta = {
    "id": "contagem-distinta", "mundo": "04", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Contagem distinta", "Distinct counts"),
    "seo": {"slug": "contagem-distinta-distinctcount-ticket-medio",
            "titulo": P("Contagem distinta (DISTINCTCOUNT) e ticket médio certo (aula grátis)", "Distinct count (DISTINCTCOUNT) and the right average order value (free lesson)"),
            "descricao": P("Clientes não são compras: aprenda a contar valores distintos e a calcular o ticket médio por pedido sem cair no grão de item. Exercícios grátis, sem programar.",
                           "Customers aren't purchases: learn to count distinct values and calculate average order value without falling for the item grain. Free exercises, no coding.")},
    "cartoes": [
        cartao(P("A Ana compra toda semana. Se eu contar linhas, ela vira três clientes. **Contagem distinta** conta cada valor diferente uma vez só: pessoas, pedidos, produtos.",
                 "Ana buys every week. If I count rows, she turns into three customers. A **distinct count** counts each different value only once: people, orders, products."),
               titulo=P("A Ana não é três", "Ana isn't three people"),
               termo=(P("Contagem distinta", "Distinct count"), P("Quantos valores diferentes uma coluna tem. Ana, Ana, Bruno = 2.", "How many different values a column has. Ana, Ana, Bruno = 2."))),
        cartao(P("Com ela sai o **ticket médio** certo: receita ÷ **pedidos distintos**. Dividir pelas linhas daria um ticket menor, porque cada item de um pedido vira uma linha.",
                 "With it comes the right **average order value**: revenue ÷ **distinct orders**. Dividing by rows would give a smaller value, because each item of an order becomes a row."),
               titulo=P("O ticket médio certo", "The right average order value"),
               formula=P("Ticket médio = DIVIDE(SUM(Vendas[Receita]), DISTINCTCOUNT(Vendas[Pedido]))", "Average order value = DIVIDE(SUM(Sales[Revenue]), DISTINCTCOUNT(Sales[Order]))")),
    ],
    "exercicios": [
        num(P("Nesta lista de compras, quantos **clientes diferentes** existem?", "In this list of purchases, how many **different customers** are there?"), 4,
            pistas(("Não conte as compras: conte os nomes diferentes.", "Don't count purchases: count the different names."),
                   ("Ana aparece três vezes, Bruno duas.", "Ana appears three times, Bruno twice."),
                   ("Demonstração: Ana, Bruno, Carla e Diego = **4 clientes**, em 7 compras.", "Walkthrough: Ana, Bruno, Carla and Diego = **4 customers**, in 7 purchases.")),
            P("7 compras, 4 clientes.", "7 purchases, 4 customers."),
            erros=[erro(7, "7 é o número de compras (linhas). Ana e Bruno compraram mais de uma vez.", "7 is the number of purchases (rows). Ana and Bruno bought more than once.")],
            unidade=P("clientes", "customers"), bancada=dados(T_COMPRAS)),
        banc(P("Monte o **Ticket médio por pedido**. A medida atual divide a receita pelas **linhas**: conserte o denominador.", "Build **Average order value**. The current measure divides revenue by **rows**: fix the denominator."),
             medida(T_V4, {"div": [{"f": "SOMA", "c": "receita"}, {"f": "CONTDISTINTA", "c": "pedido"}]}, P("Ticket médio", "Average order value"),
                    {"div": [{"f": "SOMA", "c": "receita"}, {"f": "CONTLINHAS"}]}, funcoes=("SOMA", "CONTLINHAS", "CONTDISTINTA"), razao=True,
                    ok=P("161 ÷ 4 pedidos = R$ 40,25. Dividir por 6 linhas dava R$ 26,83, um ticket que não existe.", "161 ÷ 4 orders = $40.25. Dividing by 6 rows gave $26.83, an order value that doesn't exist."),
                    fb=P("O denominador precisa contar pedidos, não linhas: DISTINCTCOUNT de Pedido.", "The denominator has to count orders, not rows: DISTINCTCOUNT of Order.")),
             pistas(("Quantas linhas tem o pedido 1001?", "How many rows does order 1001 have?"),
                    ("Troque COUNTROWS por DISTINCTCOUNT no denominador.", "Swap COUNTROWS for DISTINCTCOUNT in the denominator."),
                    ("Demonstração: **DIVIDE(SUM(Receita), DISTINCTCOUNT(Pedido))** = 161 ÷ 4 = 40,25.", "Walkthrough: **DIVIDE(SUM(Revenue), DISTINCTCOUNT(Order))** = 161 ÷ 4 = 40.25.")),
             P("Ticket médio = receita ÷ pedidos distintos.", "Average order value = revenue ÷ distinct orders.")),
        esc(P("Somei os clientes de cada loja: **2 na A + 2 na B = 4**. Mas o total diz **3**. A medida está errada?", "I added up each store's customers: **2 in A + 2 in B = 4**. But the total says **3**. Is the measure wrong?"), [
            op("Não: a Ana comprou nas duas lojas. Ela conta em cada loja, mas uma vez só no total", "No: Ana bought at both stores. She counts in each store, but only once in the total", True,
               "Contagem distinta não se soma entre filtros: o total recalcula.", "Distinct counts don't add up across filters: the total recalculates."),
            op("Sim, o total deveria ser 4", "Yes, the total should be 4", False,
               "4 contaria a Ana duas vezes.", "4 would count Ana twice."),
            op("Sim, deveria ser 6", "Yes, it should be 6", False,
               "6 é o número de linhas.", "6 is the number of rows.")],
            pistas(("Quem aparece nas duas lojas?", "Who appears in both stores?"),
                    ("A pergunta do total é: quantas pessoas diferentes compraram em qualquer loja?", "The total's question is: how many different people bought at any store?"),
                    ("Demonstração: A = {Ana, Bruno}, B = {Carla, Ana}. Juntando: **{Ana, Bruno, Carla} = 3**.", "Walkthrough: A = {Ana, Bruno}, B = {Carla, Ana}. Together: **{Ana, Bruno, Carla} = 3**.")),
            P("Por isso a medida é calculada em cada contexto, e não somando as linhas do visual.", "That's why the measure is calculated in each context, not by adding up the visual's rows."), quem=Q_LIA, bancada=dados(T_V4)),
    ],
    "diario": P("**DISTINCTCOUNT** conta coisas diferentes. Ticket médio = receita ÷ pedidos distintos. Contagem distinta **não se soma** entre filtros.", "**DISTINCTCOUNT** counts different things. Average order value = revenue ÷ distinct orders. Distinct counts **don't add up** across filters."),
}

T_MES = tabela(P("Receita por mês", "Revenue by month"), [col("mes", "Mês", "Month"), col("loja", "Loja", "Store"), col("receita", "Receita", "Revenue", "moeda")],
               [[P("Jan", "Jan"), "A", 100], [P("Jan", "Jan"), "B", 80], [P("Fev", "Feb"), "A", 120], [P("Fev", "Feb"), "B", 90], [P("Mar", "Mar"), "A", 70]])
T_ENTREGAS = tabela(P("Entregas", "Deliveries"), [col("loja", "Loja", "Store"), col("pedido", "Pedido", "Order"), col("atraso", "Atrasou (1 = sim)", "Late (1 = yes)", "num")],
                    [["A", "2001", 1], ["A", "2002", 0], ["A", "2003", 0], ["A", "2004", 1], ["B", "2005", 0], ["B", "2006", 0], ["B", "2007", 1]])

l_contexto = {
    "id": "contexto-de-filtro", "mundo": "04", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Contexto de filtro", "Filter context"),
    "seo": {"slug": "contexto-de-filtro-dax-power-bi",
            "titulo": P("Contexto de filtro no DAX e no Power BI, explicado do zero (aula grátis)", "Filter context in DAX and Power BI, explained from zero (free lesson)"),
            "descricao": P("A mesma medida dá um valor em cada célula do painel: é o contexto de filtro. Entenda como as medidas se recalculam e por que razões não se somam. Grátis.",
                           "The same measure gives a value in each dashboard cell: that's filter context. Understand how measures recalculate and why ratios don't add up. Free.")},
    "cartoes": [
        cartao(P("Num painel, a medida Receita aparece em vários lugares: no total, na linha da loja A, na coluna de fevereiro. O valor muda em cada um, mas a medida é a **mesma**. O que muda é o **contexto de filtro**: as linhas que sobram depois dos filtros daquele ponto.",
                 "On a dashboard, the Revenue measure shows up in several places: in the total, in store A's row, in February's column. The value changes in each one, but the measure is the **same**. What changes is the **filter context**: the rows left after that spot's filters."),
               titulo=P("Uma medida, muitos valores", "One measure, many values"),
               termo=(P("Contexto de filtro", "Filter context"), P("O conjunto de filtros ativos num ponto do painel (loja, mês, categoria). A medida é calculada só com as linhas que passam por eles.", "The set of active filters at one spot of the dashboard (store, month, category). The measure is calculated only with the rows that pass them."))),
        cartao(P("Por isso razões precisam ser medidas, e não colunas somadas. Somar a porcentagem de atraso das lojas não dá a porcentagem da rede: em cada contexto, a razão precisa ser **recalculada**.",
                 "That's why ratios must be measures, not summed columns. Adding up the stores' late percentages doesn't give the network's percentage: in each context, the ratio must be **recalculated**."),
               titulo=P("Razões se recalculam", "Ratios get recalculated"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        num(P("Com o filtro **Mês = Fev**, quanto dá a medida Receita?", "With the filter **Month = Feb**, what does the Revenue measure give?"), 210,
            pistas(("Fique só com as linhas de fevereiro.", "Keep only February's rows."),
                   ("Fevereiro tem uma linha da loja A e uma da B.", "February has one row for store A and one for B."),
                   ("Demonstração: Fev A 120 + Fev B 90 = **210**.", "Walkthrough: Feb A 120 + Feb B 90 = **210**.")),
            P("O contexto (Fev) escolheu as linhas; a medida (SUM) fez o resto.", "The context (Feb) picked the rows; the measure (SUM) did the rest."),
            erros=[erro(460, "Esse é o total sem filtro. O filtro deixa só fevereiro.", "That's the unfiltered total. The filter keeps only February."),
                   erro(120, "Essa é só a loja A. O filtro de mês mantém as duas lojas.", "That's only store A. The month filter keeps both stores.")],
            unidade=P("R$", "$"), bancada=dados(T_MES)),
        banc(P("Monte a medida **% de atraso**: pedidos atrasados ÷ total de pedidos. Ela precisa acertar no total e em cada loja.", "Build the **% late** measure: late orders ÷ total orders. It has to be right in the total and in each store."),
             medida(T_ENTREGAS, {"div": [{"f": "SOMA", "c": "atraso"}, {"f": "CONTLINHAS"}]}, P("% de atraso", "% late"), {"f": "SOMA", "c": "atraso"},
                    funcoes=("SOMA", "MEDIA", "CONTLINHAS"), razao=True, formato="pct",
                    ok=P("3 de 7 no total (42,9%), 2 de 4 na loja A (50%) e 1 de 3 na B (33,3%). Repare: 50% + 33,3% não dá 42,9%.", "3 of 7 in total (42.9%), 2 of 4 in store A (50%) and 1 of 3 in B (33.3%). Notice: 50% + 33.3% isn't 42.9%."),
                    fb=P("Divida a soma dos atrasos (1 = atrasou) pela contagem de pedidos.", "Divide the sum of late flags (1 = late) by the count of orders.")),
             pistas(("Quantos pedidos atrasaram? Quantos pedidos existem?", "How many orders were late? How many orders are there?"),
                    ("Atrasou vale 1 ou 0: somar dá os atrasados.", "Late is 1 or 0: adding gives the late ones."),
                    ("Demonstração: **DIVIDE(SUM(Atrasou), COUNTROWS(Entregas))** = 3 ÷ 7.", "Walkthrough: **DIVIDE(SUM(Late), COUNTROWS(Deliveries))** = 3 ÷ 7.")),
             P("A razão recalculada em cada contexto nunca se soma: ela se refaz.", "A ratio recalculated in each context never adds up: it gets redone."),
             previsao=prev(P("A loja A tem 50% de atraso e a B, 33,3%. A rede inteira tem…", "Store A is 50% late and B, 33.3%. The whole network is…"),
                           [P("42,9%: 3 atrasos em 7 pedidos", "42.9%: 3 late out of 7 orders"), P("83,3%: 50 + 33,3", "83.3%: 50 + 33.3"), P("41,7%: a média entre 50% e 33,3%", "41.7%: the average of 50% and 33.3%")], 0,
                           P("A razão da rede é recalculada com todas as linhas: 3 ÷ 7.", "The network's ratio is recalculated with all rows: 3 ÷ 7."))),
        esc(P("Calculei o preço médio da rede **somando** o preço médio de cada loja: R$ 10 + R$ 20 = R$ 30. Pode?", "I calculated the network's average price by **adding** each store's average price: $10 + $20 = $30. Is that OK?"), [
            op("Não: razões não se somam. Recalcule no total: soma da receita ÷ soma das unidades", "No: ratios don't add up. Recalculate in the total: sum of revenue ÷ sum of units", True,
               "No total, a medida usa todas as linhas de uma vez.", "In the total, the measure uses all rows at once."),
            op("Pode, se as duas lojas forem do mesmo tamanho e venderem a mesma quantidade de unidades no mês", "Yes, if the two stores are the same size and sell the same number of units in the month", False,
               "Nem assim: somar dois preços dá um preço que ninguém cobra.", "Not even then: adding two prices gives a price nobody charges."),
            op("Pode, desde que arredonde", "Yes, as long as you round", False,
               "Arredondar não conserta uma soma que não faz sentido.", "Rounding doesn't fix a sum that makes no sense.")],
            pistas(("Algum produto custa R$ 30?", "Does any product cost $30?"),
                    ("No total, a pergunta é a mesma: receita ÷ unidades, com todas as linhas.", "In the total, the question is the same: revenue ÷ units, with all rows."),
                    ("Demonstração: total = 2.000 ÷ 150 = **R$ 13,33**. Somar razões é o erro mais comum de painel.", "Walkthrough: total = 2,000 ÷ 150 = **$13.33**. Adding ratios is the most common dashboard error.")),
            P("Em cada contexto, inclusive o total, a medida é recalculada do zero.", "In every context, including the total, the measure is recalculated from scratch."), quem=Q_LIA),
    ],
    "diario": P("**Contexto de filtro** = as linhas que sobram num ponto do painel. A medida se recalcula em cada um; razões **não se somam**.", "**Filter context** = the rows left at one spot of the dashboard. The measure recalculates in each one; ratios **don't add up**."),
}

d_measures = {
    "id": "desafio-loja-sem-vendas", "mundo": "04", "tipo": "desafio", "minutos": 7, "quem": Q_OWL,
    "titulo": P("Desafio: a loja sem vendas", "Challenge: the store with no sales"),
    "exercicios": [
        banc(P("A rede abriu a **Loja C**, que ainda não vendeu nada. Monte o **Preço médio** de forma que ele continue certo no total **e** com a Loja C filtrada.", "The network opened **Store C**, which hasn't sold anything yet. Build **Average price** so it stays right in the total **and** with Store C filtered."),
             medida(T_KPI_C, PRECO_MEDIO, P("Preço médio", "Average price"), {"f": "MEDIA", "c": "preco"}, funcoes=("SOMA", "MEDIA", "CONTLINHAS"), razao=True,
                    ok=P("Total: R$ 13,33. Loja C: em branco, porque DIVIDE não divide por zero unidades.", "Total: $13.33. Store C: blank, because DIVIDE doesn't divide by zero units."),
                    fb=P("Lembre do KPI inflado: receita somada ÷ unidades somadas.", "Remember the inflated KPI: summed revenue ÷ summed units.")),
             pistas(("É o mesmo problema do KPI inflado, com uma loja a mais.", "It's the same problem as the inflated KPI, with one more store."),
                    ("Use a divisão: SUM da Receita ÷ SUM das Unidades.", "Use the division: SUM of Revenue ÷ SUM of Units."),
                    ("Demonstração: **DIVIDE(SUM(Receita), SUM(Unidades))** = 2.000 ÷ 150 no total; na Loja C, 0 ÷ 0 vira **em branco**.", "Walkthrough: **DIVIDE(SUM(Revenue), SUM(Units))** = 2,000 ÷ 150 in total; in Store C, 0 ÷ 0 becomes **blank**.")),
             P("A Loja C não muda o total: soma zero em cima e zero embaixo.", "Store C doesn't change the total: it adds zero on top and zero at the bottom.")),
        esc(P("Com o filtro na Loja C, DIVIDE mostra **(em branco)**. Por que isso é melhor do que mostrar **0**?", "With the filter on Store C, DIVIDE shows **(blank)**. Why is that better than showing **0**?"), [
            op("Zero diria “vendeu de graça”; em branco diz “não há vendas para calcular”", "Zero would say “sold for free”; blank says “there are no sales to calculate”", True,
               "Em branco é honesto: não existe preço médio sem unidades.", "Blank is honest: there's no average price without units."),
            op("Porque em branco é mais bonito", "Because blank looks nicer", False, "Não é estética: é o que o número significa.", "It's not about looks: it's about what the number means."),
            op("Porque zero quebra o painel: o gráfico não consegue desenhar uma barra sem altura", "Because zero breaks the dashboard: the chart cannot draw a bar that has no height at all", False, "Zero não quebra; ele mente.", "Zero doesn't break it; it lies.")],
            pistas(("O que significaria um preço médio de R$ 0?", "What would an average price of $0 mean?"),
                    ("Dá para calcular preço médio sem nenhuma unidade vendida?", "Can you calculate an average price with no units sold?"),
                    ("Demonstração: preço R$ 0 = produto grátis. Sem unidades, **não existe** preço médio: o certo é em branco.", "Walkthrough: price $0 = free product. With no units, there **is no** average price: blank is right.")),
            P("Ausência de dado não é zero: o painel deve mostrar a diferença.", "Missing data isn't zero: the dashboard must show the difference."), quem=Q_OTAVIO),
        num(P("E se alguém usar **AVERAGE(Preço)** só nas lojas que têm preço? Qual seria o “preço médio” no total? (Esse é o número errado que ia para a reunião.)", "And if someone uses **AVERAGE(Price)** only on stores that have a price? What would the total “average price” be? (That's the wrong number heading for the meeting.)"), 15,
            pistas(("AVERAGE ignora o vazio da Loja C.", "AVERAGE ignores Store C's blank."),
                   ("Sobram os preços 10 e 20.", "Prices 10 and 20 remain."),
                   ("Demonstração: (10 + 20) ÷ 2 = **15**, contra os R$ 13,33 certos.", "Walkthrough: (10 + 20) ÷ 2 = **15**, against the correct $13.33.")),
            P("R$ 15: o mesmo KPI inflado, agora você sabe reconhecer.", "$15: the same inflated KPI, now you know how to spot it."),
            erros=[erro(13.33, "Esse é o valor certo. A pergunta é: quanto daria a medida errada, AVERAGE(Preço)?", "That's the right value. The question is: what would the wrong measure, AVERAGE(Price), give?"),
                   erro(10, "Você tratou a Loja C como preço zero: (10 + 20 + 0) ÷ 3. AVERAGE ignora o vazio.", "You treated Store C as price zero: (10 + 20 + 0) ÷ 3. AVERAGE ignores blanks.")],
            tol=0.01, unidade=P("R$", "$"), bancada=dados(T_KPI_C)),
        esc(P("Última etapa: escrever a definição no **dicionário de indicadores** do observatório. Qual fica?", "Last step: write the definition in the observatory's **indicator dictionary**. Which one goes in?"), [
            op("Preço médio por unidade = soma da receita ÷ soma das unidades vendidas; em branco quando não há unidades", "Average price per unit = sum of revenue ÷ sum of units sold; blank when there are no units", True,
               "Diz o cálculo, o grão (por unidade) e o caso limite. Rastreável.", "It states the calculation, the grain (per unit) and the edge case. Traceable."),
            op("Preço médio = média simples dos preços médios de cada loja; zero quando a loja não vendeu nada no período", "Average price = simple average of each store's average price; zero when the store sold nothing in the period", False,
               "Essa é exatamente a definição do KPI inflado.", "That's exactly the inflated KPI's definition."),
            op("Preço médio = o número que aparece no painel", "Average price = the number that shows on the dashboard", False,
               "Definição circular: não diz como calcular nem quando não existe.", "A circular definition: it says neither how to calculate it nor when it doesn't exist.")],
            pistas(("Uma boa definição diz o cálculo e o que fazer no caso estranho.", "A good definition states the calculation and what to do in the odd case."),
                    ("Lembre do zero que vira em branco.", "Remember the zero that becomes blank."),
                    ("Demonstração: **soma da receita ÷ soma das unidades, em branco sem unidades**: qualquer pessoa refaz o número.", "Walkthrough: **sum of revenue ÷ sum of units, blank with no units**: anyone can redo the number.")),
            P("Pergunta, dados limpos, modelo e medida que não engana: você fechou os quatro primeiros mundos do observatório.", "Question, clean data, model and an honest measure: you've closed the observatory's first four worlds.")),
    ],
    "diario": P("Medida robusta: razão com **DIVIDE** (em branco sem denominador), certa em **todo** contexto e escrita no dicionário.", "Robust measure: a ratio with **DIVIDE** (blank with no denominator), right in **every** context and written in the dictionary."),
}

# ===================================================================================================
# MUNDOS: os 12 do GDD, todos jogáveis (a lista de aulas previstas ficou como registro do plano)
# ===================================================================================================
MUNDOS = [
    # (número, nome do GDD, ato, título PT/EN, cor, competência PT/EN, missão PT/EN, aulas previstas)
    ("01", "Brief", 1, ("Pergunta", "Question"), "#E6B347",
     ("Pergunta de negócio e árvore de métricas", "Business question and metric tree"),
     ("Traduzir uma demanda vaga em objetivo mensurável.", "Turn a vague request into a measurable goal."), []),
    ("02", "Data", 1, ("Dados", "Data"), "#6CC3D5",
     ("Grão, chaves, qualidade e contexto", "Grain, keys, quality and context"),
     ("Detectar duplicação numa tabela de vendas.", "Spot duplication in a sales table."), []),
    ("03", "Model", 1, ("Modelo", "Model"), "#9C8BD0",
     ("Fatos, dimensões e esquema estrela", "Facts, dimensions and star schema"),
     ("Montar um modelo dimensional para as vendas.", "Build a dimensional model for sales."), []),
    ("04", "Measures", 2, ("Medidas", "Measures"), "#E39A7A",
     ("Soma, razões, distintos e contexto de filtro", "Sums, ratios, distinct counts and filter context"),
     ("Definir KPIs e as medidas que os calculam.", "Define KPIs and the measures behind them."), []),
    ("05", "Time", 2, ("Tempo", "Time"), "#8FD8E6",
     ("Calendário, YTD, MoM e YoY", "Calendar, YTD, MoM and YoY"),
     ("Comparar períodos equivalentes sem distorcer o resultado.", "Compare equivalent periods without distorting the result."),
     [("A tabela calendário", "The calendar table"), ("Acumulado no ano (YTD)", "Year to date (YTD)"), ("Mês contra mês e ano contra ano", "Month over month and year over year"), ("Períodos equivalentes e meses incompletos", "Equivalent periods and incomplete months")]),
    ("06", "Dashboard", 2, ("Painel", "Dashboard"), "#F0C76A",
     ("Visualização, hierarquia e acessibilidade", "Visualisation, hierarchy and accessibility"),
     ("Construir um painel feito para tomar decisões.", "Build a dashboard made for making decisions."),
     [("O gráfico certo para a pergunta", "The right chart for the question"), ("Hierarquia: do resumo ao detalhe", "Hierarchy: from summary to detail"), ("Eixos honestos e cores com sentido", "Honest axes and meaningful colours"), ("Painel acessível: contraste e texto alternativo", "Accessible dashboards: contrast and alt text")]),
    ("07", "DAX", 3, ("DAX", "DAX"), "#B7A6E6",
     ("Medidas, contexto de linha e de filtro, CALCULATE", "Measures, row and filter context, CALCULATE"),
     ("Interpretar medidas em laboratório.", "Interpret measures in the lab."),
     [("Contexto de linha e colunas calculadas", "Row context and calculated columns"), ("CALCULATE: mudando o filtro", "CALCULATE: changing the filter"), ("ALL e a porcentagem do total", "ALL and percentage of total"), ("Iteradores: SUMX e AVERAGEX", "Iterators: SUMX and AVERAGEX")]),
    ("08", "Drivers", 3, ("Fatores", "Drivers"), "#7FC8A9",
     ("Volume, preço, mix e decomposição", "Volume, price, mix and decomposition"),
     ("Explicar a variação da receita.", "Explain a change in revenue."),
     [("Efeito volume", "Volume effect"), ("Efeito preço", "Price effect"), ("Efeito mix", "Mix effect"), ("A ponte de variação (waterfall)", "The variance bridge (waterfall)")]),
    ("09", "Forecast", 3, ("Previsão", "Forecast"), "#F2A33A",
     ("Linha de base, cenários e erro", "Baseline, scenarios and error"),
     ("Apresentar uma projeção com os seus limites.", "Present a projection with its limits."),
     [("Linha de base ingênua", "Naive baseline"), ("Sazonalidade", "Seasonality"), ("Cenários otimista e pessimista", "Optimistic and pessimistic scenarios"), ("Medir o erro da previsão", "Measuring forecast error")]),
    ("10", "Story", 4, ("História", "Story"), "#E9967A",
     ("Storytelling, segmentação e recomendações", "Storytelling, segmentation and recommendations"),
     ("Escrever uma síntese executiva.", "Write an executive summary."),
     [("A mensagem em uma frase", "The message in one sentence"), ("Segmentar para achar a causa", "Segmenting to find the cause"), ("Da análise à recomendação", "From analysis to recommendation"), ("A síntese executiva", "The executive summary")]),
    ("11", "Govern", 4, ("Governança", "Governance"), "#6CA9D5",
     ("Dicionário, segurança, linhagem e qualidade", "Dictionary, security, lineage and quality"),
     ("Publicar uma definição rastreável.", "Publish a traceable definition."),
     [("O dicionário de indicadores", "The indicator dictionary"), ("Linhagem: de onde vem o número", "Lineage: where the number comes from"), ("Segurança por linha", "Row-level security"), ("Monitorar a qualidade", "Monitoring quality")]),
    ("12", "Intelligence", 4, ("Inteligência", "Intelligence"), "#F4EAD6",
     ("Caso empresarial integrador", "Integrating business case"),
     ("Construir um painel e defender uma decisão.", "Build a dashboard and defend a decision."),
     [("O caso da rede Mercúrio", "The Mercury network case"), ("Modelo e medidas do caso", "The case's model and measures"), ("Painel e análise de variação", "Dashboard and variance analysis"), ("Defender a decisão para a diretoria", "Defending the decision to the board")]),
]
ABERTURAS = {
    "01": P("Chegam ao observatório pedidos vagos como “um painel com tudo”. Antes de olhar dados, você aprende a perguntar: que decisão esse número vai mudar? E separa vaidade de indicador.",
            "Vague requests like “a dashboard with everything” reach the observatory. Before looking at data, you learn to ask: which decision will this number change? And you tell vanity from indicator."),
    "02": P("Os dados chegaram, e com eles as armadilhas: linhas que não são o que parecem, nomes repetidos, vendas em dobro e meses pela metade. Aqui você aprende a desconfiar antes de somar.",
            "The data arrived, and with it the traps: rows that aren't what they seem, repeated names, doubled sales and half-finished months. Here you learn to be suspicious before adding up."),
    "03": P("A parte preferida da Owl: transformar tabelas soltas numa constelação. Fato no centro, dimensões em volta, e cada linha feita por uma chave.",
            "Owl's favourite part: turning loose tables into a constellation. Fact in the centre, dimensions around, and each line made by a key."),
    "04": P("Com o modelo de pé, chegam as medidas: somar, contar, dividir sem enganar ninguém. O famoso KPI inflado mora aqui, e você vai desmascará-lo.",
            "With the model standing, the measures arrive: adding, counting and dividing without fooling anyone. The famous inflated KPI lives here, and you'll unmask it."),
}
LICOES = {
    "01": [l_pergunta, l_vaidade, l_arvore, l_objetivo], "02": [l_linha, l_chaves, l_duplicatas, l_qualidade],
    "03": [l_fato, l_estrela, l_filtro, l_gigante], "04": [l_soma, l_kpi, l_distinta, l_contexto],
}
DESAFIOS = {"01": d_brief, "02": d_data, "03": d_model, "04": d_measures}

# Mundos 05 a 12: conteúdo em arquivos próprios (mesmas peças de conteudo_base.py)
from mundos_05_08 import ABERTURAS_05_08, LICOES_05_08, DESAFIOS_05_08  # noqa: E402
ABERTURAS.update(ABERTURAS_05_08)
LICOES.update(LICOES_05_08)
DESAFIOS.update(DESAFIOS_05_08)
from mundos_09_12 import ABERTURAS_09_12, LICOES_09_12, DESAFIOS_09_12  # noqa: E402
ABERTURAS.update(ABERTURAS_09_12)
LICOES.update(LICOES_09_12)
DESAFIOS.update(DESAFIOS_09_12)


def mundos():
    out = []
    for no, nome, ato, titulo, cor, comp, missao, aulas in MUNDOS:
        m = {"numero": no, "nome": nome, "ato": ato, "titulo": P(*titulo), "cor": cor, "competencia": P(*comp), "missao": P(*missao)}
        if no in LICOES:
            m.update({"jogavel": True, "abertura": ABERTURAS[no], "licoes": [x["id"] for x in LICOES[no]], "desafio": DESAFIOS[no]["id"]})
        else:
            m.update({"jogavel": False, "aulas": [P(*a) for a in aulas]})
        out.append(m)
    return out


TODAS = [x for no in LICOES for x in LICOES[no] + [DESAFIOS[no]]]
TIPOS_BANCADA = {"dados", "classificar", "ordenar", "arvore", "linhas", "estrela", "medida", "tabela",
                 "grafico", "periodo", "painel", "dax", "ponte", "previsao", "segmentar"}


def conferir_conteudo():
    """Checagens que o CI faz: ids únicos, uma opção certa com retorno em cada alternativa, pistas em 3 degraus,
    bancadas coerentes (as contas das medidas e das duplicatas são conferidas no Node, em testes/conteudo.test.mjs)."""
    ids = set()
    for u in TODAS:
        assert u["id"] not in ids, u["id"]
        ids.add(u["id"])
        assert u["exercicios"], u["id"]
        assert u.get("diario"), u["id"]
        if u["tipo"] == "licao":
            assert u.get("seo", {}).get("slug"), u["id"]
        for k, ex in enumerate(u["exercicios"]):
            ex["id"] = f"{u['id']}.{k + 1}"
            assert len(ex["pistas"]) == 3, ex["id"]
            if ex["tipo"] == "escolha":
                assert sum(o["ok"] for o in ex["opcoes"]) == 1, ex["id"]
                assert all(o.get("fb") for o in ex["opcoes"]), ex["id"]
            b = ex.get("bancada")
            if ex["tipo"] == "bancada":
                assert b["tipo"] in TIPOS_BANCADA, ex["id"]
                if b["tipo"] == "arvore":
                    assert set(b["solucao"].values()) <= {o["id"] for o in b["opcoes"]}, ex["id"]
                if b["tipo"] == "classificar":
                    cats = {c["id"] for c in b["categorias"]}
                    assert all(i["certa"] in cats for i in b["itens"]), ex["id"]
                if b["tipo"] == "estrela":
                    for d in b["dims"]:
                        assert d["liga"] in b["fato"].get("ligaveis", b["fato"]["colunas"]), (ex["id"], d["id"])
            if u["tipo"] == "projeto":
                assert ex.get("rubrica") in ("compreensao", "aplicacao", "transferencia", "justificativa"), ex["id"]
            if b and b["tipo"] == "previsao":
                assert b["certo"] in b["metodos"], ex["id"]
            if b and b["tipo"] == "segmentar":
                assert b["certa"] in {d["id"] for d in b["dims"]}, ex["id"]
                for d in b["dims"]:
                    assert sum(x["antes"] for x in d["partes"]) == b["total"]["antes"] and sum(x["depois"] for x in d["partes"]) == b["total"]["depois"], (ex["id"], d["id"])
            if b and b["tipo"] == "ponte":
                assert abs(b["inicio"]["v"] + sum(e["v"] for e in b["efeitos"]) - b["fim"]["v"]) < 1e-6, ex["id"]
            if b and b["tipo"] == "periodo":
                assert all(k in b["serie"] for p_ in b["periodos"] for k in p_["alvo"]), ex["id"]
            if ex.get("previsao"):
                assert 0 <= ex["previsao"]["certa"] < len(ex["previsao"]["opcoes"])
        if u["tipo"] == "licao":
            assert any(e["tipo"] in ("escolha", "numero") for e in u["exercicios"][:3]), f"{u['id']}: o diagnóstico precisa de uma pergunta de escolha ou número"
    return ids


def arquivos():
    conferir_conteudo()
    out = {DEST / "mundos.json": {"versao": 1, "mundos": mundos()}}
    for u in TODAS:
        out[DEST / "licoes" / f"{u['id']}.json"] = u
    return {p: json.dumps(d, ensure_ascii=False, indent=1) + "\n" for p, d in out.items()}


def main():
    conferir = "--conferir" in sys.argv
    ruins = []
    arqs = arquivos()
    for p, txt in arqs.items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    pasta = DEST / "licoes"
    if pasta.exists():
        for p in pasta.glob("*.json"):
            if p not in arqs:
                ruins.append(f"{p.relative_to(RAIZ)} (sobrando)")
                if not conferir:
                    p.unlink()
    esquema = (RAIZ / "supabase" / "esquema.sql").read_text(encoding="utf-8")
    if f"'licoes', 'concluida', {len(TODAS)})" not in esquema:
        ruins.append(f"supabase/esquema.sql (o mínimo do certificado deve ser {len(TODAS)}, o número de lições + desafios)")
    if conferir:
        if ruins:
            print("Conteúdo desatualizado (rode python3 ferramentas/gerar_conteudo.py):", *ruins, sep="\n  ")
            sys.exit(1)
        print("conteúdo do jogo em dia")
    else:
        print(f"{len(TODAS)} lições e desafios gravados em conteudo/")
        if ruins:
            print("Atenção:", *ruins, sep="\n  ")


if __name__ == "__main__":
    main()

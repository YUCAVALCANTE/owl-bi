"""Owl.bi · mundos 05 a 08 (Tempo, Painel, DAX e Fatores), do Ato II ao Ato III do GDD.

Didática (pesquisa de dezembro de 2026):
- tempo: tabela calendário contínua marcada como tabela de datas, YTD, MoM e YoY em períodos equivalentes (mesmos meses,
  nunca mês incompleto contra mês cheio), como nos guias de inteligência de tempo do Power BI;
- painel: a pergunta escolhe o gráfico (comparar = barras, tendência = linha, um número = cartão), pirâmide invertida
  (resumo em cima, detalhe embaixo), eixo de barras no zero, cor com sentido e acessibilidade (contraste, texto alternativo,
  cor nunca como único sinal);
- DAX: contexto de linha (coluna calculada, SUMX) e contexto de filtro (medida, CALCULATE, ALL para a porcentagem do total);
- fatores: análise preço-volume-mix (volume a preço antigo, preço sobre o volume novo, mix pela troca de participação) e a
  ponte de variação em cascata, que precisa fechar.
"""
from conteudo_base import *  # noqa: F401,F403

# ===================================================================================================
# MUNDO 05 · TIME (TEMPO): Café Órion, receita mensal em R$ mil (julho de 2026 ainda pela metade)
# ===================================================================================================
_R25 = [80, 76, 84, 88, 92, 90, 96, 94, 88, 86, 98, 120]
_R26 = [88, 84, 92, 96, 100, 104, 52]
SERIE_ORION = {**{f"2025-{m:02d}": v for m, v in enumerate(_R25, 1)}, **{f"2026-{m:02d}": v for m, v in enumerate(_R26, 1)}}
M25 = lambda *ms: [f"2025-{m:02d}" for m in ms]  # noqa: E731
M26 = lambda *ms: [f"2026-{m:02d}" for m in ms]  # noqa: E731


def periodo(periodos, ok, parciais=("2026-07",), fb_parcial=None):
    d = {"tipo": "periodo", "serie": SERIE_ORION, "parciais": list(parciais), "formato": "num",
         "periodos": [{"id": i, "rot": r, "alvo": a, **({"fb": fb} if fb else {})} for i, r, a, fb in periodos], "ok": ok}
    if fb_parcial:
        d["fbParcial"] = fb_parcial
    return d


FB_JULHO = P("Julho de 2026 ainda está pela metade (52 em quinze dias). Mês incompleto contra mês cheio sempre parece queda.",
             "July 2026 is only half done (52 in fifteen days). An incomplete month against a full one always looks like a drop.")

T_CAL = tabela(P("Calendário (começo)", "Calendar (start)"),
               [col("data", "Data", "Date"), col("dia", "Dia da semana", "Weekday"), col("mes", "Mês", "Month"), col("tri", "Trimestre", "Quarter"), col("ano", "Ano", "Year", "ano")],
               [["01/01/2026", P("qui", "Thu"), P("jan", "Jan"), "T1", 2026], ["02/01/2026", P("sex", "Fri"), P("jan", "Jan"), "T1", 2026],
                ["03/01/2026", P("sáb", "Sat"), P("jan", "Jan"), "T1", 2026], ["04/01/2026", P("dom", "Sun"), P("jan", "Jan"), "T1", 2026]])
T_VENDAS_DIAS = tabela(P("Vendas do Café Órion", "Café Órion sales"),
                       [col("data", "Data", "Date"), col("receita", "Receita", "Revenue", "moeda")],
                       [["01/01/2026", 410], ["02/01/2026", 380], ["05/01/2026", 395]])
G_ORION_ANO = {"tipo": "grafico", "forma": "linha", "titulo": P("Receita mensal do Café Órion (R$ mil)", "Café Órion monthly revenue ($ thousand)"),
               "pontos": [{"rot": f"{m}/25", "v": v} for m, v in zip(["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"], _R25)]
               + [{"rot": f"{m}/26", "v": v, **({"destaque": True} if m == "jan" else {})} for m, v in zip(["jan", "fev", "mar", "abr", "mai", "jun"], _R26)]}

l_calendario = {
    "id": "a-tabela-calendario", "mundo": "05", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("A tabela calendário", "The calendar table"),
    "seo": {"slug": "tabela-calendario-power-bi",
            "titulo": P("Tabela calendário no Power BI: por que todo modelo precisa de uma (aula grátis)", "Calendar table in Power BI: why every model needs one (free lesson)"),
            "descricao": P("Datas soltas na tabela de vendas pulam dias e quebram comparações. Aprenda a tabela calendário: um dia por linha, mês, trimestre e ano, ligada ao fato. Grátis.",
                           "Loose dates in the sales table skip days and break comparisons. Learn the calendar table: one day per row, month, quarter and year, linked to the fact. Free.")},
    "cartoes": [
        cartao(P("Novo cliente no observatório: o **Café Órion** quer comparar meses e anos. Antes de qualquer conta, eu olho as datas da tabela de vendas: dia 3 e dia 4 não aparecem. O café fechou? Ou ninguém registrou?",
                 "New client at the observatory: **Café Órion** wants to compare months and years. Before any maths, I look at the dates in the sales table: the 3rd and the 4th are missing. Was the café closed? Or did nobody record them?"),
               titulo=P("O tempo tem buracos", "Time has holes"), bancada=dados(T_VENDAS_DIAS)),
        cartao(P("Por isso todo modelo ganha uma **tabela calendário**: uma linha para **cada dia**, sem pular nenhum, com as colunas que a gente usa para agrupar (mês, trimestre, ano, dia da semana). Ela é uma dimensão: liga na data do fato, 1 para N.",
                 "That's why every model gets a **calendar table**: one row for **every day**, skipping none, with the columns we group by (month, quarter, year, weekday). It's a dimension: it links to the fact's date, one to many."),
               titulo=P("Um dia por linha", "One day per row"), bancada=dados(T_CAL),
               termo=(P("Tabela calendário", "Calendar table"), P("Dimensão com um dia por linha, contínua, com mês, trimestre e ano. As funções de tempo precisam dela.", "A dimension with one day per row, continuous, with month, quarter and year. Time functions need it."))),
        cartao(P("Então os dias sem venda continuam existindo no calendário, só com receita em branco?", "So the days without sales still exist in the calendar, just with blank revenue?"), quem=Q_LIA),
    ],
    "exercicios": [
        esc(P("Por que não usar as datas da própria tabela de vendas para agrupar por mês?", "Why not use the dates from the sales table itself to group by month?"), [
            op("Porque ela só tem os dias em que houve venda: os buracos somem e as funções de tempo precisam de datas contínuas", "Because it only has the days with sales: the gaps vanish and time functions need continuous dates", True,
               "Isso: o calendário é contínuo e o fato aponta para ele.", "Right: the calendar is continuous and the fact points to it."),
            op("Porque as datas de vendas costumam estar erradas: o caixa registra com atraso e o calendário corrige cada uma delas sozinho", "Because sales dates are usually wrong: the till records them late and the calendar corrects each one of them by itself", False,
               "As datas podem estar certas; o problema é que faltam dias.", "The dates can be right; the problem is the missing days."),
            op("Porque a tabela de vendas é grande demais", "Because the sales table is too big", False,
               "Tamanho não é o problema: os buracos são.", "Size isn't the problem: the gaps are.")],
            pistas(("O que acontece com o dia 3, que não teve venda?", "What happens to the 3rd, which had no sales?"),
                   ("Uma função como “acumulado no ano” precisa andar dia a dia.", "A function like “year to date” needs to walk day by day."),
                   ("Demonstração: a tabela de vendas pula do dia 2 para o 5. O **calendário** tem os dias 3 e 4, e as funções de tempo andam por ele.", "Walkthrough: the sales table jumps from the 2nd to the 5th. The **calendar** has the 3rd and 4th, and time functions walk through it.")),
            P("Calendário contínuo, ligado ao fato pela data: é a base de toda comparação no tempo.", "A continuous calendar, linked to the fact by date: the basis of every comparison over time.")),
        num(P("Um calendário completo para o ano de **2026** tem quantas linhas?", "A complete calendar for the year **2026** has how many rows?"), 365,
            pistas(("Uma linha por dia.", "One row per day."),
                   ("2026 é bissexto? (Bissexto é divisível por 4.)", "Is 2026 a leap year? (Leap years divide by 4.)"),
                   ("Demonstração: 2026 não é bissexto, então são **365** dias, **365** linhas.", "Walkthrough: 2026 isn't a leap year, so it has **365** days, **365** rows.")),
            P("365 linhas, mesmo nos dias em que o café ficou fechado.", "365 rows, even on days the café was closed."),
            erros=[erro(366, "2026 não é bissexto (2028 é).", "2026 isn't a leap year (2028 is)."), erro(12, "Isso seria uma linha por mês. O calendário tem uma linha por dia.", "That would be one row per month. The calendar has one row per day.")],
            unidade=P("linhas", "rows")),
        banc(P("Separe as colunas: quais moram no **Calendário** e quais moram em **Vendas**?", "Sort the columns: which ones live in the **Calendar** and which in **Sales**?"),
             classificar([
                 (P("Trimestre", "Quarter"), "cal", None),
                 (P("Dia da semana", "Weekday"), "cal", None),
                 (P("Receita", "Revenue"), "venda", P("Receita é um número que se soma: mora no fato.", "Revenue is a number you add up: it lives in the fact.")),
                 (P("Nome do mês", "Month name"), "cal", None),
                 (P("Unidades vendidas", "Units sold"), "venda", P("Quantidade é medida do acontecimento: fato.", "Quantity measures the event: fact.")),
             ], [("cal", P("Calendário (dimensão)", "Calendar (dimension)")), ("venda", P("Vendas (fato)", "Sales (fact)"))]),
             pistas(("O que descreve o dia? O que mede a venda?", "What describes the day? What measures the sale?"),
                    ("Trimestre, mês e dia da semana são jeitos de agrupar datas.", "Quarter, month and weekday are ways of grouping dates."),
                    ("Demonstração: **trimestre, dia da semana e mês** no Calendário; **receita e unidades** em Vendas.", "Walkthrough: **quarter, weekday and month** in the Calendar; **revenue and units** in Sales.")),
             P("O calendário descreve o tempo; o fato guarda os números.", "The calendar describes time; the fact holds the numbers.")),
        esc(P("Depois de criar o calendário, o que falta para as funções de tempo funcionarem?", "After creating the calendar, what's still needed for time functions to work?"), [
            op("Ligar a data dele à data de Vendas (1 para N) e marcá-lo como tabela de datas", "Link its date to the Sales date (one to many) and mark it as the date table", True,
               "Com a relação e a marcação, o filtro de mês desce do calendário para as vendas.", "With the relationship and the marking, the month filter flows from the calendar to sales."),
            op("Apagar a coluna de data de Vendas", "Delete the date column from Sales", False,
               "Sem a data no fato, não tem como ligar as duas tabelas.", "Without the date in the fact, there's no way to link the two tables."),
            op("Copiar todas as vendas para dentro do calendário, uma linha por venda, mantendo a data de cada uma", "Copy every sale into the calendar, one row per sale, keeping the date of each one of them", False,
               "Isso seria a tabela gigante achatada do Mundo 03.", "That would be the flattened giant table from World 03.")],
            pistas(("Lembra do esquema estrela?", "Remember the star schema?"),
                   ("Dimensão e fato se ligam por uma chave.", "Dimension and fact link through a key."),
                   ("Demonstração: Calendário[Data] **1 → N** Vendas[Data], e o calendário marcado como **tabela de datas**.", "Walkthrough: Calendar[Date] **1 → N** Sales[Date], and the calendar marked as the **date table**.")),
            P("O calendário é só mais uma ponta da estrela.", "The calendar is just one more point of the star.")),
    ],
    "diario": P("**Tabela calendário**: um dia por linha, contínua, ligada à data do fato (1 → N) e marcada como tabela de datas.", "**Calendar table**: one day per row, continuous, linked to the fact's date (1 → N) and marked as the date table."),
}

l_ytd = {
    "id": "acumulado-no-ano", "mundo": "05", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Acumulado no ano (YTD)", "Year to date (YTD)"),
    "seo": {"slug": "acumulado-no-ano-ytd-totalytd",
            "titulo": P("Acumulado no ano (YTD) e TOTALYTD explicados (aula grátis)", "Year to date (YTD) and TOTALYTD explained (free lesson)"),
            "descricao": P("O acumulado no ano soma de janeiro até o mês escolhido e recomeça todo ano. Pratique YTD marcando meses num calendário de verdade, grátis e do zero.",
                           "Year to date adds from January up to the chosen month and restarts every year. Practise YTD by marking months on a real calendar, free and from zero.")},
    "cartoes": [
        cartao(P("A dona do Café Órion pergunta: “quanto já faturamos **este ano**?”. Isso é o **acumulado no ano**, o YTD (year to date): soma de **janeiro até o mês escolhido**, e recomeça do zero em todo janeiro.",
                 "Café Órion's owner asks: “how much have we made **this year**?”. That's **year to date**, YTD: the sum from **January up to the chosen month**, restarting from zero every January."),
               titulo=P("De janeiro até agora", "From January to now"),
               termo=(P("YTD (acumulado no ano)", "YTD (year to date)"), P("Soma do começo do ano até a data escolhida. Em março: janeiro + fevereiro + março.", "Sum from the start of the year to the chosen date. In March: January + February + March.")),
               formula=P("Receita YTD = TOTALYTD([Receita]; Calendário[Data])", "Revenue YTD = TOTALYTD([Revenue], Calendar[Date])")),
        cartao(P("Os números do café estão em **R$ mil** por mês. Um detalhe: julho de 2026 ainda está **pela metade**, então o último mês fechado é junho.",
                 "The café's numbers are in **$ thousand** per month. One detail: July 2026 is still **half done**, so the last closed month is June."),
               titulo=P("O calendário do café", "The café's calendar"), bancada=G_ORION_ANO),
    ],
    "exercicios": [
        esc(P("Em **março** de 2026, o YTD soma quais meses?", "In **March** 2026, YTD adds which months?"), [
            op("Janeiro, fevereiro e março de 2026", "January, February and March 2026", True, "De janeiro até o mês escolhido.", "From January up to the chosen month."),
            op("Só março de 2026", "Only March 2026", False, "Só março é o valor do mês, não o acumulado.", "Only March is the month's value, not the year to date."),
            op("Os últimos 12 meses até março de 2026", "The last 12 months up to March 2026", False, "Isso é o acumulado móvel de 12 meses, outra medida.", "That's the rolling 12 months, a different measure.")],
            pistas(("“Ano até agora”: onde o ano começa?", "“Year to date”: where does the year start?"),
                   ("Ele recomeça em todo janeiro.", "It restarts every January."),
                   ("Demonstração: YTD de março = **jan + fev + mar** do mesmo ano.", "Walkthrough: March YTD = **Jan + Feb + Mar** of the same year.")),
            P("YTD sempre começa em janeiro do mesmo ano.", "YTD always starts in January of the same year.")),
        banc(P("Marque no calendário os meses do **YTD de 2026 até junho** (o último mês fechado).", "Mark on the calendar the months of **2026 YTD up to June** (the last closed month)."),
             periodo([("a", P("YTD 2026", "2026 YTD"), M26(1, 2, 3, 4, 5, 6), None)],
                     P("Jan a jun de 2026: 88 + 84 + 92 + 96 + 100 + 104 = 564 mil.", "Jan to Jun 2026: 88 + 84 + 92 + 96 + 100 + 104 = 564 thousand."), fb_parcial=FB_JULHO),
             pistas(("Comece em janeiro de 2026.", "Start in January 2026."),
                    ("Pare no último mês fechado: julho está pela metade.", "Stop at the last closed month: July is half done."),
                    ("Demonstração: toque em **jan, fev, mar, abr, mai e jun de 2026**. A soma dá 564.", "Walkthrough: tap **Jan, Feb, Mar, Apr, May and Jun 2026**. The sum is 564.")),
             P("YTD de junho de 2026: R$ 564 mil.", "June 2026 YTD: $564 thousand."),
             previsao=prev(P("O YTD de junho de 2026 vai ser maior ou menor que o de 2025 (510 mil)?", "Will June 2026 YTD be higher or lower than 2025's (510 thousand)?"),
                           [P("Maior", "Higher"), P("Menor", "Lower"), P("Igual", "The same")], 0,
                           P("Todo mês de 2026 vendeu mais que o mesmo mês de 2025, então o acumulado também é maior.", "Every month in 2026 sold more than the same month in 2025, so the year to date is higher too."))),
        num(P("E o YTD de 2025 **até junho**? (jan a jun de 2025: 80, 76, 84, 88, 92 e 90)", "And 2025 YTD **up to June**? (Jan to Jun 2025: 80, 76, 84, 88, 92 and 90)"), 510,
            pistas(("Some os seis meses.", "Add the six months."),
                   ("80 + 76 = 156; + 84 = 240...", "80 + 76 = 156; + 84 = 240..."),
                   ("Demonstração: 80 + 76 + 84 + 88 + 92 + 90 = **510**.", "Walkthrough: 80 + 76 + 84 + 88 + 92 + 90 = **510**.")),
            P("510 mil: agora dá para comparar com os 564 de 2026, nos mesmos meses.", "510 thousand: now it can be compared with 2026's 564, over the same months."),
            erros=[erro(1088, "Você somou o ano inteiro de 2025. O YTD vai só até junho.", "You added the whole of 2025. YTD only goes up to June.")], unidade=P("R$ mil", "$ thousand")),
    ],
    "diario": P("**YTD** = de janeiro até o mês escolhido, no mesmo ano. Recomeça todo janeiro.", "**YTD** = from January to the chosen month, in the same year. It restarts every January."),
}

l_mom_yoy = {
    "id": "mes-contra-mes-ano-contra-ano", "mundo": "05", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Mês contra mês e ano contra ano", "Month over month and year over year"),
    "seo": {"slug": "mom-yoy-mes-contra-mes-ano-contra-ano",
            "titulo": P("MoM e YoY: mês contra mês e ano contra ano sem se enganar com a sazonalidade (aula grátis)", "MoM and YoY: month over month and year over year without being fooled by seasonality (free lesson)"),
            "descricao": P("Janeiro sempre cai depois do Natal. Aprenda quando usar MoM e quando usar YoY, e calcule variações percentuais com dados de verdade, grátis e do zero.",
                           "January always drops after Christmas. Learn when to use MoM and when to use YoY, and calculate percentage changes with real data, free and from zero.")},
    "cartoes": [
        cartao(P("Duas comparações aparecem em todo painel. **Mês contra mês** (MoM): este mês ÷ mês anterior − 1. **Ano contra ano** (YoY): este mês ÷ o **mesmo mês do ano passado** − 1.",
                 "Two comparisons show up on every dashboard. **Month over month** (MoM): this month ÷ previous month − 1. **Year over year** (YoY): this month ÷ **the same month last year** − 1."),
               titulo=P("Duas réguas", "Two rulers"),
               termo=(P("YoY (ano contra ano)", "YoY (year over year)"), P("Variação contra o mesmo período do ano anterior. Anula a sazonalidade.", "Change against the same period last year. It cancels out seasonality.")),
               formula=P("Variação = DIVIDE([Receita], [Receita ano anterior]) − 1", "Change = DIVIDE([Revenue], [Revenue last year]) − 1")),
        cartao(P("Olha o gráfico: dezembro sempre explode (Natal) e janeiro sempre cai. Se eu comparar janeiro com dezembro, todo ano vai parecer um desastre. Isso é **sazonalidade**, e o YoY resolve: janeiro contra janeiro.",
                 "Look at the chart: December always spikes (Christmas) and January always drops. If I compare January with December, every year will look like a disaster. That's **seasonality**, and YoY fixes it: January against January."),
               titulo=P("O fantasma de janeiro", "The January ghost"), bancada=G_ORION_ANO,
               termo=(P("Sazonalidade", "Seasonality"), P("Padrão que se repete todo ano no mesmo período (Natal, férias, verão).", "A pattern that repeats every year in the same period (Christmas, holidays, summer)."))),
    ],
    "exercicios": [
        num(P("Junho de 2026 vendeu **104** e maio de 2026 vendeu **100**. Qual a variação **MoM** de junho, em %?", "June 2026 sold **104** and May 2026 sold **100**. What's June's **MoM** change, in %?"), 4,
            pistas(("MoM = este mês ÷ mês anterior − 1.", "MoM = this month ÷ previous month − 1."),
                   ("104 ÷ 100 = 1,04.", "104 ÷ 100 = 1.04."),
                   ("Demonstração: 1,04 − 1 = 0,04 = **4%**.", "Walkthrough: 1.04 − 1 = 0.04 = **4%**.")),
            P("+4% contra maio.", "+4% against May."), erros=[erro(104, "Isso é a razão (×100). Tire 1 antes: 1,04 − 1.", "That's the ratio (×100). Subtract 1 first: 1.04 − 1."), erro(1.04, "Quase: 1,04 é a razão. A variação é 1,04 − 1, em %.", "Almost: 1.04 is the ratio. The change is 1.04 − 1, in %.")],
            tol=0.05, unidade="%"),
        banc(P("Monte o **YoY de junho**: marque em A o mês de junho de 2026 e em B o mês com que ele deve ser comparado.", "Build **June's YoY**: mark June 2026 in A and, in B, the month it should be compared with."),
             periodo([("a", P("Este mês", "This month"), M26(6), None),
                      ("b", P("Comparação", "Comparison"), M25(6), P("No YoY, o mês de comparação é o mesmo mês, um ano antes.", "In YoY, the comparison month is the same month, one year earlier."))],
                     P("Junho contra junho: 104 contra 90, +15,6%.", "June against June: 104 against 90, +15.6%.")),
             pistas(("Ano contra ano: qual mês do ano passado?", "Year over year: which month last year?"),
                    ("O mesmo mês, um ano antes.", "The same month, one year earlier."),
                    ("Demonstração: A = **jun/2026**, B = **jun/2025**. 104 ÷ 90 − 1 = 15,6%.", "Walkthrough: A = **Jun 2026**, B = **Jun 2025**. 104 ÷ 90 − 1 = 15.6%.")),
             P("YoY de junho: +15,6%.", "June YoY: +15.6%.")),
        esc(P("Janeiro de 2026 (88) contra dezembro de 2025 (120) dá **−27%**. A Lia quer avisar a diretoria. O que você diz?", "January 2026 (88) against December 2025 (120) gives **−27%**. Lia wants to warn the board. What do you say?"), [
            op("Espera: janeiro sempre cai depois do Natal. Contra janeiro de 2025 (80), cresceu 10%", "Wait: January always drops after Christmas. Against January 2025 (80), it grew 10%", True,
               "Sazonalidade: compare com o mesmo mês do ano anterior.", "Seasonality: compare with the same month last year."),
            op("Pode avisar: uma queda de 27% em um mês é grave, e a diretoria precisa saber antes do fechamento", "Go ahead: a 27% fall in a single month is serious, and the board needs to know before the books close", False,
               "Todo janeiro cai contra dezembro. Não é notícia.", "Every January drops against December. That's not news."),
            op("Melhor comparar janeiro com junho", "Better to compare January with June", False,
               "Meses diferentes do ano têm padrões diferentes.", "Different months of the year have different patterns.")],
            pistas(("O que acontece todo dezembro?", "What happens every December?"),
                   ("Compare janeiro com janeiro.", "Compare January with January."),
                   ("Demonstração: 88 ÷ 80 − 1 = **+10%**. A queda de 27% é só o Natal indo embora.", "Walkthrough: 88 ÷ 80 − 1 = **+10%**. The 27% drop is just Christmas leaving.")),
            P("Quando há sazonalidade, o YoY conta a história certa.", "When there's seasonality, YoY tells the right story."), quem=Q_LIA),
    ],
    "diario": P("**MoM** = contra o mês anterior; **YoY** = contra o mesmo mês do ano passado. Com sazonalidade, use o YoY.", "**MoM** = against the previous month; **YoY** = against the same month last year. With seasonality, use YoY."),
}

l_equivalentes = {
    "id": "periodos-equivalentes", "mundo": "05", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Períodos equivalentes e meses incompletos", "Equivalent periods and incomplete months"),
    "seo": {"slug": "periodos-equivalentes-mes-incompleto",
            "titulo": P("Comparar períodos equivalentes: o erro do mês incompleto (aula grátis)", "Comparing equivalent periods: the incomplete-month mistake (free lesson)"),
            "descricao": P("Julho pela metade contra julho inteiro sempre parece queda. Aprenda a comparar períodos equivalentes no YTD e no YoY, praticando num calendário, grátis.",
                           "A half-done July against a full July always looks like a drop. Learn to compare equivalent periods in YTD and YoY, practising on a calendar, for free.")},
    "cartoes": [
        cartao(P("Hoje é dia 15 de julho de 2026. O painel do café diz: julho **52**, julho do ano passado **96**. Queda de 46%?! Não: julho de 2026 só tem **quinze dias**. Comparar mês incompleto com mês cheio é o erro mais comum de painel.",
                 "Today is 15 July 2026. The café dashboard says: July **52**, July last year **96**. A 46% drop?! No: July 2026 has only **fifteen days**. Comparing an incomplete month with a full one is the most common dashboard mistake."),
               titulo=P("A queda que não existe", "The drop that doesn't exist")),
        cartao(P("A regra: compare **períodos equivalentes**. Mesmos meses, mesmos dias. YTD de 2026 até junho contra YTD de 2025 **até junho**, não contra o ano inteiro. E o mês corrente só entra se o do ano passado for cortado no mesmo dia.",
                 "The rule: compare **equivalent periods**. Same months, same days. 2026 YTD to June against 2025 YTD **to June**, not against the whole year. And the current month only counts if last year's is cut on the same day."),
               titulo=P("Mesmos meses, mesmos dias", "Same months, same days"),
               termo=(P("Período equivalente", "Equivalent period"), P("Período de comparação com a mesma duração e a mesma posição no calendário.", "A comparison period with the same length and the same position on the calendar."))),
        cartao(P("Antes de comparar, eu pergunto: **os dois lados têm o mesmo número de dias?**", "Before comparing, I ask: **do both sides have the same number of days?**"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Monte a comparação honesta do **acumulado de 2026** com o de 2025: A = os meses **fechados** de 2026, B = os meses equivalentes de 2025.", "Build the honest comparison of **2026 year to date** with 2025: A = the **closed** months of 2026, B = the equivalent months of 2025."),
             periodo([("a", P("2026 até agora", "2026 so far"), M26(1, 2, 3, 4, 5, 6), None),
                      ("b", P("2025 equivalente", "Equivalent 2025"), M25(1, 2, 3, 4, 5, 6), P("O ano passado precisa dos mesmos meses: de janeiro a junho.", "Last year needs the same months: January to June."))],
                     P("564 contra 510: +10,6%, comparando seis meses com seis meses.", "564 against 510: +10.6%, comparing six months with six months."), fb_parcial=FB_JULHO),
             pistas(("Quais meses de 2026 estão fechados?", "Which 2026 months are closed?"),
                    ("Julho está pela metade: fica de fora dos dois lados.", "July is half done: it stays out of both sides."),
                    ("Demonstração: A = **jan a jun/2026**, B = **jan a jun/2025**. 564 ÷ 510 − 1 = 10,6%.", "Walkthrough: A = **Jan to Jun 2026**, B = **Jan to Jun 2025**. 564 ÷ 510 − 1 = 10.6%.")),
             P("Seis meses contra seis meses: a comparação é justa.", "Six months against six months: the comparison is fair."),
             previsao=prev(P("Se o painel comparasse 2026 até junho com **2025 inteiro** (1.088), daria…", "If the dashboard compared 2026 up to June with **the whole of 2025** (1,088), it would show…"),
                           [P("uma queda de quase 50%", "a drop of almost 50%"), P("um crescimento de 10%", "10% growth"), P("o mesmo resultado", "the same result")], 0,
                           P("564 ÷ 1.088 − 1 ≈ −48%: seis meses contra doze sempre parece desastre.", "564 ÷ 1,088 − 1 ≈ −48%: six months against twelve always looks like a disaster."))),
        num(P("Qual a variação do acumulado (564 contra 510), em %? Use uma casa decimal.", "What's the year-to-date change (564 against 510), in %? Use one decimal place."), 10.6,
            pistas(("Variação = 564 ÷ 510 − 1.", "Change = 564 ÷ 510 − 1."),
                   ("564 ÷ 510 ≈ 1,106.", "564 ÷ 510 ≈ 1.106."),
                   ("Demonstração: 1,1059 − 1 = 0,1059 ≈ **10,6%**.", "Walkthrough: 1.1059 − 1 = 0.1059 ≈ **10.6%**.")),
            P("+10,6% no acumulado: crescimento de verdade.", "+10.6% year to date: real growth."), erros=[erro(-48.2, "Esse é o número enganoso, contra o ano inteiro de 2025.", "That's the misleading number, against the whole of 2025.")],
            tol=0.1, unidade="%"),
        esc(P("E julho? Como mostrar julho de 2026 sem enganar ninguém?", "And July? How do you show July 2026 without misleading anyone?"), [
            op("Comparar os 15 primeiros dias de julho de 2026 com os 15 primeiros de julho de 2025, ou esperar o mês fechar", "Compare the first 15 days of July 2026 with the first 15 of July 2025, or wait for the month to close", True,
               "Mesmo número de dias dos dois lados.", "The same number of days on both sides."),
            op("Mostrar −46% em vermelho para chamar atenção", "Show −46% in red to grab attention", False,
               "Chama atenção para uma queda que não aconteceu.", "It draws attention to a drop that didn't happen."),
            op("Dobrar o valor de julho, já que metade do mês passou, e publicar esse número no painel como se fosse o mês fechado", "Double July's value, since half the month has gone by, and publish that number on the dashboard as if the month had closed", False,
               "É uma estimativa, não um dado; se usar, precisa dizer que é projeção.", "It's an estimate, not data; if you use it, you must say it's a projection.")],
            pistas(("Quantos dias tem cada lado?", "How many days does each side have?"),
                   ("Corte o ano passado no mesmo dia.", "Cut last year on the same day."),
                   ("Demonstração: 1 a 15 de julho/2026 **contra 1 a 15 de julho/2025**. Ou: mostrar julho só quando fechar.", "Walkthrough: 1–15 July 2026 **against 1–15 July 2025**. Or: show July only once it closes.")),
            P("Mês corrente: compare dia a dia, ou marque como parcial.", "Current month: compare day for day, or mark it as partial.")),
    ],
    "diario": P("Compare **períodos equivalentes**: mesmos meses e mesmos dias. Mês incompleto contra mês cheio sempre parece queda.", "Compare **equivalent periods**: same months and same days. An incomplete month against a full one always looks like a drop."),
}

d_time = {
    "id": "desafio-relatorio-trimestral", "mundo": "05", "tipo": "desafio", "minutos": 7, "quem": Q_OWL,
    "titulo": P("Desafio: o relatório do trimestre", "Challenge: the quarterly report"),
    "exercicios": [
        banc(P("A diretoria do Café Órion pede o **2º trimestre de 2026** comparado com o período certo. Marque A e B.", "Café Órion's board asks for **Q2 2026** compared with the right period. Mark A and B."),
             periodo([("a", P("T2 2026", "Q2 2026"), M26(4, 5, 6), P("O 2º trimestre vai de abril a junho.", "The 2nd quarter runs from April to June.")),
                      ("b", P("Comparação", "Comparison"), M25(4, 5, 6), P("Trimestre contra o mesmo trimestre do ano anterior.", "Quarter against the same quarter last year."))],
                     P("T2 2026 = 300 contra T2 2025 = 270: +11,1%.", "Q2 2026 = 300 against Q2 2025 = 270: +11.1%.")),
             pistas(("Quais meses formam o 2º trimestre?", "Which months make up the 2nd quarter?"),
                    ("Abril, maio e junho. A comparação é o mesmo trimestre do ano anterior.", "April, May and June. The comparison is the same quarter last year."),
                    ("Demonstração: A = **abr, mai, jun/2026**; B = **abr, mai, jun/2025**.", "Walkthrough: A = **Apr, May, Jun 2026**; B = **Apr, May, Jun 2025**.")),
             P("Trimestre contra trimestre equivalente.", "Quarter against the equivalent quarter.")),
        num(P("Qual o crescimento do trimestre (300 contra 270), em %? Uma casa decimal.", "What's the quarter's growth (300 against 270), in %? One decimal place."), 11.1,
            pistas(("300 ÷ 270 − 1.", "300 ÷ 270 − 1."), ("300 ÷ 270 ≈ 1,111.", "300 ÷ 270 ≈ 1.111."), ("Demonstração: **11,1%**.", "Walkthrough: **11.1%**.")),
            P("+11,1% no trimestre.", "+11.1% for the quarter."), tol=0.1, unidade="%"),
        banc(P("A Lia rascunhou comparações para o relatório. Quais são **justas** e quais **enganam**?", "Lia drafted comparisons for the report. Which are **fair** and which **mislead**?"),
             classificar([
                 (P("Junho/2026 contra junho/2025", "June 2026 against June 2025"), "justa", None),
                 (P("Julho/2026 (até dia 15) contra julho/2025 inteiro", "July 2026 (to the 15th) against all of July 2025"), "engana", P("Quinze dias contra trinta e um.", "Fifteen days against thirty-one.")),
                 (P("Janeiro/2026 contra dezembro/2025", "January 2026 against December 2025"), "engana", P("Sazonalidade: o Natal fica em dezembro.", "Seasonality: Christmas is in December.")),
                 (P("YTD até junho/2026 contra YTD até junho/2025", "YTD to June 2026 against YTD to June 2025"), "justa", None),
                 (P("2026 até junho contra 2025 inteiro", "2026 to June against all of 2025"), "engana", P("Seis meses contra doze.", "Six months against twelve.")),
             ], [("justa", P("Justa", "Fair")), ("engana", P("Engana", "Misleading"))]),
             pistas(("Os dois lados têm a mesma duração e a mesma época do ano?", "Do both sides have the same length and the same time of year?"),
                    ("Desconfie de mês incompleto, de dezembro e de “ano inteiro”.", "Be wary of incomplete months, of December and of “whole year”."),
                    ("Demonstração: **justas** = jun contra jun, YTD contra YTD. **Enganam** = julho pela metade, janeiro contra dezembro, seis contra doze meses.", "Walkthrough: **fair** = Jun vs Jun, YTD vs YTD. **Misleading** = half July, January vs December, six vs twelve months.")),
             P("Relatório revisado: só comparações equivalentes.", "Report reviewed: only equivalent comparisons."), quem=Q_LIA),
        esc(P("Qual manchete vai para o relatório?", "Which headline goes in the report?"), [
            op("Receita do 2º trimestre cresce 11,1% contra o mesmo trimestre de 2025; julho ainda em andamento", "Q2 revenue grows 11.1% against the same quarter of 2025; July still in progress", True,
               "Período equivalente e aviso do mês parcial.", "Equivalent period and a warning about the partial month."),
            op("Receita de julho despenca 50% em relação a junho: a rede precisa agir ainda esta semana para se recuperar", "July revenue plunges 50% compared with June: the network needs to act this very week in order to recover", False, "Mês incompleto contra mês cheio.", "An incomplete month against a full one."),
            op("Receita cresce 25% em junho", "Revenue grows 25% in June", False, "Nenhuma comparação equivalente dá 25%.", "No equivalent comparison gives 25%.")],
            pistas(("A manchete usa um período equivalente?", "Does the headline use an equivalent period?"),
                    ("Ela avisa o que ainda não fechou?", "Does it flag what hasn't closed yet?"),
                    ("Demonstração: **T2 contra T2 (+11,1%)**, com julho marcado como em andamento.", "Walkthrough: **Q2 against Q2 (+11.1%)**, with July flagged as in progress.")),
            P("Mundo 05 completo: o tempo não engana mais você.", "World 05 complete: time can't fool you any more."), quem=Q_OTAVIO),
    ],
    "diario": P("Relatório de tempo: **período equivalente** (trimestre contra trimestre, YTD contra YTD) e aviso de mês parcial.", "Time report: **equivalent period** (quarter vs quarter, YTD vs YTD) and a partial-month warning."),
}

# ===================================================================================================
# MUNDO 06 · DASHBOARD (PAINEL)
# ===================================================================================================
G_LOJAS = {"tipo": "grafico", "titulo": P("Receita por loja em junho (R$ mil)", "Revenue by store in June ($ thousand)"),
           "pontos": [{"rot": "Norte", "v": 32}, {"rot": "Sul", "v": 24}, {"rot": "Centro", "v": 21}, {"rot": "Praia", "v": 15}, {"rot": "Serra", "v": 12}]}
FB_TIPOS_TEND = {
    "linha": P("Linha mostra a tendência mês a mês: dá para ver a subida e o pico de dezembro.", "A line shows the month-by-month trend: you can see the climb and the December peak."),
    "barras": P("Barras funcionam, mas com 18 meses a tendência fica mais clara numa linha.", "Bars work, but with 18 months the trend is clearer as a line."),
    "pizza": P("Pizza mostra partes de um todo. Meses não são “pedaços” de nada: a pergunta é sobre evolução.", "A pie shows parts of a whole. Months aren't “slices” of anything: the question is about change over time."),
    "cartao": P("O cartão mostra um número só; a pergunta é sobre como a receita andou no tempo.", "A card shows a single number; the question is about how revenue moved over time."),
}
FB_TIPOS_LOJA = {
    "barras": P("Barras lado a lado: o olho compara comprimentos com precisão.", "Bars side by side: the eye compares lengths precisely."),
    "linha": P("Linha liga pontos em sequência, como meses. Lojas não têm ordem no tempo.", "A line joins points in sequence, like months. Stores have no order in time."),
    "pizza": P("Com cinco fatias parecidas, ninguém sabe dizer se o Centro vende mais que o Sul.", "With five similar slices, nobody can tell whether Centro sells more than Sul."),
    "cartao": P("O cartão mostraria um número só, sem comparar as lojas.", "A card would show a single number, with no store comparison."),
}

l_grafico = {
    "id": "o-grafico-certo", "mundo": "06", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("O gráfico certo para a pergunta", "The right chart for the question"),
    "seo": {"slug": "qual-grafico-usar-dashboard",
            "titulo": P("Qual gráfico usar no dashboard: barras, linha, cartão ou pizza? (aula grátis)", "Which chart to use on a dashboard: bar, line, card or pie? (free lesson)"),
            "descricao": P("Comparar é barras, tendência é linha, um número é cartão. Aprenda a escolher o gráfico pela pergunta e veja os dados mudarem de forma, grátis e do zero.",
                           "Comparing is bars, trend is line, one number is a card. Learn to pick the chart from the question and watch the data change shape, free and from zero.")},
    "cartoes": [
        cartao(P("O Café Órion quer um painel. Antes de desenhar, cada gráfico responde a **uma** pergunta, e o tipo vem dela: **comparar** coisas → barras; **evolução no tempo** → linha; **um número** que importa → cartão; **valores exatos** para consultar → tabela.",
                 "Café Órion wants a dashboard. Before drawing, each chart answers **one** question, and the type comes from it: **compare** things → bars; **change over time** → line; **one number** that matters → card; **exact values** to look up → table."),
               titulo=P("A pergunta escolhe o gráfico", "The question picks the chart")),
        cartao(P("E a pizza? Só serve para **poucas partes** (duas ou três) de um todo. Com muitas fatias parecidas, o olho não compara ângulos. Na dúvida, barras.",
                 "And the pie? It's only for **a few parts** (two or three) of a whole. With many similar slices, the eye can't compare angles. When in doubt, bars."),
               titulo=P("A pizza com moderação", "Pie in moderation"), bancada={**G_LOJAS, "forma": "pizza", "titulo": P("Receita por loja, em pizza", "Revenue by store, as a pie")}),
    ],
    "exercicios": [
        esc(P("Olhe a pizza da receita por loja. Dá para dizer, só de olhar, se o **Sul** vende mais que o **Centro**?", "Look at the revenue-by-store pie. Can you tell, just by looking, whether **Sul** sells more than **Centro**?"), [
            op("Difícil: as fatias são parecidas e o olho não compara ângulos com precisão", "Hard: the slices are similar and the eye can't compare angles precisely", True,
               "Por isso, para comparar categorias, barras.", "That's why, to compare categories, bars."),
            op("Fácil: numa pizza, a maior fatia sempre salta aos olhos, mesmo quando a diferença é pequena", "Easy: in a pie, the biggest slice always jumps out, even when the difference is small", False,
               "Só quando a diferença é grande. Sul (24) e Centro (21) quase empatam.", "Only when the difference is big. Sul (24) and Centro (21) almost tie."),
            op("Sim, porque a pizza mostra a soma", "Yes, because the pie shows the total", False,
               "A pizza mostra partes de um todo, mas não ajuda a comparar fatias parecidas.", "A pie shows parts of a whole, but it doesn't help compare similar slices.")],
            pistas(("Compare as fatias do Sul e do Centro.", "Compare the Sul and Centro slices."),
                   ("Os valores são 24 e 21: a diferença é pequena.", "The values are 24 and 21: the difference is small."),
                   ("Demonstração: em ângulos, 24 e 21 parecem iguais. Em barras lado a lado, a diferença aparece.", "Walkthrough: as angles, 24 and 21 look the same. As bars side by side, the difference shows.")),
            P("Comparar fatias parecidas é adivinhação. Barras resolvem.", "Comparing similar slices is guesswork. Bars solve it."),
            bancada={**G_LOJAS, "forma": "pizza", "titulo": P("Receita por loja, em pizza", "Revenue by store, as a pie")}),
        banc(P("Pergunta da diretoria: **“como a receita andou de janeiro de 2025 a junho de 2026?”** Escolha o gráfico.", "The board's question: **“how did revenue move from January 2025 to June 2026?”** Choose the chart."),
             {**G_ORION_ANO, "escolher": ["barras", "linha", "pizza", "cartao"], "certo": "linha", "fb": FB_TIPOS_TEND},
             pistas(("A pergunta é sobre comparar coisas ou sobre o tempo?", "Is the question about comparing things or about time?"),
                    ("Evolução no tempo pede um traço contínuo.", "Change over time calls for a continuous line."),
                    ("Demonstração: **linha**: cada mês é um ponto, e a subida aparece de uma vez.", "Walkthrough: **line**: each month is a point, and the climb shows at a glance.")),
             P("Tempo no eixo horizontal, linha ligando os meses.", "Time on the horizontal axis, a line joining the months.")),
        banc(P("Agora: **“qual loja vendeu mais em junho?”**", "Now: **“which store sold the most in June?”**"),
             {**G_LOJAS, "escolher": ["pizza", "linha", "barras", "cartao"], "certo": "barras", "fb": FB_TIPOS_LOJA},
             pistas(("É uma comparação entre lojas.", "It's a comparison between stores."),
                    ("O olho compara comprimentos melhor do que ângulos.", "The eye compares lengths better than angles."),
                    ("Demonstração: **barras** em ordem decrescente: Norte, Sul, Centro, Praia, Serra.", "Walkthrough: **bars** in descending order: Norte, Sul, Centro, Praia, Serra.")),
             P("Comparação entre categorias: barras, de preferência em ordem.", "Comparison between categories: bars, preferably sorted.")),
        banc(P("Ligue cada pergunta ao gráfico que responde a ela.", "Match each question to the chart that answers it."),
             classificar([
                 (P("Qual foi a receita total do ano?", "What was the year's total revenue?"), "cartao", P("Um número só: cartão.", "A single number: card.")),
                 (P("As vendas de bolo estão subindo ou caindo nos últimos 12 meses?", "Are cake sales rising or falling over the last 12 months?"), "linha", P("Tendência no tempo: linha.", "Trend over time: line.")),
                 (P("Qual produto vende mais?", "Which product sells the most?"), "barras", P("Comparar produtos: barras.", "Comparing products: bars.")),
                 (P("Quanto cada loja vendeu, para conferir na nota fiscal?", "How much did each store sell, to check against invoices?"), "tabela", P("Valor exato para consultar: tabela.", "Exact value to look up: table.")),
             ], [("cartao", P("Cartão", "Card")), ("linha", P("Linha", "Line")), ("barras", P("Barras", "Bars")), ("tabela", P("Tabela", "Table"))]),
             pistas(("Para cada pergunta: é um número, um tempo, uma comparação ou uma consulta?", "For each question: is it one number, a time trend, a comparison or a lookup?"),
                    ("Total do ano é um número; “últimos 12 meses” é tempo.", "The year's total is one number; “last 12 months” is time."),
                    ("Demonstração: total → **cartão**; subindo ou caindo → **linha**; qual vende mais → **barras**; conferir → **tabela**.", "Walkthrough: total → **card**; rising or falling → **line**; which sells most → **bars**; check → **table**.")),
             P("Pergunta primeiro, gráfico depois.", "Question first, chart second.")),
    ],
    "diario": P("Comparar → **barras**; tempo → **linha**; um número → **cartão**; consultar → **tabela**. Pizza só com 2 ou 3 partes.", "Compare → **bars**; time → **line**; one number → **card**; look up → **table**. Pie only with 2 or 3 parts."),
}

VIS = {  # visuais para encaixar no painel
    "kpi_receita": {"id": "kpi_receita", "texto": P("Cartão: Receita do mês", "Card: Month revenue"), "icone": "cartao"},
    "kpi_yoy": {"id": "kpi_yoy", "texto": P("Cartão: Crescimento YoY", "Card: YoY growth"), "icone": "cartao"},
    "kpi_ticket": {"id": "kpi_ticket", "texto": P("Cartão: Ticket médio", "Card: Average ticket"), "icone": "cartao"},
    "linha_mes": {"id": "linha_mes", "texto": P("Linha: Receita por mês", "Line: Revenue by month"), "icone": "linha"},
    "barras_loja": {"id": "barras_loja", "texto": P("Barras: Receita por loja", "Bars: Revenue by store"), "icone": "barras"},
    "tabela_prod": {"id": "tabela_prod", "texto": P("Tabela: Detalhe por produto", "Table: Detail by product"), "icone": "tabela"},
    "rosca3d": {"id": "rosca3d", "texto": P("Rosca 3D: Receita por loja", "3D donut: Revenue by store"), "icone": "rosca3d",
                "fb": P("Rosca 3D distorce as fatias (a da frente parece maior). Para comparar lojas, barras.", "A 3D donut distorts the slices (the front one looks bigger). To compare stores, bars.")},
    "medidor": {"id": "medidor", "texto": P("Medidor: Satisfação", "Gauge: Satisfaction"), "icone": "medidor",
                "fb": P("Um medidor ocupa muito espaço para um número só, e satisfação nem é pergunta deste painel.", "A gauge takes lots of space for a single number, and satisfaction isn't even this dashboard's question.")},
}
VAGAS_PAINEL = [{"id": "k1", "rot": P("Topo · número 1", "Top · number 1"), "area": "kpi"}, {"id": "k2", "rot": P("Topo · número 2", "Top · number 2"), "area": "kpi"},
                {"id": "k3", "rot": P("Topo · número 3", "Top · number 3"), "area": "kpi"},
                {"id": "principal", "rot": P("Centro · tendência", "Middle · trend"), "area": "principal"},
                {"id": "lado", "rot": P("Centro · comparação", "Middle · comparison"), "area": "lado"},
                {"id": "detalhe", "rot": P("Embaixo · detalhe", "Bottom · detail"), "area": "detalhe"}]
KPIS = ["kpi_receita", "kpi_yoy", "kpi_ticket"]
PAINEL_1 = {"tipo": "painel", "titulo": P("Café Órion · Vendas", "Café Órion · Sales"), "vagas": VAGAS_PAINEL,
            "opcoes": [VIS[k] for k in ["tabela_prod", "kpi_yoy", "linha_mes", "kpi_receita", "barras_loja", "kpi_ticket"]],
            "solucao": {"k1": KPIS, "k2": KPIS, "k3": KPIS, "principal": "linha_mes", "lado": "barras_loja", "detalhe": "tabela_prod"},
            "ok": P("Pirâmide invertida: três números no topo, tendência e comparação no meio, detalhe embaixo.", "Inverted pyramid: three numbers at the top, trend and comparison in the middle, detail at the bottom.")}

l_hierarquia = {
    "id": "hierarquia-do-painel", "mundo": "06", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Hierarquia: do resumo ao detalhe", "Hierarchy: from summary to detail"),
    "seo": {"slug": "layout-de-dashboard-hierarquia",
            "titulo": P("Layout de dashboard: a pirâmide invertida, do resumo ao detalhe (aula grátis)", "Dashboard layout: the inverted pyramid, from summary to detail (free lesson)"),
            "descricao": P("KPIs no topo, tendência no meio, detalhe embaixo. Monte um painel encaixando visuais e aprenda a regra dos cinco segundos, grátis e do zero.",
                           "KPIs at the top, trend in the middle, detail at the bottom. Build a dashboard by placing visuals and learn the five-second rule, free and from zero.")},
    "cartoes": [
        cartao(P("Um painel se lê como jornal: de cima para baixo, da esquerda para a direita. Por isso eu monto em **pirâmide invertida**: no **topo**, os poucos números que respondem à pergunta; no **meio**, a tendência e a comparação; **embaixo**, o detalhe para quem quiser cavar.",
                 "A dashboard reads like a newspaper: top to bottom, left to right. That's why I build it as an **inverted pyramid**: at the **top**, the few numbers that answer the question; in the **middle**, trend and comparison; at the **bottom**, detail for whoever wants to dig."),
               titulo=P("Pirâmide invertida", "Inverted pyramid"),
               termo=(P("Pirâmide invertida", "Inverted pyramid"), P("Organização do painel: resumo no topo, contexto no meio, detalhe embaixo.", "Dashboard layout: summary at the top, context in the middle, detail at the bottom."))),
        cartao(P("O teste dos **cinco segundos**: se a diretora olhar o painel por cinco segundos, ela sabe se o mês foi bom? Se não, o topo está errado.",
                 "The **five-second test**: if the director looks at the dashboard for five seconds, does she know whether the month was good? If not, the top is wrong."),
               titulo=P("Cinco segundos", "Five seconds"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Monte o painel de vendas do Café Órion: encaixe cada visual na área certa.", "Build Café Órion's sales dashboard: place each visual in the right area."), PAINEL_1,
             pistas(("O que precisa ser visto em cinco segundos?", "What needs to be seen in five seconds?"),
                    ("Os três cartões vão no topo; a tabela, embaixo.", "The three cards go at the top; the table at the bottom."),
                    ("Demonstração: topo = **três cartões**; centro = **linha por mês** e **barras por loja**; embaixo = **tabela por produto**.", "Walkthrough: top = **three cards**; middle = **line by month** and **bars by store**; bottom = **table by product**.")),
             P("Resumo, contexto, detalhe.", "Summary, context, detail.")),
        banc(P("Coloque na **ordem de leitura** de quem abre o painel.", "Put these in the **reading order** of someone opening the dashboard."),
             ordenar([P("Os números do topo: o mês foi bom?", "The top numbers: was the month good?"), P("A tendência: está subindo ou caindo?", "The trend: rising or falling?"),
                      P("A comparação: qual loja puxou o resultado?", "The comparison: which store drove the result?"), P("O detalhe: qual produto, em qual dia?", "The detail: which product, on which day?")], [2, 0, 3, 1]),
             pistas(("Do geral para o específico.", "From general to specific."), ("Primeiro “foi bom?”, por último “qual produto?”.", "First “was it good?”, last “which product?”."),
                    ("Demonstração: **números → tendência → comparação → detalhe**.", "Walkthrough: **numbers → trend → comparison → detail**.")),
             P("Quem lê decide quanto aprofundar.", "The reader decides how deep to go.")),
        esc(P("A Lia quer pôr **doze cartões** no topo, “para não faltar nada”. O que acontece?", "Lia wants to put **twelve cards** at the top, “so nothing's missing”. What happens?"), [
            op("Nada se destaca: o topo vira uma parede de números e o teste dos cinco segundos falha", "Nothing stands out: the top becomes a wall of numbers and the five-second test fails", True,
               "De três a cinco números no topo é o bastante.", "Three to five numbers at the top is enough."),
            op("Fica mais completo: quem abre o painel encontra tudo num lugar só, sem precisar rolar a página", "It's more complete: whoever opens the dashboard finds everything in one place, without scrolling", False, "Completo não é claro: o leitor não sabe para onde olhar.", "Complete isn't clear: the reader doesn't know where to look."),
            op("Não muda nada", "It changes nothing", False, "Cada número a mais disputa a atenção com os outros.", "Every extra number competes for attention with the others.")],
            pistas(("O topo serve para responder rápido.", "The top is there to answer fast."), ("Quantos números alguém lê em cinco segundos?", "How many numbers can someone read in five seconds?"),
                   ("Demonstração: com doze cartões, nada se destaca. **Três a cinco** respondem à pergunta.", "Walkthrough: with twelve cards, nothing stands out. **Three to five** answer the question.")),
            P("Menos números, mais decisão.", "Fewer numbers, more decision."), quem=Q_LIA),
    ],
    "diario": P("**Pirâmide invertida**: 3 a 5 números no topo, tendência e comparação no meio, detalhe embaixo. Teste dos cinco segundos.", "**Inverted pyramid**: 3 to 5 numbers at the top, trend and comparison in the middle, detail at the bottom. Five-second test."),
}

G_TRUNCADO = {"tipo": "grafico", "titulo": P("Receita: 2025 contra 2026 (R$ mil)", "Revenue: 2025 vs 2026 ($ thousand)"), "eixoZero": False,
              "pontos": [{"rot": "2025", "v": 98}, {"rot": "2026", "v": 102, "destaque": True}]}
G_HONESTO = {**G_TRUNCADO, "eixoZero": True, "titulo": P("O mesmo gráfico com o eixo no zero", "The same chart with the axis at zero")}

l_eixos = {
    "id": "eixos-honestos", "mundo": "06", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Eixos honestos e cores com sentido", "Honest axes and meaningful colours"),
    "seo": {"slug": "grafico-enganoso-eixo-truncado",
            "titulo": P("Gráfico enganoso: eixo truncado e cores sem sentido (aula grátis)", "Misleading charts: truncated axes and meaningless colours (free lesson)"),
            "descricao": P("Uma barra 4% maior pode parecer sete vezes maior se o eixo não começa no zero. Aprenda a desenhar eixos honestos e a usar cor com sentido, grátis e do zero.",
                           "A bar 4% taller can look seven times bigger if the axis doesn't start at zero. Learn to draw honest axes and use colour with meaning, free and from zero.")},
    "cartoes": [
        cartao(P("Olha esse gráfico que chegou ao observatório. A barra de 2026 parece **mais de sete vezes** maior que a de 2025. Mas os números são 98 e 102: só **4%** de diferença. O truque: o eixo **não começa no zero**.",
                 "Look at this chart that reached the observatory. The 2026 bar looks **more than seven times** bigger than 2025's. But the numbers are 98 and 102: only a **4%** difference. The trick: the axis **doesn't start at zero**."),
               titulo=P("A barra que cresceu sozinha", "The bar that grew on its own"), bancada=G_TRUNCADO),
        cartao(P("Em **barras**, o comprimento é a mensagem, então o eixo começa no **zero**. (Na linha, que mostra variação, dá para aproximar, avisando.) E cor: use **uma** cor de destaque para o que importa, e nunca só a cor para dizer bom ou ruim: junte um rótulo ou um sinal.",
                 "In **bars**, length is the message, so the axis starts at **zero**. (In a line, which shows change, you can zoom in, with a warning.) And colour: use **one** highlight colour for what matters, and never colour alone to say good or bad: add a label or a sign."),
               titulo=P("Zero e um destaque", "Zero and one highlight"), bancada=G_HONESTO,
               termo=(P("Eixo truncado", "Truncated axis"), P("Eixo que começa acima de zero. Em barras, exagera as diferenças.", "An axis that starts above zero. In bars, it exaggerates differences."))),
    ],
    "exercicios": [
        num(P("No gráfico truncado, quanto 2026 (102) cresceu de **verdade** sobre 2025 (98), em %? Uma casa decimal.", "In the truncated chart, how much did 2026 (102) **really** grow over 2025 (98), in %? One decimal place."), 4.1,
            pistas(("Variação = 102 ÷ 98 − 1.", "Change = 102 ÷ 98 − 1."), ("102 ÷ 98 ≈ 1,041.", "102 ÷ 98 ≈ 1.041."), ("Demonstração: ≈ **4,1%**, bem longe de sete vezes.", "Walkthrough: ≈ **4.1%**, nowhere near seven times.")),
            P("4,1%: o eixo truncado transformou um passinho num salto.", "4.1%: the truncated axis turned a small step into a leap."), tol=0.1, unidade="%", bancada=G_TRUNCADO),
        esc(P("Qual a correção certa para esse gráfico de **barras**?", "What's the right fix for this **bar** chart?"), [
            op("Começar o eixo no zero", "Start the axis at zero", True, "Em barras, o comprimento precisa ser proporcional ao valor.", "In bars, length must be proportional to the value."),
            op("Pintar a barra de 2026 de verde forte", "Paint the 2026 bar bright green", False, "Cor não conserta a proporção errada.", "Colour doesn't fix the wrong proportion."),
            op("Tirar os números das barras", "Remove the numbers from the bars", False, "Sem os números, o engano fica ainda maior.", "Without the numbers, the deception gets even bigger.")],
            pistas(("O que a barra comunica?", "What does a bar communicate?"), ("O comprimento só é honesto se começar do zero.", "Length is only honest if it starts from zero."),
                   ("Demonstração: com o eixo no **zero**, as barras de 98 e 102 ficam quase iguais, como os números.", "Walkthrough: with the axis at **zero**, the 98 and 102 bars look almost equal, like the numbers.")),
            P("Barras sempre do zero.", "Bars always from zero."), bancada=G_HONESTO),
        banc(P("Separe as práticas de cor do painel: **com sentido** ou **sem sentido**?", "Sort the dashboard colour practices: **meaningful** or **meaningless**?"),
             classificar([
                 (P("Uma cor de destaque só para a loja que a pergunta cita", "One highlight colour only for the store the question mentions"), "sim", None),
                 (P("Cada barra de uma cor diferente, “para ficar alegre”", "Each bar a different colour, “to make it cheerful”"), "nao", P("Cores demais viram ruído: o olho procura um significado que não existe.", "Too many colours become noise: the eye looks for a meaning that isn't there.")),
                 (P("Queda em vermelho e com o sinal “−” ao lado", "Drop in red with a “−” sign next to it"), "sim", P("Cor mais sinal: quem não distingue vermelho também entende.", "Colour plus sign: people who can't see red still understand.")),
                 (P("A mesma loja com cores diferentes em dois gráficos", "The same store in different colours on two charts"), "nao", P("Cor da categoria precisa ser a mesma no painel inteiro.", "A category's colour must be the same across the whole dashboard.")),
             ], [("sim", P("Com sentido", "Meaningful")), ("nao", P("Sem sentido", "Meaningless"))]),
             pistas(("A cor está dizendo alguma coisa?", "Is the colour saying something?"), ("Cor boa é consistente e tem um motivo.", "Good colour is consistent and has a reason."),
                    ("Demonstração: **com sentido** = um destaque, vermelho com sinal. **Sem sentido** = arco-íris, cores trocadas entre gráficos.", "Walkthrough: **meaningful** = one highlight, red with a sign. **Meaningless** = rainbow, colours swapped between charts.")),
             P("Cor é informação: use pouco e sempre igual.", "Colour is information: use little and always the same way.")),
    ],
    "diario": P("Barras com eixo no **zero**; **uma** cor de destaque; cor nunca sozinha para dizer bom ou ruim.", "Bars with the axis at **zero**; **one** highlight colour; never colour alone to say good or bad."),
}

l_acessivel = {
    "id": "painel-acessivel", "mundo": "06", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Painel acessível: contraste e texto alternativo", "Accessible dashboards: contrast and alt text"),
    "seo": {"slug": "dashboard-acessivel-contraste-texto-alternativo",
            "titulo": P("Dashboard acessível: contraste, texto alternativo e cor (aula grátis)", "Accessible dashboards: contrast, alt text and colour (free lesson)"),
            "descricao": P("Um painel bom serve para todo mundo: contraste de 4,5:1, texto alternativo que diz a conclusão e informação que não depende só da cor. Pratique grátis.",
                           "A good dashboard works for everyone: 4.5:1 contrast, alt text that states the conclusion and information that doesn't depend on colour alone. Practise for free.")},
    "cartoes": [
        cartao(P("Um painel é para **todo mundo** da empresa: quem usa leitor de tela, quem não distingue vermelho de verde, quem abre no celular ao sol. Três regras resolvem quase tudo: **contraste** (texto pelo menos 4,5:1 contra o fundo), **cor nunca sozinha** e **texto alternativo** em cada gráfico.",
                 "A dashboard is for **everyone** in the company: people using screen readers, people who can't tell red from green, people opening it on a phone in the sun. Three rules solve almost everything: **contrast** (text at least 4.5:1 against the background), **never colour alone** and **alt text** on every chart."),
               titulo=P("Para todo mundo", "For everyone"),
               termo=(P("Texto alternativo", "Alt text"), P("Descrição do gráfico para quem não o vê. Diz a conclusão, não a aparência.", "A description of the chart for those who can't see it. It states the conclusion, not the look."))),
        cartao(P("O texto alternativo bom diz **o que o gráfico mostra**, como eu diria numa reunião: “Receita por loja em junho: Norte lidera com 32 mil, Serra fica em último com 12”. Não “gráfico de barras azul”.",
                 "Good alt text says **what the chart shows**, as I'd say in a meeting: “Revenue by store in June: Norte leads with 32 thousand, Serra is last with 12”. Not “blue bar chart”."),
               titulo=P("Diga a conclusão", "State the conclusion"), bancada=G_LOJAS),
    ],
    "exercicios": [
        esc(P("Qual é o melhor texto alternativo para o gráfico de receita por loja?", "Which is the best alt text for the revenue-by-store chart?"), [
            op("Receita por loja em junho: Norte lidera com R$ 32 mil; Serra é a menor, com R$ 12 mil", "Revenue by store in June: Norte leads with $32 thousand; Serra is the lowest, with $12 thousand", True,
               "Diz o assunto, o período e a conclusão.", "It states the subject, the period and the conclusion."),
            op("Gráfico de barras azul", "Blue bar chart", False, "Descreve a aparência, não a informação.", "It describes the look, not the information."),
            op("Imagem", "Image", False, "Não diz nada a quem não vê.", "It tells nothing to those who can't see."),],
            pistas(("O que a pessoa que não vê precisa saber?", "What does someone who can't see need to know?"), ("O que você diria em voz alta numa reunião?", "What would you say out loud in a meeting?"),
                   ("Demonstração: **assunto + período + conclusão**: “Receita por loja em junho: Norte lidera...”.", "Walkthrough: **subject + period + conclusion**: “Revenue by store in June: Norte leads...”.")),
            P("Texto alternativo é a conclusão do gráfico em palavras.", "Alt text is the chart's conclusion in words."), bancada=G_LOJAS),
        banc(P("Revise o painel: cada item é **acessível** ou **precisa de ajuste**?", "Review the dashboard: is each item **accessible** or does it **need fixing**?"),
             classificar([
                 (P("Texto cinza-claro sobre fundo branco", "Light grey text on a white background"), "ajuste", P("Contraste baixo: abaixo de 4,5:1, muita gente não lê.", "Low contrast: below 4.5:1, many people can't read it.")),
                 (P("Meta batida só com a barra verde, sem rótulo", "Target hit shown only with a green bar, no label"), "ajuste", P("Cor sozinha: quem não vê verde não sabe se bateu.", "Colour alone: those who can't see green don't know if it was hit.")),
                 (P("Cada gráfico com um título que diz a conclusão", "Each chart with a title stating the conclusion"), "ok", None),
                 (P("Rótulos de valor nas barras, além da cor", "Value labels on the bars, as well as colour"), "ok", None),
                 (P("Legenda com letras de 8 px", "Legend in 8 px letters"), "ajuste", P("Pequeno demais: no celular, ninguém lê.", "Too small: on a phone, nobody can read it.")),
             ], [("ok", P("Acessível", "Accessible")), ("ajuste", P("Precisa de ajuste", "Needs fixing"))]),
             pistas(("Imagine ler com pouca visão, sem cor, ou só ouvindo.", "Imagine reading with low vision, without colour, or just listening."),
                    ("Contraste baixo, cor sozinha e letra miúda são os três vilões.", "Low contrast, colour alone and tiny text are the three villains."),
                    ("Demonstração: **ajuste** = cinza-claro, só verde, 8 px. **Acessível** = títulos com conclusão, rótulos de valor.", "Walkthrough: **fix** = light grey, green only, 8 px. **Accessible** = conclusion titles, value labels.")),
             P("Acessibilidade é parte do painel, não um extra.", "Accessibility is part of the dashboard, not an extra.")),
        esc(P("O título de um gráfico pode ajudar na acessibilidade. Qual é melhor?", "A chart title can help accessibility. Which is better?"), [
            op("Norte puxa o crescimento de junho", "Norte drives June's growth", True, "Título com a conclusão ajuda todo mundo, inclusive quem usa leitor de tela.", "A title with the conclusion helps everyone, including screen reader users."),
            op("Gráfico 3: receita por loja (junho)", "Chart 3: revenue by store (June)", False, "Não diz nada sobre o conteúdo.", "It says nothing about the content."),
            op("Vendas", "Sales", False, "Diz o assunto, mas não o que se descobriu.", "It says the subject, but not what was found.")],
            pistas(("Um bom título responde a “e daí?”.", "A good title answers “so what?”."), ("Título informativo em vez de rótulo.", "An informative title instead of a label."),
                   ("Demonstração: **“Norte puxa o crescimento de junho”** já conta a história.", "Walkthrough: **“Norte drives June's growth”** already tells the story.")),
            P("Título que conclui: metade do trabalho do texto alternativo já está feita.", "A concluding title: half the alt text's work is already done.")),
    ],
    "diario": P("Painel acessível: **contraste 4,5:1**, **cor nunca sozinha** (rótulo ou sinal) e **texto alternativo** que diz a conclusão.", "Accessible dashboard: **4.5:1 contrast**, **never colour alone** (label or sign) and **alt text** that states the conclusion."),
}

PAINEL_D = {**PAINEL_1, "titulo": P("Café Órion · Onde abrir a próxima loja", "Café Órion · Where to open the next store"),
            "opcoes": [VIS[k] for k in ["rosca3d", "kpi_receita", "tabela_prod", "medidor", "kpi_yoy", "linha_mes", "barras_loja", "kpi_ticket"]],
            "ok": P("Sem rosca 3D, sem medidor: cada visual responde à pergunta da diretoria.", "No 3D donut, no gauge: every visual answers the board's question.")}
d_dashboard = {
    "id": "desafio-painel-da-diretoria", "mundo": "06", "tipo": "desafio", "minutos": 7, "quem": Q_OWL,
    "titulo": P("Desafio: o painel da diretoria", "Challenge: the board's dashboard"),
    "exercicios": [
        banc(P("A diretoria do Café Órion vai decidir **onde abrir a próxima loja**. Monte o painel; cuidado: alguns visuais não deveriam entrar.", "Café Órion's board will decide **where to open the next store**. Build the dashboard; careful: some visuals shouldn't go in."), PAINEL_D,
             pistas(("Cada visual responde à pergunta da diretoria?", "Does each visual answer the board's question?"),
                    ("Rosca 3D distorce; o medidor é de outra pergunta.", "The 3D donut distorts; the gauge belongs to another question."),
                    ("Demonstração: topo = **três cartões**; centro = **linha** e **barras por loja**; embaixo = **tabela**. Rosca 3D e medidor ficam de fora.", "Walkthrough: top = **three cards**; middle = **line** and **bars by store**; bottom = **table**. The 3D donut and gauge stay out.")),
             P("Um painel que responde a uma decisão.", "A dashboard that answers a decision.")),
        banc(P("Para o visual do centro, a pergunta é **“qual loja vende mais?”** (receita de junho por loja). Que gráfico?", "For the middle visual, the question is **“which store sells the most?”** (June revenue by store). Which chart?"),
             {**G_LOJAS, "escolher": ["pizza", "barras", "cartao", "linha"], "certo": "barras", "fb": FB_TIPOS_LOJA},
             pistas(("É uma comparação entre lojas.", "It's a comparison between stores."), ("Comprimentos lado a lado.", "Lengths side by side."), ("Demonstração: **barras**, em ordem.", "Walkthrough: **bars**, sorted.")),
             P("Barras ordenadas: a líder aparece primeiro.", "Sorted bars: the leader shows first.")),
        esc(P("O painel vai para a intranet. Qual texto alternativo vai no gráfico de barras?", "The dashboard goes on the intranet. Which alt text goes on the bar chart?"), [
            op("Receita de junho por loja: Norte lidera (R$ 32 mil), seguida de Sul (24) e Centro (21); Praia e Serra ficam em 15 ou menos", "June revenue by store: Norte leads ($32 thousand), followed by Sul (24) and Centro (21); Praia and Serra are at 15 or below", True,
               "Assunto, período e conclusão, com os números que importam.", "Subject, period and conclusion, with the numbers that matter."),
            op("Barras azuis e uma dourada", "Blue bars and one gold one", False, "Aparência, não informação.", "Look, not information."),
            op("Veja o gráfico", "See the chart", False, "Justamente o que a pessoa não consegue fazer.", "Exactly what the person can't do.")],
            pistas(("O que você diria ao telefone?", "What would you say on the phone?"), ("Assunto, período e conclusão.", "Subject, period and conclusion."),
                   ("Demonstração: “Receita de junho por loja: **Norte lidera...**”.", "Walkthrough: “June revenue by store: **Norte leads...**”.")),
            P("Painel pronto para todo mundo da diretoria.", "Dashboard ready for everyone on the board.")),
    ],
    "diario": P("Painel de decisão: pirâmide invertida, gráfico pela pergunta, nada de 3D, e texto alternativo com a conclusão.", "Decision dashboard: inverted pyramid, chart from the question, no 3D, and alt text with the conclusion."),
}

# ===================================================================================================
# MUNDO 07 · DAX (laboratório de medidas)
# ===================================================================================================
T_LAB = tabela(P("Vendas", "Sales"), [col("loja", "Loja", "Store"), col("prod", "Produto", "Product"), col("un", "Unidades", "Units", "num"), col("preco", "Preço", "Price", "moeda")],
               [["Norte", P("Café", "Coffee"), 10, 5], ["Norte", P("Bolo", "Cake"), 4, 12], ["Sul", P("Café", "Coffee"), 6, 5], ["Sul", P("Bolo", "Cake"), 8, 12], ["Centro", P("Café", "Coffee"), 12, 5]])
REC = {"f": "SOMAX", "x": {"mul": [{"col": "un"}, {"col": "preco"}]}}
REC_TXT = P("SUMX(Vendas, Vendas[Unidades] * Vendas[Preço])", "SUMX(Sales, Sales[Units] * Sales[Price])")
FIX_REC = {"nome": P("Receita", "Revenue"), "m": REC, "formato": "moeda"}


def dax(t, por, nome, alvo, candidatas, fixas=(), ok=None, modo=None, formato=None, ver_alvo=False, legenda=None):
    d = {"tipo": "dax", **t, "por": por, "nome": nome, "alvo": alvo, "fixas": list(fixas),
         "candidatas": [{"texto": tx_, "m": m, **({"fb": fb} if fb else {})} for tx_, m, fb in candidatas]}
    for k, v in (("ok", ok), ("modo", modo), ("formato", formato), ("legenda", legenda)):
        if v:
            d[k] = v
    if ver_alvo:
        d["verAlvo"] = True
    return d


l_contexto_linha = {
    "id": "contexto-de-linha", "mundo": "07", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Contexto de linha e colunas calculadas", "Row context and calculated columns"),
    "seo": {"slug": "dax-contexto-de-linha-coluna-calculada",
            "titulo": P("DAX: contexto de linha e coluna calculada (aula grátis)", "DAX: row context and calculated columns (free lesson)"),
            "descricao": P("Uma coluna calculada faz a conta linha por linha. Entenda o contexto de linha do DAX num laboratório que mostra a coluna nova em cada linha, grátis e do zero.",
                           "A calculated column does the maths row by row. Understand DAX row context in a lab that shows the new column on every row, free and from zero.")},
    "cartoes": [
        cartao(P("Bem-vinda ao **laboratório DAX** do observatório. DAX é a linguagem das medidas no Power BI. A tabela de vendas tem unidades e preço, mas não tem receita. Uma **coluna calculada** resolve: ela faz a conta **em cada linha**, olhando só os valores daquela linha.",
                 "Welcome to the observatory's **DAX lab**. DAX is the measure language in Power BI. The sales table has units and price, but no revenue. A **calculated column** solves it: it does the maths **on each row**, looking only at that row's values."),
               titulo=P("Uma conta por linha", "One calculation per row"), bancada=dados(T_LAB),
               termo=(P("Contexto de linha", "Row context"), P("Quando o DAX calcula “nesta linha”: cada coluna devolve o valor da linha atual.", "When DAX calculates “on this row”: each column returns the current row's value.")),
               formula=P("Receita = Vendas[Unidades] * Vendas[Preço]", "Revenue = Sales[Units] * Sales[Price]")),
        cartao(P("A diferença para a medida: a coluna calculada é feita **uma vez**, quando os dados carregam, e fica guardada na tabela. A medida é calculada **na hora**, para cada filtro do painel.",
                 "The difference from a measure: a calculated column is computed **once**, when the data loads, and is stored in the table. A measure is calculated **on the fly**, for each dashboard filter."),
               titulo=P("Guardada contra na hora", "Stored versus on the fly")),
    ],
    "exercicios": [
        banc(P("Crie a coluna **Receita** em Vendas: escolha a fórmula e veja o resultado em cada linha.", "Create the **Revenue** column in Sales: choose the formula and see the result on each row."),
             dax(T_LAB, "loja", P("Receita", "Revenue"), {"mul": [{"col": "un"}, {"col": "preco"}]}, [
                 (P("Vendas[Unidades] + Vendas[Preço]", "Sales[Units] + Sales[Price]"), {"soma": [{"col": "un"}, {"col": "preco"}]}, P("Somar unidades com preço mistura coisas diferentes: 10 + 5 = 15 não é receita.", "Adding units to price mixes different things: 10 + 5 = 15 isn't revenue.")),
                 (P("Vendas[Unidades] * Vendas[Preço]", "Sales[Units] * Sales[Price]"), {"mul": [{"col": "un"}, {"col": "preco"}]}, P("Unidades × preço em cada linha: 50, 48, 30, 96 e 60.", "Units × price on each row: 50, 48, 30, 96 and 60.")),
                 (P("Vendas[Preço]", "Sales[Price]"), {"col": "preco"}, P("Só o preço: falta multiplicar pelas unidades.", "Price only: it still needs multiplying by units.")),
             ], modo="coluna", formato="moeda"),
             pistas(("Receita de uma linha = ?", "Revenue of one row = ?"), ("Quantas unidades, a quanto cada uma.", "How many units, at how much each."),
                    ("Demonstração: **Vendas[Unidades] * Vendas[Preço]**: na primeira linha, 10 × 5 = 50.", "Walkthrough: **Sales[Units] * Sales[Price]**: on the first row, 10 × 5 = 50.")),
             P("A coluna calculada usa o contexto de linha: cada linha faz a própria conta.", "The calculated column uses row context: each row does its own maths.")),
        num(P("Somando a nova coluna, qual a **receita total** das cinco linhas?", "Adding up the new column, what's the **total revenue** of the five rows?"), 284,
            pistas(("Some 50 + 48 + 30 + 96 + 60.", "Add 50 + 48 + 30 + 96 + 60."), ("50 + 48 = 98; 30 + 96 = 126.", "50 + 48 = 98; 30 + 96 = 126."), ("Demonstração: 98 + 126 + 60 = **284**.", "Walkthrough: 98 + 126 + 60 = **284**.")),
            P("R$ 284 no total.", "$284 in total."), unidade=P("R$", "$"), bancada=dados(T_LAB)),
        esc(P("Se o painel filtrar só a loja **Sul**, o que acontece com a coluna calculada Receita?", "If the dashboard filters only the **Sul** store, what happens to the calculated column Revenue?"), [
            op("Nada: os valores já estão guardados em cada linha; o filtro só escolhe quais linhas entram na soma", "Nothing: the values are already stored on each row; the filter only picks which rows go into the sum", True,
               "A coluna não se recalcula; quem responde ao filtro é a medida que soma a coluna.", "The column doesn't recalculate; what responds to the filter is the measure that sums the column."),
            op("Ela é recalculada na hora só para o Sul, porque toda coluna calculada responde aos filtros do painel", "It gets recalculated on the spot just for Sul, because every calculated column responds to the dashboard filters", False, "Colunas calculadas não se recalculam por filtro.", "Calculated columns don't recalculate per filter."),
            op("Ela some", "It disappears", False, "As linhas continuam lá; o filtro só esconde as outras lojas do cálculo.", "The rows are still there; the filter just hides the other stores from the calculation.")],
            pistas(("Quando a coluna é calculada?", "When is the column calculated?"), ("Uma vez, ao carregar os dados.", "Once, when the data loads."),
                   ("Demonstração: a coluna fica **guardada**; a **medida** SUM(Receita) é que muda com o filtro: 30 + 96 = 126 no Sul.", "Walkthrough: the column is **stored**; the **measure** SUM(Revenue) is what changes with the filter: 30 + 96 = 126 in Sul.")),
            P("Coluna: linha a linha, guardada. Medida: na hora, por filtro.", "Column: row by row, stored. Measure: on the fly, per filter.")),
    ],
    "diario": P("**Contexto de linha**: a coluna calculada faz a conta em cada linha e fica guardada. A medida responde ao filtro.", "**Row context**: a calculated column does the maths on each row and is stored. A measure responds to the filter."),
}

l_calculate = {
    "id": "calculate-mudando-o-filtro", "mundo": "07", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("CALCULATE: mudando o filtro", "CALCULATE: changing the filter"),
    "seo": {"slug": "dax-calculate-explicado",
            "titulo": P("CALCULATE no DAX explicado do zero (aula grátis)", "DAX CALCULATE explained from zero (free lesson)"),
            "descricao": P("CALCULATE muda o contexto de filtro de uma medida: Receita do Café em cada loja, sem criar outra tabela. Teste fórmulas num laboratório DAX, grátis e do zero.",
                           "CALCULATE changes a measure's filter context: Coffee revenue in each store, without creating another table. Test formulas in a DAX lab, free and from zero.")},
    "cartoes": [
        cartao(P("A função mais importante do DAX é **CALCULATE**. Ela calcula uma medida **com um filtro a mais** (ou trocado). “Receita do Café” = a medida Receita, mas só nas linhas de Café, em qualquer loja que o painel estiver mostrando.",
                 "DAX's most important function is **CALCULATE**. It calculates a measure **with an extra filter** (or a replaced one). “Coffee revenue” = the Revenue measure, but only on Coffee rows, in whichever store the dashboard is showing."),
               titulo=P("A medida com outro filtro", "The measure with another filter"),
               termo=(P("CALCULATE", "CALCULATE"), P("Calcula uma medida num contexto de filtro modificado: acrescenta ou troca filtros.", "Calculates a measure in a modified filter context: adds or replaces filters.")),
               formula=P("Receita Café = CALCULATE([Receita], Vendas[Produto] = \"Café\")", "Coffee revenue = CALCULATE([Revenue], Sales[Product] = \"Coffee\")")),
        cartao(P("Se o painel já filtra a loja Norte, o CALCULATE **junta** o filtro do produto: Norte **e** Café. Mas se o filtro do CALCULATE for na mesma coluna que o painel já filtra, ele **troca** o filtro do painel pelo dele.",
                 "If the dashboard already filters the Norte store, CALCULATE **adds** the product filter: Norte **and** Coffee. But if CALCULATE's filter is on the same column the dashboard already filters, it **replaces** the dashboard's filter with its own."),
               titulo=P("Junta ou troca", "Add or replace"), bancada=dados(T_LAB)),
    ],
    "exercicios": [
        banc(P("Na matriz por loja, crie a medida **Receita Café**: a receita só do café, loja por loja.", "In the matrix by store, create the **Coffee revenue** measure: revenue from coffee only, store by store."),
             dax(T_LAB, "loja", P("Receita Café", "Coffee revenue"), {"calc": REC, "fixa": [{"c": "prod", "v": "Café"}]}, [
                 (P("SUM(Vendas[Unidades])", "SUM(Sales[Units])"), {"f": "SOMA", "c": "un"}, P("Isso conta unidades de tudo, não receita do café.", "That counts units of everything, not coffee revenue.")),
                 (P("CALCULATE([Receita], Vendas[Loja] = \"Norte\")", "CALCULATE([Revenue], Sales[Store] = \"Norte\")"), {"calc": REC, "fixa": [{"c": "loja", "v": "Norte"}]},
                  P("Esse filtro é de loja, e troca o filtro da matriz: todas as linhas mostram o Norte (98).", "That filter is on store, and it replaces the matrix filter: every row shows Norte (98).")),
                 (P("CALCULATE([Receita], Vendas[Produto] = \"Café\")", "CALCULATE([Revenue], Sales[Product] = \"Coffee\")"), {"calc": REC, "fixa": [{"c": "prod", "v": "Café"}]},
                  P("Café em cada loja: 50, 30 e 60; total 140.", "Coffee in each store: 50, 30 and 60; total 140.")),
             ], fixas=[FIX_REC]),
             pistas(("Que filtro a mais a medida precisa?", "What extra filter does the measure need?"), ("O filtro é de produto, não de loja.", "The filter is on product, not store."),
                    ("Demonstração: **CALCULATE([Receita], Vendas[Produto] = \"Café\")**: Norte 50, Sul 30, Centro 60.", "Walkthrough: **CALCULATE([Revenue], Sales[Product] = \"Coffee\")**: Norte 50, Sul 30, Centro 60.")),
             P("CALCULATE juntou o filtro de produto ao filtro de loja da matriz.", "CALCULATE added the product filter to the matrix's store filter."),
             previsao=prev(P("Na linha **Centro**, que só vende café, Receita Café vai dar…", "On the **Centro** row, which only sells coffee, Coffee revenue will be…"),
                           [P("o mesmo que a Receita (60)", "the same as Revenue (60)"), P("zero", "zero"), P("o total da rede inteira, com todas as lojas", "the total for the whole network, all stores")], 0,
                           P("No Centro toda a receita já é de café, então o filtro a mais não tira nada.", "In Centro all revenue is already coffee, so the extra filter removes nothing."))),
        num(P("Qual a **Receita Café** na linha **Total** da matriz?", "What's **Coffee revenue** on the matrix's **Total** row?"), 140,
            pistas(("No total não há filtro de loja: só o de produto.", "In the total there's no store filter: only the product one."), ("Some o café das três lojas.", "Add up the coffee from the three stores."),
                   ("Demonstração: 50 + 30 + 60 = **140**.", "Walkthrough: 50 + 30 + 60 = **140**.")),
            P("R$ 140 de café na rede.", "$140 of coffee across the network."), unidade=P("R$", "$")),
        esc(P("A matriz está na linha **Sul**. O que dá **CALCULATE([Receita], Vendas[Loja] = \"Norte\")** ali?", "The matrix is on the **Sul** row. What does **CALCULATE([Revenue], Sales[Store] = \"Norte\")** give there?"), [
            op("98, a receita do Norte: o filtro do CALCULATE troca o filtro de loja da linha", "98, Norte's revenue: CALCULATE's filter replaces the row's store filter", True,
               "Mesma coluna: o filtro de dentro vence o de fora.", "Same column: the inner filter beats the outer one."),
            op("Em branco, porque uma linha não pode ser do Sul e do Norte ao mesmo tempo e os dois filtros se somam", "Blank, because a row can't be Sul and Norte at the same time and the two filters add up", False, "Ele não junta os dois filtros de loja; ele troca.", "It doesn't combine the two store filters; it replaces."),
            op("126, a receita do Sul", "126, Sul's revenue", False, "O filtro da linha foi trocado pelo do CALCULATE.", "The row's filter was replaced by CALCULATE's.")],
            pistas(("Os dois filtros são na mesma coluna?", "Are both filters on the same column?"), ("Na mesma coluna, o CALCULATE troca.", "On the same column, CALCULATE replaces."),
                   ("Demonstração: Loja = Sul (linha) é **trocado** por Loja = Norte. Resultado: 50 + 48 = **98**.", "Walkthrough: Store = Sul (row) is **replaced** by Store = Norte. Result: 50 + 48 = **98**.")),
            P("CALCULATE junta filtros de colunas diferentes e troca o da mesma coluna.", "CALCULATE adds filters on different columns and replaces the one on the same column."), quem=Q_LIA),
    ],
    "diario": P("**CALCULATE**(medida, filtro): junta o filtro se a coluna é outra, troca se é a mesma.", "**CALCULATE**(measure, filter): adds the filter if the column is different, replaces it if it's the same."),
}

PCT_LOJA = {"div": [REC, {"calc": REC, "todas": ["loja"]}]}
l_all = {
    "id": "all-e-porcentagem-do-total", "mundo": "07", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("ALL e a porcentagem do total", "ALL and percentage of total"),
    "seo": {"slug": "dax-all-porcentagem-do-total",
            "titulo": P("Porcentagem do total no DAX com ALL e CALCULATE (aula grátis)", "Percentage of total in DAX with ALL and CALCULATE (free lesson)"),
            "descricao": P("Para mostrar quanto cada loja representa do total, o denominador precisa ignorar o filtro da linha. Aprenda ALL num laboratório DAX, grátis e do zero.",
                           "To show how much each store represents of the total, the denominator must ignore the row's filter. Learn ALL in a DAX lab, free and from zero.")},
    "cartoes": [
        cartao(P("A diretora quer saber **quanto cada loja representa** da receita da rede. Em cada linha, a conta é: receita da loja ÷ receita da **rede inteira**. O problema: na linha Norte, a medida Receita só enxerga o Norte. Como pegar o total?",
                 "The director wants to know **how much each store represents** of the network's revenue. On each row, the maths is: store revenue ÷ **whole network** revenue. The problem: on the Norte row, the Revenue measure only sees Norte. How do we get the total?"),
               titulo=P("O denominador teimoso", "The stubborn denominator")),
        cartao(P("**ALL** tira os filtros de uma coluna (ou tabela). Dentro do CALCULATE, ele faz a medida ignorar o filtro de loja: CALCULATE([Receita], ALL(Vendas[Loja])) dá **284 em toda linha**. Aí é só dividir.",
                 "**ALL** removes the filters from a column (or table). Inside CALCULATE, it makes the measure ignore the store filter: CALCULATE([Revenue], ALL(Sales[Store])) gives **284 on every row**. Then you just divide."),
               titulo=P("ALL tira o filtro", "ALL removes the filter"),
               termo=(P("ALL", "ALL"), P("Remove os filtros de uma coluna ou tabela dentro do CALCULATE. Base da porcentagem do total.", "Removes the filters from a column or table inside CALCULATE. The basis of percentage of total.")),
               formula=P("% do total = DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Loja])))", "% of total = DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Store])))")),
    ],
    "exercicios": [
        banc(P("Crie **% da rede**: quanto cada loja representa da receita total.", "Create **% of network**: how much each store represents of total revenue."),
             dax(T_LAB, "loja", P("% da rede", "% of network"), PCT_LOJA, [
                 (P("DIVIDE([Receita], [Receita])", "DIVIDE([Revenue], [Revenue])"), {"div": [REC, REC]}, P("Receita da loja ÷ ela mesma = 100% em toda linha.", "Store revenue ÷ itself = 100% on every row.")),
                 (P("DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Loja])))", "DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Store])))"), PCT_LOJA,
                  P("Norte 34,5%, Sul 44,4%, Centro 21,1%: somam 100%.", "Norte 34.5%, Sul 44.4%, Centro 21.1%: they add up to 100%.")),
                 (P("DIVIDE([Receita], SUM(Vendas[Unidades]))", "DIVIDE([Revenue], SUM(Sales[Units]))"), {"div": [REC, {"f": "SOMA", "c": "un"}]}, P("Isso é receita por unidade (preço médio), não participação.", "That's revenue per unit (average price), not share.")),
             ], fixas=[FIX_REC, {"nome": P("Receita da rede", "Network revenue"), "m": {"calc": REC, "todas": ["loja"]}, "formato": "moeda"}], formato="pct"),
             pistas(("O denominador precisa ser o mesmo em toda linha.", "The denominator must be the same on every row."), ("Use o CALCULATE com ALL(Vendas[Loja]).", "Use CALCULATE with ALL(Sales[Store])."),
                    ("Demonstração: **DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Loja])))**: Norte 98 ÷ 284 = 34,5%.", "Walkthrough: **DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Store])))**: Norte 98 ÷ 284 = 34.5%.")),
             P("O numerador respeita a linha; o denominador ignora a loja.", "The numerator respects the row; the denominator ignores the store.")),
        num(P("Qual a participação do **Sul** (126 de 284), em %? Uma casa decimal.", "What's **Sul**'s share (126 of 284), in %? One decimal place."), 44.4,
            pistas(("126 ÷ 284.", "126 ÷ 284."), ("≈ 0,4437.", "≈ 0.4437."), ("Demonstração: **44,4%**.", "Walkthrough: **44.4%**.")), P("O Sul é a maior loja da rede: 44,4%.", "Sul is the network's biggest store: 44.4%."), tol=0.1, unidade="%"),
        esc(P("Na linha **Total**, quanto dá a medida % da rede?", "On the **Total** row, what does the % of network measure give?"), [
            op("100%", "100%", True, "No total, o numerador e o denominador são os mesmos 284.", "In the total, numerator and denominator are the same 284."),
            op("33,3%, a média das lojas", "33.3%, the stores' average", False, "A medida não tira média: divide 284 por 284.", "The measure doesn't average: it divides 284 by 284."),
            op("Em branco", "Blank", False, "O denominador não é zero, então DIVIDE devolve o número.", "The denominator isn't zero, so DIVIDE returns the number.")],
            pistas(("Sem filtro de loja, quanto vale [Receita]?", "With no store filter, what's [Revenue]?"), ("E o denominador com ALL?", "And the denominator with ALL?"),
                   ("Demonstração: 284 ÷ 284 = **100%**. Bom sinal: as partes somam o todo.", "Walkthrough: 284 ÷ 284 = **100%**. A good sign: the parts add up to the whole.")),
            P("Conferência rápida: o total de uma participação é sempre 100%.", "Quick check: a share's total is always 100%.")),
    ],
    "diario": P("**% do total** = DIVIDE([Medida], CALCULATE([Medida], **ALL**(coluna))). O total dá 100%.", "**% of total** = DIVIDE([Measure], CALCULATE([Measure], **ALL**(column))). The total is 100%."),
}

ERRO_PRODUTO = {"mul": [{"f": "SOMA", "c": "un"}, {"f": "SOMA", "c": "preco"}]}
l_iteradores = {
    "id": "iteradores-sumx", "mundo": "07", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Iteradores: SUMX e AVERAGEX", "Iterators: SUMX and AVERAGEX"),
    "seo": {"slug": "dax-sumx-averagex-iteradores",
            "titulo": P("SUMX e AVERAGEX: quando SUM não basta (aula grátis)", "SUMX and AVERAGEX: when SUM isn't enough (free lesson)"),
            "descricao": P("SUM(Unidades) × SUM(Preço) dá um número absurdo. Aprenda os iteradores do DAX, que fazem a conta linha a linha e depois somam, grátis e do zero.",
                           "SUM(Units) × SUM(Price) gives an absurd number. Learn DAX iterators, which do the maths row by row and then add up, free and from zero.")},
    "cartoes": [
        cartao(P("Dá para ter a receita **sem** criar a coluna calculada? Dá, com um **iterador**. **SUMX** passa linha por linha da tabela, faz a conta de cada uma (unidades × preço) e **depois** soma tudo. É o contexto de linha dentro de uma medida.",
                 "Can we get revenue **without** creating the calculated column? Yes, with an **iterator**. **SUMX** goes through the table row by row, does each row's maths (units × price) and **then** adds it all up. It's row context inside a measure."),
               titulo=P("Linha a linha, depois soma", "Row by row, then add"),
               termo=(P("Iterador (SUMX)", "Iterator (SUMX)"), P("Função que calcula uma expressão em cada linha e depois soma (SUMX) ou tira a média (AVERAGEX).", "A function that evaluates an expression on each row and then adds (SUMX) or averages (AVERAGEX).")),
               formula=REC_TXT),
        cartao(P("Por que não **SUM(Unidades) × SUM(Preço)**? Porque isso multiplica os totais: 40 unidades × R$ 39 de preços somados = 1.560. Preços não se somam, e a conta perde quem vendeu o quê.",
                 "Why not **SUM(Units) × SUM(Price)**? Because it multiplies the totals: 40 units × $39 of summed prices = 1,560. Prices don't add up, and the maths loses who sold what."),
               titulo=P("O atalho errado", "The wrong shortcut"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Crie a medida **Receita** sem coluna calculada. Compare as fórmulas na matriz por loja.", "Create the **Revenue** measure without a calculated column. Compare the formulas in the matrix by store."),
             dax(T_LAB, "loja", P("Receita", "Revenue"), REC, [
                 (P("SUM(Vendas[Unidades]) * SUM(Vendas[Preço])", "SUM(Sales[Units]) * SUM(Sales[Price])"), ERRO_PRODUTO, P("Multiplica totais: no Norte, 14 × 17 = 238, mas a receita é 98.", "It multiplies totals: in Norte, 14 × 17 = 238, but revenue is 98.")),
                 (P("SUMX(Vendas, Vendas[Unidades] * Vendas[Preço])", "SUMX(Sales, Sales[Units] * Sales[Price])"), REC, P("Linha a linha, depois soma: Norte 98, Sul 126, Centro 60.", "Row by row, then add: Norte 98, Sul 126, Centro 60.")),
                 (P("SUM(Vendas[Preço])", "SUM(Sales[Price])"), {"f": "SOMA", "c": "preco"}, P("Somar preços não é receita.", "Adding prices isn't revenue.")),
             ]),
             pistas(("A conta precisa ser feita em cada linha antes de somar.", "The maths must be done on each row before adding."), ("Qual função passa linha por linha?", "Which function goes row by row?"),
                    ("Demonstração: **SUMX(Vendas, Vendas[Unidades] * Vendas[Preço])**: 50 + 48 no Norte = 98.", "Walkthrough: **SUMX(Sales, Sales[Units] * Sales[Price])**: 50 + 48 in Norte = 98.")),
             P("SUMX: o contexto de linha dentro de uma medida que respeita o filtro.", "SUMX: row context inside a measure that respects the filter."),
             previsao=prev(P("No Total, SUM(Unidades) × SUM(Preço) vai dar…", "In the Total, SUM(Units) × SUM(Price) will give…"),
                           [P("muito mais que 284", "much more than 284"), P("exatamente 284", "exactly 284"), P("menos que 284", "less than 284")], 0,
                           P("40 × 39 = 1.560: multiplicar totais infla tudo.", "40 × 39 = 1,560: multiplying totals inflates everything."))),
        num(P("No **Total**, quanto dá a fórmula errada SUM(Vendas[Unidades]) × SUM(Vendas[Preço])?", "In the **Total**, what does the wrong formula SUM(Sales[Units]) × SUM(Sales[Price]) give?"), 1560,
            pistas(("Some as unidades e some os preços.", "Add up the units and add up the prices."), ("Unidades: 10 + 4 + 6 + 8 + 12 = 40. Preços: 5 + 12 + 5 + 12 + 5 = 39.", "Units: 10 + 4 + 6 + 8 + 12 = 40. Prices: 5 + 12 + 5 + 12 + 5 = 39."),
                   ("Demonstração: 40 × 39 = **1.560**, contra os 284 certos.", "Walkthrough: 40 × 39 = **1,560**, against the correct 284.")),
            P("1.560: mais de cinco vezes a receita real.", "1,560: more than five times the real revenue."), erros=[erro(284, "Esse é o valor certo (SUMX). A pergunta pede o da fórmula errada.", "That's the correct value (SUMX). The question asks for the wrong formula's.")],
            unidade=P("R$", "$"), bancada=dados(T_LAB)),
        esc(P("E **AVERAGEX**(Vendas, Vendas[Unidades] * Vendas[Preço])? O que ela calcula?", "And **AVERAGEX**(Sales, Sales[Units] * Sales[Price])? What does it calculate?"), [
            op("A receita média por linha de venda (284 ÷ 5 = 56,80)", "The average revenue per sales row (284 ÷ 5 = 56.80)", True, "Calcula cada linha e tira a média.", "It evaluates each row and takes the average."),
            op("O preço médio por unidade vendida, contando todas as linhas", "The average price per unit sold, counting every one of the rows", False, "Preço médio por unidade é SUMX ÷ SUM(Unidades) = 7,10.", "Average price per unit is SUMX ÷ SUM(Units) = 7.10."),
            op("A média das unidades", "The average of the units", False, "Ela multiplica unidades por preço antes de tirar a média.", "It multiplies units by price before averaging.")],
            pistas(("AVERAGEX faz o mesmo que SUMX, mas no fim...", "AVERAGEX does the same as SUMX, but at the end..."), ("...tira a média em vez de somar.", "...it averages instead of adding."),
                   ("Demonstração: (50 + 48 + 30 + 96 + 60) ÷ 5 = **56,80** por linha.", "Walkthrough: (50 + 48 + 30 + 96 + 60) ÷ 5 = **56.80** per row.")),
            P("Iteradores: a conta por linha, depois o resumo.", "Iterators: the maths per row, then the summary.")),
    ],
    "diario": P("**SUMX/AVERAGEX**: calcula em cada linha e depois soma ou tira a média. Nunca multiplique totais.", "**SUMX/AVERAGEX**: evaluate on each row, then add or average. Never multiply totals."),
}

BOLO = {"calc": REC, "fixa": [{"c": "prod", "v": "Bolo"}]}
PCT_BOLO = {"div": [BOLO, {"calc": REC, "fixa": [{"c": "prod", "v": "Bolo"}], "todas": ["loja"]}]}
d_dax = {
    "id": "desafio-laboratorio-dax", "mundo": "07", "tipo": "desafio", "minutos": 8, "quem": Q_OWL,
    "titulo": P("Desafio: o laboratório da confeitaria", "Challenge: the bakery lab"),
    "exercicios": [
        banc(P("A diretoria quer saber **de onde vem a receita de bolo**: que parte do bolo da rede cada loja vende. Crie **% do bolo**.", "The board wants to know **where cake revenue comes from**: what share of the network's cake each store sells. Create **% of cake**."),
             dax(T_LAB, "loja", P("% do bolo", "% of cake"), PCT_BOLO, [
                 (P("DIVIDE(CALCULATE([Receita], Vendas[Produto] = \"Bolo\"), [Receita])", "DIVIDE(CALCULATE([Revenue], Sales[Product] = \"Cake\"), [Revenue])"),
                  {"div": [BOLO, REC]}, P("Isso é quanto do faturamento de cada loja vem do bolo (no Norte, 48 de 98), não a parte da loja no bolo da rede.", "That's how much of each store's revenue comes from cake (in Norte, 48 of 98), not the store's share of the network's cake.")),
                 (P("DIVIDE(CALCULATE([Receita], Vendas[Produto] = \"Bolo\"), CALCULATE([Receita], Vendas[Produto] = \"Bolo\", ALL(Vendas[Loja])))", "DIVIDE(CALCULATE([Revenue], Sales[Product] = \"Cake\"), CALCULATE([Revenue], Sales[Product] = \"Cake\", ALL(Sales[Store])))"), PCT_BOLO,
                  P("Norte 33,3%, Sul 66,7%, Centro 0%: o bolo mora no Sul.", "Norte 33.3%, Sul 66.7%, Centro 0%: cake lives in Sul.")),
                 (P("DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Loja])))", "DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Store])))"), PCT_LOJA, P("Essa é a % da rede em tudo, não só no bolo.", "That's the share of the network for everything, not just cake.")),
             ], fixas=[FIX_REC, {"nome": P("Receita Bolo", "Cake revenue"), "m": BOLO, "formato": "moeda"}], formato="pct"),
             pistas(("Numerador: o bolo da loja. Denominador: o bolo da rede.", "Numerator: the store's cake. Denominator: the network's cake."),
                    ("O denominador precisa do filtro de bolo **e** do ALL na loja.", "The denominator needs the cake filter **and** ALL on store."),
                    ("Demonstração: **bolo da loja ÷ CALCULATE(bolo, ALL(Loja))**: Sul 96 ÷ 144 = 66,7%.", "Walkthrough: **store cake ÷ CALCULATE(cake, ALL(Store))**: Sul 96 ÷ 144 = 66.7%.")),
             P("CALCULATE com dois ajustes: um filtro a mais (Bolo) e um a menos (Loja).", "CALCULATE with two tweaks: one more filter (Cake) and one fewer (Store).")),
        num(P("Qual a receita de **bolo da rede inteira**?", "What's the **whole network's** cake revenue?"), 144,
            pistas(("Bolo no Norte e no Sul; o Centro não vende bolo.", "Cake in Norte and Sul; Centro doesn't sell cake."), ("4 × 12 e 8 × 12.", "4 × 12 and 8 × 12."), ("Demonstração: 48 + 96 = **144**.", "Walkthrough: 48 + 96 = **144**.")),
            P("R$ 144 de bolo na rede.", "$144 of cake in the network."), unidade=P("R$", "$"), bancada=dados(T_LAB)),
        esc(P("A Lia propõe a medida **SUM(Vendas[Unidades]) * SUM(Vendas[Preço])** para a receita de bolo. Qual é o problema?", "Lia proposes the measure **SUM(Sales[Units]) * SUM(Sales[Price])** for cake revenue. What's the problem?"), [
            op("Multiplica totais: em qualquer contexto com mais de uma linha, o número infla", "It multiplies totals: in any context with more than one row, the number inflates", True,
               "Bolo na rede: 12 unidades × 24 de preços somados = 288, o dobro dos 144 reais.", "Cake in the network: 12 units × 24 of summed prices = 288, twice the real 144."),
            op("Nenhum: multiplicar as duas somas dá o mesmo que SUMX em qualquer filtro do painel", "None: multiplying the two sums gives the same as SUMX under any dashboard filter", False, "Só dá igual quando há uma linha só.", "It's only the same when there's a single row."),
            op("DAX não aceita multiplicar medidas", "DAX doesn't allow multiplying measures", False, "Aceita; o problema é a conta, não a sintaxe.", "It does; the problem is the maths, not the syntax.")],
            pistas(("Lembra do 1.560?", "Remember the 1,560?"), ("Teste com o bolo da rede: 4 + 8 unidades, 12 + 12 de preço.", "Test with the network's cake: 4 + 8 units, 12 + 12 of price."),
                   ("Demonstração: 12 × 24 = **288**, contra 144 com SUMX.", "Walkthrough: 12 × 24 = **288**, against 144 with SUMX.")),
            P("Laboratório fechado: filtro, ALL e iterador, cada um no seu lugar.", "Lab closed: filter, ALL and iterator, each in its place."), quem=Q_LIA),
    ],
    "diario": P("Participação dentro de um recorte: CALCULATE com o **filtro a mais** no numerador e **filtro a mais + ALL** no denominador.", "Share within a slice: CALCULATE with the **extra filter** in the numerator and **extra filter + ALL** in the denominator."),
}

# ===================================================================================================
# MUNDO 08 · DRIVERS (FATORES): preço, volume e mix
# ===================================================================================================
T_CAFE1 = tabela(P("Café: 2025 contra 2026", "Coffee: 2025 vs 2026"), [col("ano", "Ano", "Year", "ano"), col("un", "Unidades", "Units", "num"), col("preco", "Preço", "Price", "moeda"), col("rec", "Receita", "Revenue", "moeda")],
                 [[2025, 1000, 5, 5000], [2026, 1200, 5, 6000]])
T_CAFE2 = tabela(P("Café: 2025 contra 2026", "Coffee: 2025 vs 2026"), [col("ano", "Ano", "Year", "ano"), col("un", "Unidades", "Units", "num"), col("preco", "Preço", "Price", "moeda"), col("rec", "Receita", "Revenue", "moeda")],
                 [[2025, 1000, 5, 5000], [2026, 1200, 5.5, 6600]])
T_MIX = tabela(P("Café Órion: dois produtos", "Café Órion: two products"),
               [col("prod", "Produto", "Product"), col("u25", "Unid. 2025", "Units 2025", "num"), col("p25", "Preço 2025", "Price 2025", "moeda"), col("u26", "Unid. 2026", "Units 2026", "num"), col("p26", "Preço 2026", "Price 2026", "moeda")],
               [[P("Café", "Coffee"), 1000, 5, 1100, 5.5], [P("Bolo", "Cake"), 500, 12, 400, 12]])


def ponte(inicio, fim, efeitos, ok, titulo=None, tol=0.5):
    d = {"tipo": "ponte", "inicio": {"rot": inicio[0], "v": inicio[1]}, "fim": {"rot": fim[0], "v": fim[1]}, "formato": "moeda", "tol": tol,
         "efeitos": [{"id": i, "rot": r, "v": v, **({"fb": fb} if fb else {}), **({"dado": True} if dado else {})} for i, r, v, fb, dado in efeitos], "ok": ok}
    if titulo:
        d["titulo"] = titulo
    return d


R25, R26 = P("Receita 2025", "Revenue 2025"), P("Receita 2026", "Revenue 2026")
E_VOL, E_PRECO, E_MIX = P("Efeito volume", "Volume effect"), P("Efeito preço", "Price effect"), P("Efeito mix", "Mix effect")

l_volume = {
    "id": "efeito-volume", "mundo": "08", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Efeito volume", "Volume effect"),
    "seo": {"slug": "efeito-volume-analise-de-receita",
            "titulo": P("Efeito volume: quanto da receita veio de vender mais (aula grátis)", "Volume effect: how much revenue came from selling more (free lesson)"),
            "descricao": P("A receita subiu: foi porque vendemos mais ou porque cobramos mais? Comece pelo efeito volume, a parte da variação que vem da quantidade, grátis e do zero.",
                           "Revenue went up: was it because we sold more or charged more? Start with the volume effect, the part of the change that comes from quantity, free and from zero.")},
    "cartoes": [
        cartao(P("Toda reunião de resultado faz a mesma pergunta: **por que** a receita mudou? A resposta vem em pedaços, os **fatores**. O primeiro é o **volume**: vendemos mais (ou menos) unidades.",
                 "Every results meeting asks the same question: **why** did revenue change? The answer comes in pieces, the **drivers**. The first is **volume**: we sold more (or fewer) units."),
               titulo=P("Por que mudou?", "Why did it change?"), bancada=dados(T_CAFE1)),
        cartao(P("Efeito volume = **variação de unidades × preço antigo**. Aqui o preço não mudou (R$ 5), então toda a variação é volume: 200 unidades a mais × R$ 5 = R$ 1.000.",
                 "Volume effect = **change in units × old price**. Here the price didn't change ($5), so all the change is volume: 200 more units × $5 = $1,000."),
               titulo=P("Unidades a mais, preço de antes", "Extra units, old price"),
               termo=(P("Efeito volume", "Volume effect"), P("Parte da variação da receita que vem da quantidade: (unidades novas − antigas) × preço antigo.", "The part of the revenue change that comes from quantity: (new − old units) × old price.")),
               formula=P("Efeito volume = (Unid. 2026 − Unid. 2025) × Preço 2025", "Volume effect = (Units 2026 − Units 2025) × Price 2025")),
    ],
    "exercicios": [
        num(P("Qual o **efeito volume** do café (1.000 → 1.200 unidades, preço R$ 5 nos dois anos)?", "What's coffee's **volume effect** (1,000 → 1,200 units, price $5 both years)?"), 1000,
            pistas(("Variação de unidades × preço antigo.", "Change in units × old price."), ("1.200 − 1.000 = 200.", "1,200 − 1,000 = 200."), ("Demonstração: 200 × 5 = **1.000**.", "Walkthrough: 200 × 5 = **1,000**.")),
            P("R$ 1.000 vieram de vender mais.", "$1,000 came from selling more."), erros=[erro(200, "200 são as unidades a mais. Multiplique pelo preço.", "200 is the extra units. Multiply by the price.")], unidade=P("R$", "$"), bancada=dados(T_CAFE1)),
        banc(P("Monte a ponte da receita do café: de 2025 a 2026.", "Build the coffee revenue bridge: from 2025 to 2026."),
             ponte((R25, 5000), (R26, 6000), [("vol", E_VOL, 1000, P("Volume = 200 unidades × R$ 5.", "Volume = 200 units × $5."), False), ("preco", E_PRECO, 0, None, True)],
                   P("5.000 + 1.000 de volume + 0 de preço = 6.000. A ponte fecha.", "5,000 + 1,000 of volume + 0 of price = 6,000. The bridge closes."), titulo=P("Ponte da receita do café", "Coffee revenue bridge")),
             pistas(("O preço não mudou: o efeito preço é zero (já preenchido).", "The price didn't change: the price effect is zero (already filled in)."), ("Quanto falta para ir de 5.000 a 6.000?", "How much is needed to go from 5,000 to 6,000?"),
                    ("Demonstração: efeito volume = **1.000**.", "Walkthrough: volume effect = **1,000**.")),
             P("Toda a variação veio do volume.", "All the change came from volume.")),
        esc(P("Por que o efeito volume usa o preço **antigo**?", "Why does the volume effect use the **old** price?"), [
            op("Para separar: o volume mede só a mudança de quantidade; a mudança de preço fica para o efeito preço", "To separate: volume measures only the change in quantity; the price change goes to the price effect", True,
               "Cada efeito mexe em uma coisa de cada vez.", "Each effect changes one thing at a time."),
            op("Porque o preço antigo é sempre o maior dos dois, e assim o efeito volume não fica menor do que realmente foi", "Because the old price is always the higher of the two, and that way the volume effect doesn't look smaller than it was", False, "Nem sempre; o motivo é separar os efeitos.", "Not always; the reason is to separate the effects."),
            op("Por costume, tanto faz", "Out of habit, it doesn't matter", False, "Se usar o preço novo nos dois efeitos, uma parte é contada duas vezes.", "If you use the new price in both effects, part of it gets counted twice.")],
            pistas(("O que muda num efeito, e o que fica parado?", "What changes in an effect, and what stays still?"), ("Volume: mexe a quantidade, segura o preço.", "Volume: move the quantity, hold the price."),
                   ("Demonstração: volume = Δunidades × **preço antigo**; o preço novo entra só no efeito preço.", "Walkthrough: volume = Δunits × **old price**; the new price only enters the price effect.")),
            P("Um fator por vez: é isso que deixa a ponte fechar sem contar nada em dobro.", "One driver at a time: that's what lets the bridge close without double counting.")),
    ],
    "diario": P("**Efeito volume** = (unidades novas − antigas) × **preço antigo**.", "**Volume effect** = (new − old units) × **old price**."),
}

l_preco = {
    "id": "efeito-preco", "mundo": "08", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Efeito preço", "Price effect"),
    "seo": {"slug": "efeito-preco-volume-receita",
            "titulo": P("Efeito preço e efeito volume juntos: a ponte que fecha (aula grátis)", "Price and volume effects together: the bridge that closes (free lesson)"),
            "descricao": P("Vendemos mais e cobramos mais: quanto veio de cada um? Calcule o efeito preço sobre o volume novo e feche a ponte de receita, grátis e do zero.",
                           "We sold more and charged more: how much came from each? Calculate the price effect on the new volume and close the revenue bridge, free and from zero.")},
    "cartoes": [
        cartao(P("Em 2026 o café vendeu 1.200 unidades **e** subiu o preço para R$ 5,50. A receita foi de 5.000 para 6.600. O efeito volume continua 1.000. O resto veio do **preço**.",
                 "In 2026 the café sold 1,200 units **and** raised the price to $5.50. Revenue went from 5,000 to 6,600. The volume effect is still 1,000. The rest came from **price**."),
               titulo=P("Mais e mais caro", "More, and pricier"), bancada=dados(T_CAFE2)),
        cartao(P("Efeito preço = **variação do preço × unidades novas**: R$ 0,50 × 1.200 = R$ 600. Volume (com preço antigo) + preço (com volume novo) = 1.000 + 600 = 1.600, exatamente a variação.",
                 "Price effect = **change in price × new units**: $0.50 × 1,200 = $600. Volume (at old price) + price (at new volume) = 1,000 + 600 = 1,600, exactly the change."),
               titulo=P("Preço sobre o volume novo", "Price on the new volume"),
               termo=(P("Efeito preço", "Price effect"), P("Parte da variação que vem do preço: (preço novo − antigo) × unidades novas.", "The part of the change that comes from price: (new − old price) × new units.")),
               formula=P("Efeito preço = (Preço 2026 − Preço 2025) × Unid. 2026", "Price effect = (Price 2026 − Price 2025) × Units 2026")),
    ],
    "exercicios": [
        num(P("Qual o **efeito preço** (R$ 5 → R$ 5,50, com 1.200 unidades em 2026)?", "What's the **price effect** ($5 → $5.50, with 1,200 units in 2026)?"), 600,
            pistas(("Variação do preço × unidades novas.", "Change in price × new units."), ("5,50 − 5 = 0,50.", "5.50 − 5 = 0.50."), ("Demonstração: 0,50 × 1.200 = **600**.", "Walkthrough: 0.50 × 1,200 = **600**.")),
            P("R$ 600 vieram do preço.", "$600 came from price."), erros=[erro(500, "Você usou as unidades antigas (1.000). O efeito preço usa as novas.", "You used the old units (1,000). The price effect uses the new ones.")], unidade=P("R$", "$"), bancada=dados(T_CAFE2)),
        banc(P("Feche a ponte do café com os dois efeitos.", "Close the coffee bridge with both effects."),
             ponte((R25, 5000), (R26, 6600), [("vol", E_VOL, 1000, P("Volume = 200 × R$ 5 (preço antigo).", "Volume = 200 × $5 (old price)."), False), ("preco", E_PRECO, 600, P("Preço = R$ 0,50 × 1.200 (unidades novas).", "Price = $0.50 × 1,200 (new units)."), False)],
                   P("5.000 + 1.000 + 600 = 6.600.", "5,000 + 1,000 + 600 = 6,600."), titulo=P("Ponte da receita do café", "Coffee revenue bridge")),
             pistas(("Calcule cada efeito separadamente.", "Calculate each effect separately."), ("Volume com preço antigo, preço com volume novo.", "Volume at old price, price at new volume."),
                    ("Demonstração: volume **1.000**, preço **600**.", "Walkthrough: volume **1,000**, price **600**.")),
             P("A ponte fecha: 1.000 + 600 = 1.600 de variação.", "The bridge closes: 1,000 + 600 = 1,600 of change."),
             previsao=prev(P("Qual efeito vai ser maior?", "Which effect will be bigger?"), [P("Volume", "Volume"), P("Preço", "Price"), P("Iguais", "Equal")], 0,
                           P("Vender 20% a mais pesou mais que cobrar 10% a mais.", "Selling 20% more weighed more than charging 10% more."))),
        esc(P("A diretora pergunta: “o crescimento foi saudável?”. Com a ponte, o que você responde?", "The director asks: “was the growth healthy?”. With the bridge, what do you answer?"), [
            op("A maior parte (1.000 de 1.600) veio de vender mais; o aumento de preço somou 600 sem derrubar as vendas", "Most of it (1,000 of 1,600) came from selling more; the price rise added 600 without hurting sales", True,
               "A ponte transforma “subiu 32%” numa explicação.", "The bridge turns “up 32%” into an explanation."),
            op("Subiu 32%, então foi saudável", "It rose 32%, so it was healthy", False, "O número sozinho não diz de onde veio.", "The number alone doesn't say where it came from."),
            op("Foi só aumento de preço: a loja cobrou mais pelos mesmos produtos e vendeu a mesma quantidade de antes", "It was only a price rise: the store charged more for the same products and sold the same quantity as before", False, "O preço explica 600 de 1.600.", "Price explains 600 of 1,600.")],
            pistas(("Qual efeito pesou mais?", "Which effect weighed more?"), ("Volume 1.000, preço 600.", "Volume 1,000, price 600."),
                   ("Demonstração: **volume puxou**, preço ajudou: crescimento com mais unidades vendidas, não só mais caro.", "Walkthrough: **volume drove it**, price helped: growth with more units sold, not just pricier.")),
            P("Decompor é explicar.", "Decomposing is explaining."), quem=Q_OTAVIO),
    ],
    "diario": P("**Efeito preço** = (preço novo − antigo) × **unidades novas**. Volume + preço = variação total.", "**Price effect** = (new − old price) × **new units**. Volume + price = total change."),
}

l_mix = {
    "id": "efeito-mix", "mundo": "08", "tipo": "licao", "minutos": 6, "quem": Q_OWL,
    "titulo": P("Efeito mix", "Mix effect"),
    "seo": {"slug": "efeito-mix-preco-volume-mix",
            "titulo": P("Efeito mix: por que a receita cai mesmo vendendo o mesmo tanto (aula grátis)", "Mix effect: why revenue falls even when selling the same amount (free lesson)"),
            "descricao": P("Mesmo número de unidades, preço até maior, e a receita caiu: é o efeito mix. Aprenda a análise preço-volume-mix com um caso de verdade, grátis e do zero.",
                           "Same number of units, even a higher price, and revenue fell: that's the mix effect. Learn price-volume-mix analysis with a real case, free and from zero.")},
    "cartoes": [
        cartao(P("Agora o Café Órion vende **dois** produtos. Em 2026 vendeu as mesmas **1.500 unidades** de 2025, o café até ficou mais caro… e a receita **caiu** de 11.000 para 10.850. Mistério?",
                 "Now Café Órion sells **two** products. In 2026 it sold the same **1,500 units** as 2025, coffee even got pricier… and revenue **fell** from 11,000 to 10,850. A mystery?"),
               titulo=P("O mistério do bolo", "The cake mystery"), bancada=dados(T_MIX)),
        cartao(P("O segredo é o **mix**: a proporção mudou. Vendeu **mais café** (barato, R$ 5) e **menos bolo** (caro, R$ 12). Com o mesmo total de unidades, trocar bolo por café derruba a receita. Efeito mix = Σ (unidades reais − unidades com o mix antigo) × preço antigo.",
                 "The secret is the **mix**: the proportions changed. It sold **more coffee** (cheap, $5) and **less cake** (pricey, $12). With the same total units, swapping cake for coffee pulls revenue down. Mix effect = Σ (actual units − units at the old mix) × old price."),
               titulo=P("A proporção mudou", "The proportions changed"),
               termo=(P("Efeito mix", "Mix effect"), P("Parte da variação que vem da mudança na proporção entre produtos (mais do barato, menos do caro, ou o contrário).", "The part of the change that comes from a shift in proportions between products (more of the cheap one, less of the pricey one, or the reverse).")),
               formula=P("Mix = Σ (Unid. reais − Total 2026 × participação 2025) × Preço 2025", "Mix = Σ (actual units − 2026 total × 2025 share) × 2025 price")),
        cartao(P("Então “vendemos o mesmo tanto” pode esconder uma troca de produto caro por barato?", "So “we sold the same amount” can hide a swap from a pricey product to a cheap one?"), quem=Q_LIA),
    ],
    "exercicios": [
        num(P("Qual era o **preço médio por unidade** em 2025? (Receita 11.000 ÷ 1.500 unidades.) Duas casas decimais.", "What was the **average price per unit** in 2025? (Revenue 11,000 ÷ 1,500 units.) Two decimal places."), 7.33,
            pistas(("Receita total ÷ unidades totais.", "Total revenue ÷ total units."), ("Lembra do KPI inflado? Média ponderada.", "Remember the inflated KPI? Weighted average."), ("Demonstração: 11.000 ÷ 1.500 = **7,33**.", "Walkthrough: 11,000 ÷ 1,500 = **7.33**.")),
            P("R$ 7,33 por unidade em 2025. Em 2026: 10.850 ÷ 1.500 = 7,23. O preço médio caiu mesmo com o café mais caro: mix.", "$7.33 per unit in 2025. In 2026: 10,850 ÷ 1,500 = 7.23. The average price fell even with pricier coffee: mix."),
            erros=[erro(8.5, "Isso é a média simples de 5 e 12. Use a ponderada: receita ÷ unidades.", "That's the simple average of 5 and 12. Use the weighted one: revenue ÷ units.")], tol=0.01, unidade=P("R$", "$"), bancada=dados(T_MIX)),
        num(P("Com o mix de 2025 (2/3 café, 1/3 bolo), as 1.500 unidades de 2026 seriam 1.000 cafés e 500 bolos. Mas foram **1.100 e 400**. Qual o **efeito mix**? (+100 cafés × R$ 5, −100 bolos × R$ 12)", "At the 2025 mix (2/3 coffee, 1/3 cake), 2026's 1,500 units would be 1,000 coffees and 500 cakes. But they were **1,100 and 400**. What's the **mix effect**? (+100 coffees × $5, −100 cakes × $12)"), -700,
            pistas(("Some os dois produtos: (+100 × 5) + (−100 × 12).", "Add both products: (+100 × 5) + (−100 × 12)."), ("500 − 1.200.", "500 − 1,200."), ("Demonstração: **−700**.", "Walkthrough: **−700**.")),
            P("−R$ 700: a troca de bolo por café custou caro.", "−$700: swapping cake for coffee cost a lot."), erros=[erro(700, "O sinal importa: o mix derrubou a receita, então é negativo.", "The sign matters: the mix pulled revenue down, so it's negative.")],
            unidade=P("R$", "$"), bancada=dados(T_MIX)),
        esc(P("Volume = 0 (mesmas 1.500 unidades), preço = +550 (café +R$ 0,50 × 1.100) e mix = −700. A ponte fecha?", "Volume = 0 (same 1,500 units), price = +550 (coffee +$0.50 × 1,100) and mix = −700. Does the bridge close?"), [
            op("Sim: 11.000 + 0 + 550 − 700 = 10.850", "Yes: 11,000 + 0 + 550 − 700 = 10,850", True, "Os três efeitos explicam toda a variação de −150.", "The three effects explain the whole −150 change."),
            op("Não: falta somar o efeito do bolo, que também mudou", "No: the cake's effect, which also changed, is missing", False, "O bolo já está no mix (e o preço dele não mudou).", "Cake is already in the mix (and its price didn't change)."),
            op("Não dá para saber sem o lucro", "Can't tell without profit", False, "A ponte é de receita; não precisa do lucro.", "The bridge is for revenue; it doesn't need profit.")],
            pistas(("Some início + efeitos.", "Add start + effects."), ("11.000 + 550 = 11.550; − 700 = ?", "11,000 + 550 = 11,550; − 700 = ?"), ("Demonstração: **10.850**, a receita de 2026. Fecha.", "Walkthrough: **10,850**, 2026 revenue. It closes.")),
            P("Volume, preço e mix: a variação inteira, sem sobra.", "Volume, price and mix: the whole change, nothing left over.")),
    ],
    "diario": P("**Efeito mix** = troca de proporção entre produtos. Mesmo volume pode esconder troca de caro por barato.", "**Mix effect** = a shift in proportions between products. The same volume can hide a swap from pricey to cheap."),
}

l_ponte = {
    "id": "a-ponte-de-variacao", "mundo": "08", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("A ponte de variação (waterfall)", "The variance bridge (waterfall)"),
    "seo": {"slug": "grafico-cascata-waterfall-ponte-de-variacao",
            "titulo": P("Gráfico de cascata (waterfall): a ponte de variação da receita (aula grátis)", "Waterfall chart: the revenue variance bridge (free lesson)"),
            "descricao": P("Do resultado do ano passado ao deste ano, degrau por degrau: volume, preço e mix. Monte a ponte de variação num gráfico de cascata, grátis e do zero.",
                           "From last year's result to this year's, step by step: volume, price and mix. Build the variance bridge as a waterfall chart, free and from zero.")},
    "cartoes": [
        cartao(P("O jeito de mostrar os fatores numa reunião é a **ponte de variação**, o gráfico de **cascata**: começa na receita do ano passado, cada efeito é um degrau que sobe ou desce, e termina na receita deste ano.",
                 "The way to show drivers in a meeting is the **variance bridge**, the **waterfall** chart: it starts at last year's revenue, each effect is a step up or down, and it ends at this year's revenue."),
               titulo=P("Degrau por degrau", "Step by step"),
               bancada={"tipo": "grafico", "forma": "cascata", "formato": "moeda", "eixoZero": False, "titulo": P("Ponte da receita: 2025 → 2026", "Revenue bridge: 2025 → 2026"),
                        "passos": [{"rot": R25, "v": 11000, "total": True}, {"rot": E_VOL, "v": 0}, {"rot": E_PRECO, "v": 550}, {"rot": E_MIX, "v": -700}, {"rot": R26, "v": 10850, "total": True}]},
               termo=(P("Ponte de variação", "Variance bridge"), P("Gráfico de cascata que vai do valor antigo ao novo, um degrau por efeito. Precisa fechar.", "A waterfall chart going from the old value to the new one, one step per effect. It must close."))),
        cartao(P("A regra de ouro: a ponte **precisa fechar**. Início + todos os degraus = fim. Se sobra um pedaço, alguma coisa não foi explicada (e eu desconfio).",
                 "The golden rule: the bridge **must close**. Start + every step = end. If a piece is left over, something wasn't explained (and I get suspicious)."),
               titulo=P("Fechou?", "Does it close?"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Monte a ponte completa do Café Órion (dois produtos).", "Build Café Órion's complete bridge (two products)."),
             ponte((R25, 11000), (R26, 10850), [("vol", E_VOL, 0, P("As unidades totais não mudaram (1.500 nos dois anos).", "Total units didn't change (1,500 both years)."), False),
                                               ("preco", E_PRECO, 550, P("Só o café mudou de preço: +R$ 0,50 × 1.100.", "Only coffee changed price: +$0.50 × 1,100."), False),
                                               ("mix", E_MIX, -700, P("+100 cafés × 5 − 100 bolos × 12.", "+100 coffees × 5 − 100 cakes × 12."), False)],
                   P("11.000 + 0 + 550 − 700 = 10.850. A ponte fecha.", "11,000 + 0 + 550 − 700 = 10,850. The bridge closes."), titulo=P("Ponte da receita do Café Órion", "Café Órion revenue bridge")),
             pistas(("Volume: as unidades totais mudaram?", "Volume: did total units change?"), ("Preço: só o café, sobre as 1.100 unidades novas. Mix: a troca de bolo por café.", "Price: only coffee, on the 1,100 new units. Mix: the cake-to-coffee swap."),
                    ("Demonstração: volume **0**, preço **550**, mix **−700**.", "Walkthrough: volume **0**, price **550**, mix **−700**.")),
             P("Três degraus explicam os −150.", "Three steps explain the −150.")),
        banc(P("Coloque a ponte na ordem de leitura.", "Put the bridge in reading order."),
             ordenar([R25, E_VOL, E_PRECO, E_MIX, R26], [4, 2, 0, 3, 1]),
             pistas(("A ponte começa onde?", "Where does the bridge start?"), ("Começa no ano passado e termina neste ano; os efeitos ficam no meio.", "It starts last year and ends this year; the effects go in between."),
                    ("Demonstração: **Receita 2025 → volume → preço → mix → Receita 2026**.", "Walkthrough: **Revenue 2025 → volume → price → mix → Revenue 2026**.")),
             P("Do antigo para o novo, um efeito por degrau.", "From old to new, one effect per step.")),
        esc(P("Qual frase resume a ponte para a diretoria?", "Which sentence summarises the bridge for the board?"), [
            op("A receita caiu R$ 150 porque trocamos bolo por café (−700); o aumento do café (+550) quase compensou", "Revenue fell $150 because we swapped cake for coffee (−700); the coffee price rise (+550) almost made up for it", True,
               "Causa principal, efeito que compensou e o saldo.", "Main cause, the offsetting effect and the net result."),
            op("A receita caiu 1,4%", "Revenue fell 1.4%", False, "Diz o quê, não o porquê.", "It says what, not why."),
            op("O café está caro demais", "Coffee is too expensive", False, "O preço do café ajudou a receita; o problema foi o bolo.", "Coffee's price helped revenue; the problem was cake.")],
            pistas(("Qual degrau é o maior?", "Which step is the biggest?"), ("Diga a causa e o saldo.", "State the cause and the net result."),
                   ("Demonstração: **mix −700** é a causa; **preço +550** compensou em parte.", "Walkthrough: **mix −700** is the cause; **price +550** partly made up for it.")),
            P("A ponte vira uma recomendação: olhar por que o bolo vendeu menos.", "The bridge becomes a recommendation: look at why cake sold less.")),
    ],
    "diario": P("**Ponte de variação**: antigo → volume → preço → mix → novo. Precisa fechar.", "**Variance bridge**: old → volume → price → mix → new. It must close."),
}

T_ORBITA = tabela(P("Livraria Órbita", "Órbita Bookshop"),
                  [col("prod", "Produto", "Product"), col("u25", "Unid. 2025", "Units 2025", "num"), col("p25", "Preço 2025", "Price 2025", "moeda"), col("u26", "Unid. 2026", "Units 2026", "num"), col("p26", "Preço 2026", "Price 2026", "moeda")],
                  [[P("Livros", "Books"), 800, 40, 900, 38], [P("Cadernos", "Notebooks"), 400, 10, 600, 10]])
d_drivers = {
    "id": "desafio-variacao-livraria", "mundo": "08", "tipo": "desafio", "minutos": 8, "quem": Q_OWL,
    "titulo": P("Desafio: a variação da Livraria Órbita", "Challenge: Órbita Bookshop's variance"),
    "exercicios": [
        num(P("A Livraria Órbita foi de **36.000** (2025) para quanto em 2026? (Livros 900 × R$ 38; cadernos 600 × R$ 10)", "Órbita Bookshop went from **36,000** (2025) to how much in 2026? (Books 900 × $38; notebooks 600 × $10)"), 40200,
            pistas(("Receita de cada produto = unidades × preço.", "Each product's revenue = units × price."), ("900 × 38 = 34.200.", "900 × 38 = 34,200."), ("Demonstração: 34.200 + 6.000 = **40.200**.", "Walkthrough: 34,200 + 6,000 = **40,200**.")),
            P("+R$ 4.200. Agora: de onde veio?", "+$4,200. Now: where did it come from?"), unidade=P("R$", "$"), bancada=dados(T_ORBITA)),
        banc(P("Monte a ponte da livraria. Dados: preço médio de 2025 = R$ 30; participação 2025 = 2/3 livros, 1/3 cadernos.", "Build the bookshop's bridge. Data: 2025 average price = $30; 2025 share = 2/3 books, 1/3 notebooks."),
             ponte((R25, 36000), (R26, 40200), [("vol", E_VOL, 9000, P("Volume = (1.500 − 1.200) unidades × preço médio de 2025 (R$ 30).", "Volume = (1,500 − 1,200) units × 2025 average price ($30)."), False),
                                               ("preco", E_PRECO, -1800, P("Preço = (38 − 40) × 900 livros; cadernos não mudaram.", "Price = (38 − 40) × 900 books; notebooks didn't change."), False),
                                               ("mix", E_MIX, -3000, P("Com o mix antigo, 1.500 seriam 1.000 livros e 500 cadernos. Foram 900 e 600: −100 × 40 + 100 × 10.", "At the old mix, 1,500 would be 1,000 books and 500 notebooks. They were 900 and 600: −100 × 40 + 100 × 10."), False)],
                   P("36.000 + 9.000 − 1.800 − 3.000 = 40.200. Cresceu em volume, mas perdeu em preço e mix.", "36,000 + 9,000 − 1,800 − 3,000 = 40,200. It grew in volume, but lost on price and mix."), titulo=P("Ponte da Livraria Órbita", "Órbita Bookshop bridge")),
             pistas(("Volume usa o preço médio antigo sobre as unidades totais.", "Volume uses the old average price on total units."), ("Preço: só os livros mudaram. Mix: compare 1.000/500 com 900/600.", "Price: only books changed. Mix: compare 1,000/500 with 900/600."),
                    ("Demonstração: volume **9.000**, preço **−1.800**, mix **−3.000**.", "Walkthrough: volume **9,000**, price **−1,800**, mix **−3,000**.")),
             P("Três efeitos, um deles grande e dois contra.", "Three effects, one big and two against.")),
        esc(P("Qual é a manchete honesta para a livraria?", "What's the honest headline for the bookshop?"), [
            op("Receita +R$ 4.200 puxada por volume (+9.000), mas o desconto nos livros (−1.800) e a troca por cadernos (−3.000) comeram mais da metade", "Revenue +$4,200 driven by volume (+9,000), but the book discount (−1,800) and the shift to notebooks (−3,000) ate more than half of it", True,
               "Causa, contrapesos e tamanho de cada um.", "Cause, counterweights and the size of each."),
            op("Receita cresceu 11,7%, tudo ótimo", "Revenue grew 11.7%, all great", False, "Esconde que preço e mix trabalharam contra.", "It hides that price and mix worked against it."),
            op("O desconto nos livros foi o maior problema", "The book discount was the biggest problem", False, "O mix (−3.000) pesou mais que o preço (−1.800).", "Mix (−3,000) weighed more than price (−1,800).")],
            pistas(("Qual degrau é maior, e quais vão contra?", "Which step is biggest, and which go against?"), ("Compare −1.800 e −3.000.", "Compare −1,800 and −3,000."),
                   ("Demonstração: **volume puxou**, **mix e preço frearam**, nessa ordem.", "Walkthrough: **volume drove it**, **mix and price held it back**, in that order.")),
            P("Mundo 08 completo: você explica qualquer variação de receita.", "World 08 complete: you can explain any revenue change."), quem=Q_OTAVIO),
    ],
    "diario": P("Variação explicada: **volume** (preço médio antigo), **preço** (volume novo) e **mix** (proporção), fechando a ponte.", "Change explained: **volume** (old average price), **price** (new volume) and **mix** (proportions), closing the bridge."),
}

ABERTURAS_05_08 = {
    "05": P("O Café Órion quer comparar meses e anos. Aqui moram o calendário, o acumulado no ano, o mês contra mês e o ano contra ano, e a armadilha do mês pela metade.",
            "Café Órion wants to compare months and years. Here live the calendar, year to date, month over month and year over year, and the half-finished-month trap."),
    "06": P("Hora de desenhar o painel: o gráfico certo para cada pergunta, a pirâmide invertida, eixos honestos e um painel que todo mundo consegue ler.",
            "Time to draw the dashboard: the right chart for each question, the inverted pyramid, honest axes and a dashboard everyone can read."),
    "07": P("O laboratório DAX do observatório: contexto de linha, CALCULATE, ALL e os iteradores. Você testa fórmulas e vê a matriz mudar na hora.",
            "The observatory's DAX lab: row context, CALCULATE, ALL and iterators. You test formulas and watch the matrix change on the spot."),
    "08": P("A receita mudou. Por quê? Volume, preço e mix, degrau por degrau, até a ponte de variação fechar.",
            "Revenue changed. Why? Volume, price and mix, step by step, until the variance bridge closes."),
}
LICOES_05_08 = {"05": [l_calendario, l_ytd, l_mom_yoy, l_equivalentes], "06": [l_grafico, l_hierarquia, l_eixos, l_acessivel],
                "07": [l_contexto_linha, l_calculate, l_all, l_iteradores], "08": [l_volume, l_preco, l_mix, l_ponte]}
DESAFIOS_05_08 = {"05": d_time, "06": d_dashboard, "07": d_dax, "08": d_drivers}

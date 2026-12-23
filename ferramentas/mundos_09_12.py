"""Owl.bi · mundos 09 a 12 (Previsão, História, Governança e Inteligência) e o projeto final do GDD.

Didática (pesquisa de dezembro de 2026):
- previsão: começar por linhas de base ingênuas (repetir o último, média móvel, mesmo mês do ano anterior) e só aceitar um
  método que erre menos que elas; medir o erro com o MAPE; apresentar cenários e faixa, nunca um número único sem limite;
- história: mensagem em uma frase (título que conclui), segmentar a variação até achar onde ela se concentra, recomendação
  específica com dono e métrica, síntese executiva em pirâmide (mensagem, evidência, recomendação, riscos);
- governança: dicionário de indicadores (nome, fórmula, grão, filtros, dono, atualização), linhagem da fonte ao painel,
  segurança em nível de linha (cada gerente vê só a sua região) e regras de qualidade (completude, unicidade, validade, atualidade);
- inteligência: caso integrador; o projeto final segue o GDD (painel de performance comercial fictício com dicionário,
  esquema estrela, análise de variação e nota executiva), com a rubrica Compreensão 20 / Aplicação 30 / Transferência 30 /
  Justificativa 20, domínio com 80% e todos os critérios essenciais, refazer permitido e exemplo resolvido sem crédito.
"""
from conteudo_base import *  # noqa: F401,F403
from mundos_05_08 import VIS, VAGAS_PAINEL, KPIS, FIX_REC, ponte, dax, E_VOL, E_PRECO, E_MIX, R25, R26  # noqa: F401

# ===================================================================================================
# MUNDO 09 · FORECAST (PREVISÃO)
# ===================================================================================================
MESES_PT = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
MESES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def pontos(ano, valores, mes0=1):
    return [{"rot": P(f"{MESES_PT[(mes0 - 1 + i) % 12]}/{(ano + (mes0 - 1 + i) // 12) % 100:02d}", f"{MESES_EN[(mes0 - 1 + i) % 12]} {(ano + (mes0 - 1 + i) // 12) % 100:02d}"), "v": v}
            for i, v in enumerate(valores)]


# Papelaria Cometa: série estável, com um mês fora da curva no fim (dezembro com a loja fechada por reforma)
COMETA_H = pontos(2025, [48, 52, 47, 53, 50, 49, 55, 46, 51, 50, 54, 40])
COMETA_R = pontos(2026, [51, 49, 52])
# Sorveteria Polar: forte sazonalidade (verão no começo do ano), crescendo 10% ao ano
POLAR_24 = [120, 110, 90, 70, 50, 40, 38, 45, 60, 80, 100, 130]
POLAR_25 = [132, 121, 99, 77, 55, 44, 42, 50, 66, 88, 110, 143]
POLAR_H = pontos(2024, POLAR_24 + POLAR_25)
POLAR_R = pontos(2026, [145, 133, 108])
# Café Órion (do Mundo 05): cresce rápido e quase não tem sazonalidade no primeiro semestre
ORION_H = pontos(2025, [80, 76, 84, 88, 92, 90, 96, 94, 88, 86, 98, 120, 88, 84, 92])
ORION_R = pontos(2026, [96, 100, 104], mes0=4)

FB_METODOS = {
    "ultimo": P("Repetir o último mês aposta que nada muda. Se o último mês foi atípico ou se há sazonalidade, erra muito.", "Repeating the last month bets that nothing changes. If the last month was unusual or there's seasonality, it errs a lot."),
    "media3": P("A média dos três últimos amortece um mês fora da curva, mas atrasa quando a série sobe ou desce com a estação.", "The average of the last three smooths out an odd month, but lags when the series rises or falls with the season."),
    "sazonal": P("O mesmo mês do ano passado acompanha a estação: verão com verão, inverno com inverno.", "The same month last year follows the season: summer with summer, winter with winter."),
}


def prevb(hist, real, metodos, certo, titulo, fb=None):
    return {"tipo": "previsao", "hist": hist, "real": real, "metodos": metodos, "certo": certo, "titulo": titulo, "fb": fb or {k: FB_METODOS[k] for k in metodos}}


l_base = {
    "id": "linha-de-base-ingenua", "mundo": "09", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Linha de base ingênua", "Naive baseline"),
    "seo": {"slug": "previsao-de-vendas-linha-de-base",
            "titulo": P("Previsão de vendas: comece pela linha de base ingênua (aula grátis)", "Sales forecasting: start with a naive baseline (free lesson)"),
            "descricao": P("Antes de qualquer modelo sofisticado, teste o simples: repetir o último mês ou tirar a média. Compare previsões com o que aconteceu, grátis e do zero.",
                           "Before any sophisticated model, test the simple ones: repeat the last month or take the average. Compare forecasts with what happened, free and from zero.")},
    "cartoes": [
        cartao(P("A Papelaria Cometa quer saber quanto vai vender no primeiro trimestre. Antes de qualquer modelo bonito, eu faço uma **linha de base ingênua**: uma previsão tão simples que qualquer método sério precisa ganhar dela.",
                 "Papelaria Cometa wants to know how much it will sell in the first quarter. Before any fancy model, I make a **naive baseline**: a forecast so simple that any serious method has to beat it."),
               titulo=P("O simples primeiro", "Simple first"),
               termo=(P("Linha de base", "Baseline"), P("Previsão simples (repetir o último valor, média, mesmo mês do ano anterior) usada como régua para qualquer método.", "A simple forecast (repeat the last value, average, same month last year) used as the yardstick for any method."))),
        cartao(P("Olha a série: vende uns 50 por mês, mas **dezembro** deu 40, porque a loja fechou uma semana para reforma. Um mês fora da curva pode enganar quem só olha o último ponto.",
                 "Look at the series: it sells about 50 a month, but **December** was 40, because the shop closed for a week for refurbishment. An odd month can fool anyone who only looks at the last point."),
               titulo=P("O dezembro da reforma", "The refurbishment December"),
               bancada={"tipo": "grafico", "forma": "linha", "eixoZero": False, "titulo": P("Vendas mensais da Papelaria Cometa (R$ mil)", "Papelaria Cometa monthly sales ($ thousand)"), "pontos": COMETA_H}),
    ],
    "exercicios": [
        esc(P("Qual é o papel da linha de base ingênua?", "What's the role of the naive baseline?"), [
            op("Ser a régua: um método mais sofisticado só vale se errar menos que ela", "To be the yardstick: a more sophisticated method is only worth it if it errs less", True,
               "Se o modelo caro não ganha do ingênuo, fique com o ingênuo.", "If the expensive model doesn't beat the naive one, keep the naive one."),
            op("Ser a previsão final: por ser simples, ela é sempre mais segura do que os outros métodos", "To be the final forecast: because it is simple, it is always safer than the other methods", False, "Às vezes é; mas o papel dela é servir de comparação.", "Sometimes it is; but its role is to serve as a comparison."),
            op("Nenhum, é só para iniciantes", "None, it's just for beginners", False, "Profissionais começam por ela justamente para não se enganar.", "Professionals start with it precisely so as not to fool themselves.")],
            pistas(("Como saber se um método é bom?", "How do you know a method is good?"), ("Comparando o erro dele com o de alguma coisa simples.", "By comparing its error with something simple's."),
                   ("Demonstração: a linha de base é a **régua**. Método que não erra menos que ela não se paga.", "Walkthrough: the baseline is the **yardstick**. A method that doesn't err less than it doesn't pay off.")),
            P("Toda previsão começa com: “erra menos que o ingênuo?”.", "Every forecast starts with: “does it err less than the naive one?”.")),
        banc(P("Escolha a linha de base para o 1º trimestre de 2026 e compare com o que aconteceu.", "Choose the baseline for Q1 2026 and compare with what happened."),
             prevb(COMETA_H, COMETA_R, ["ultimo", "media3"], "media3", P("Papelaria Cometa: previsão contra o real (R$ mil)", "Papelaria Cometa: forecast vs actual ($ thousand)"),
                   fb={"ultimo": P("Repetir dezembro (40) carrega a semana de reforma para o ano inteiro: erro médio de 21%.", "Repeating December (40) carries the refurbishment week into the whole year: 21% average error."),
                       "media3": P("A média de out, nov e dez (48) dilui o mês fora da curva: erro médio de 5%.", "The average of Oct, Nov and Dec (48) dilutes the odd month: 5% average error.")}),
             pistas(("Qual foi o último mês? Ele é típico?", "What was the last month? Is it typical?"), ("Teste os dois métodos e olhe o erro médio.", "Try both methods and look at the average error."),
                    ("Demonstração: **média dos 3 últimos** (48) erra uns 5%; repetir dezembro (40) erra uns 21%.", "Walkthrough: **average of the last 3** (48) errs about 5%; repeating December (40) errs about 21%.")),
             P("A média amortece o mês atípico.", "The average smooths out the unusual month."),
             previsao=prev(P("Repetir dezembro (40) vai prever…", "Repeating December (40) will forecast…"), [P("abaixo do real", "below actual"), P("acima do real", "above actual"), P("bem perto do real", "very close to actual")], 0,
                           P("Dezembro foi baixo por causa da reforma; janeiro voltou ao normal (51).", "December was low because of the refurbishment; January went back to normal (51)."))),
        num(P("A média dos três últimos meses (out 50, nov 54, dez 40) dá quanto?", "The average of the last three months (Oct 50, Nov 54, Dec 40) is how much?"), 48,
            pistas(("Some e divida por 3.", "Add up and divide by 3."), ("50 + 54 + 40 = 144.", "50 + 54 + 40 = 144."), ("Demonstração: 144 ÷ 3 = **48**.", "Walkthrough: 144 ÷ 3 = **48**.")),
            P("48 por mês: a previsão da média móvel.", "48 a month: the moving-average forecast."), unidade=P("R$ mil", "$ thousand")),
    ],
    "diario": P("**Linha de base ingênua** (último valor, média dos últimos, mesmo mês do ano anterior) é a régua: método bom erra menos que ela.", "A **naive baseline** (last value, average of recent ones, same month last year) is the yardstick: a good method errs less than it."),
}

l_sazonal = {
    "id": "sazonalidade", "mundo": "09", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Sazonalidade", "Seasonality"),
    "seo": {"slug": "sazonalidade-previsao-de-vendas",
            "titulo": P("Sazonalidade na previsão de vendas: o mesmo mês do ano passado (aula grátis)", "Seasonality in sales forecasting: the same month last year (free lesson)"),
            "descricao": P("Sorvete vende no verão. Quando a série tem estação, a melhor linha de base é o mesmo mês do ano anterior. Teste os métodos contra o real, grátis.",
                           "Ice cream sells in summer. When the series has a season, the best baseline is the same month last year. Test the methods against actuals, for free.")},
    "cartoes": [
        cartao(P("A Sorveteria Polar vende muito em janeiro e quase nada em julho, todo ano. Isso é **sazonalidade**. Se eu repetir dezembro para prever março, vou errar feio: março é fim de verão.",
                 "Sorveteria Polar sells a lot in January and almost nothing in July, every year. That's **seasonality**. If I repeat December to forecast March, I'll be way off: March is the end of summer."),
               titulo=P("O verão volta todo ano", "Summer comes back every year"),
               bancada={"tipo": "grafico", "forma": "linha", "titulo": P("Vendas da Sorveteria Polar, 2024 e 2025 (R$ mil)", "Sorveteria Polar sales, 2024 and 2025 ($ thousand)"), "pontos": POLAR_H}),
        cartao(P("A linha de base **sazonal** usa o mesmo mês do ano anterior: janeiro de 2026 ≈ janeiro de 2025. Ela respeita a estação, mas não vê o crescimento (a sorveteria cresce uns 10% ao ano).",
                 "The **seasonal** baseline uses the same month last year: January 2026 ≈ January 2025. It respects the season, but doesn't see growth (the shop grows about 10% a year)."),
               titulo=P("Verão com verão", "Summer with summer"),
               termo=(P("Linha de base sazonal", "Seasonal naive baseline"), P("Prevê cada mês com o valor do mesmo mês do ano anterior.", "Forecasts each month with the value of the same month last year.")))
    ],
    "exercicios": [
        esc(P("Qual sinal mostra que uma série tem sazonalidade?", "Which sign shows that a series has seasonality?"), [
            op("Picos e vales que se repetem na mesma época, ano após ano", "Peaks and troughs that repeat at the same time, year after year", True, "No gráfico, os dois verões têm o mesmo formato.", "In the chart, both summers have the same shape."),
            op("Um único mês muito alto, bem acima de todos os outros do ano", "A single very high month, well above all the others in the year", False, "Um mês só pode ser um acaso; sazonalidade se repete.", "One month alone can be chance; seasonality repeats."),
            op("Uma linha que sobe sempre", "A line that always rises", False, "Isso é tendência, não sazonalidade.", "That's trend, not seasonality.")],
            pistas(("Compare 2024 com 2025 no gráfico.", "Compare 2024 with 2025 in the chart."), ("Os picos caem nos mesmos meses?", "Do the peaks fall in the same months?"),
                   ("Demonstração: picos em dez–jan e vales em jun–jul **nos dois anos**: sazonalidade.", "Walkthrough: peaks in Dec–Jan and troughs in Jun–Jul **in both years**: seasonality.")),
            P("Sazonalidade é padrão que volta no calendário.", "Seasonality is a pattern that comes back on the calendar."),
            bancada={"tipo": "grafico", "forma": "linha", "titulo": P("Sorveteria Polar (R$ mil)", "Sorveteria Polar ($ thousand)"), "pontos": POLAR_H}),
        banc(P("Preveja janeiro a março de 2026 para a Sorveteria Polar. Teste as três linhas de base.", "Forecast January to March 2026 for Sorveteria Polar. Try all three baselines."),
             prevb(POLAR_H, POLAR_R, ["ultimo", "media3", "sazonal"], "sazonal", P("Sorveteria Polar: previsão contra o real (R$ mil)", "Sorveteria Polar: forecast vs actual ($ thousand)")),
             pistas(("Em que época estão jan, fev e mar?", "What season are Jan, Feb and Mar in?"), ("Qual método respeita a estação?", "Which method respects the season?"),
                    ("Demonstração: **mesmo mês do ano passado** erra uns 9%; os outros, uns 14%.", "Walkthrough: **same month last year** errs about 9%; the others, about 14%.")),
             P("Com estação forte, a linha de base sazonal ganha.", "With a strong season, the seasonal baseline wins.")),
        num(P("A linha sazonal previu janeiro de 2026 = 132 (janeiro de 2025). O real foi 145. Qual o erro percentual, sem sinal? Uma casa decimal.", "The seasonal baseline forecast January 2026 = 132 (January 2025). Actual was 145. What's the percentage error, unsigned? One decimal place."), 9.0,
            pistas(("Erro % = |previsto − real| ÷ real.", "Error % = |forecast − actual| ÷ actual."), ("|132 − 145| = 13.", "|132 − 145| = 13."), ("Demonstração: 13 ÷ 145 ≈ **9,0%**.", "Walkthrough: 13 ÷ 145 ≈ **9.0%**.")),
            P("9%: quase todo o erro é o crescimento anual que a linha sazonal não vê.", "9%: almost all the error is the annual growth the seasonal baseline doesn't see."),
            erros=[erro(9.8, "Você dividiu pelo previsto (132). O erro percentual divide pelo real.", "You divided by the forecast (132). Percentage error divides by actual.")], tol=0.1, unidade="%"),
    ],
    "diario": P("Com **sazonalidade**, a linha de base certa é o mesmo mês do ano anterior. Ela não vê crescimento.", "With **seasonality**, the right baseline is the same month last year. It doesn't see growth."),
}

BASE_POLAR = [145.2, 133.1, 108.9]
l_cenarios = {
    "id": "cenarios", "mundo": "09", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Cenários otimista e pessimista", "Optimistic and pessimistic scenarios"),
    "seo": {"slug": "cenarios-otimista-pessimista-previsao",
            "titulo": P("Cenários otimista, base e pessimista numa previsão (aula grátis)", "Optimistic, base and pessimistic scenarios in a forecast (free lesson)"),
            "descricao": P("Uma previsão honesta vem com faixa: cenário base, otimista e pessimista, cada um com a sua premissa. Monte os três, grátis e do zero.",
                           "An honest forecast comes with a range: base, optimistic and pessimistic scenarios, each with its own assumption. Build all three, free and from zero.")},
    "cartoes": [
        cartao(P("Ninguém sabe o futuro. Por isso eu não entrego **um** número: entrego **cenários**. O **base** usa a premissa mais provável (a sorveteria cresce 10%, como no último ano). O **otimista** e o **pessimista** mudam a premissa (15% e 0%).",
                 "Nobody knows the future. That's why I don't deliver **one** number: I deliver **scenarios**. The **base** uses the most likely assumption (the shop grows 10%, like last year). The **optimistic** and **pessimistic** change the assumption (15% and 0%)."),
               titulo=P("Três futuros", "Three futures"),
               termo=(P("Cenário", "Scenario"), P("Previsão feita com uma premissa explícita. Base = a mais provável; otimista e pessimista = os limites razoáveis.", "A forecast made with an explicit assumption. Base = the most likely; optimistic and pessimistic = the reasonable limits.")),
               formula=P("Cenário = mesmo mês do ano anterior × (1 + crescimento)", "Scenario = same month last year × (1 + growth)")),
        cartao(P("No gráfico, a faixa entre o pessimista e o otimista mostra a **incerteza**. Quanto mais longe no futuro, mais larga ela deveria ser.",
                 "In the chart, the band between pessimistic and optimistic shows the **uncertainty**. The further into the future, the wider it should be."),
               titulo=P("A faixa", "The band"),
               bancada={"tipo": "grafico", "forma": "linha", "titulo": P("Sorveteria Polar: 2025 e cenários para jan–mar/26 (R$ mil)", "Sorveteria Polar: 2025 and scenarios for Jan–Mar 26 ($ thousand)"),
                        "pontos": pontos(2025, POLAR_25), "prev": [{"rot": r["rot"], "v": v} for r, v in zip(POLAR_R, BASE_POLAR)],
                        "banda": [[132, 151.8], [121, 139.2], [99, 113.9]]}),
    ],
    "exercicios": [
        num(P("Cenário **base** de janeiro de 2026: janeiro de 2025 (132) com crescimento de 10%. Quanto dá?", "**Base** scenario for January 2026: January 2025 (132) with 10% growth. How much?"), 145.2,
            pistas(("132 × (1 + 0,10).", "132 × (1 + 0.10)."), ("132 × 1,1.", "132 × 1.1."), ("Demonstração: **145,2**.", "Walkthrough: **145.2**.")),
            P("145,2: e o real foi 145. A premissa de 10% acertou em cheio.", "145.2: and actual was 145. The 10% assumption hit the mark."), tol=0.05, unidade=P("R$ mil", "$ thousand")),
        num(P("E o cenário **otimista** (crescimento de 15%) para janeiro? Uma casa decimal.", "And the **optimistic** scenario (15% growth) for January? One decimal place."), 151.8,
            pistas(("132 × 1,15.", "132 × 1.15."), ("132 × 0,15 = 19,8.", "132 × 0.15 = 19.8."), ("Demonstração: 132 + 19,8 = **151,8**.", "Walkthrough: 132 + 19.8 = **151.8**.")),
            P("Faixa de janeiro: 132 (pessimista) a 151,8 (otimista).", "January range: 132 (pessimistic) to 151.8 (optimistic)."), tol=0.05, unidade=P("R$ mil", "$ thousand")),
        banc(P("Separe o que é **premissa** (o que a gente supõe) e o que é **resultado** (o que sai da conta).", "Sort what's an **assumption** (what we suppose) and what's a **result** (what comes out of the maths)."),
             classificar([
                 (P("A sorveteria cresce 10% ao ano", "The shop grows 10% a year"), "premissa", None),
                 (P("Janeiro de 2026 = 145,2 mil", "January 2026 = 145.2 thousand"), "resultado", P("É a conta feita a partir da premissa.", "It's the maths done from the assumption.")),
                 (P("O verão de 2026 será parecido com o de 2025", "Summer 2026 will be similar to 2025's"), "premissa", P("Supor que a estação se repete também é premissa.", "Assuming the season repeats is also an assumption.")),
                 (P("Faixa de 132 a 151,8 mil em janeiro", "Range of 132 to 151.8 thousand in January"), "resultado", None),
             ], [("premissa", P("Premissa", "Assumption")), ("resultado", P("Resultado", "Result"))]),
             pistas(("Premissa é o que você supõe antes de calcular.", "An assumption is what you suppose before calculating."), ("Resultado é o número que sai.", "A result is the number that comes out."),
                    ("Demonstração: **premissas** = crescer 10%, verão parecido. **Resultados** = 145,2 e a faixa.", "Walkthrough: **assumptions** = grow 10%, similar summer. **Results** = 145.2 and the range.")),
             P("Cenário bom deixa a premissa à vista: quem discorda dela sabe o que mudar.", "A good scenario keeps the assumption visible: anyone who disagrees knows what to change.")),
    ],
    "diario": P("**Cenários** = base, otimista e pessimista, cada um com a **premissa** à vista. A faixa mostra a incerteza.", "**Scenarios** = base, optimistic and pessimistic, each with its **assumption** visible. The range shows the uncertainty."),
}

l_erro = {
    "id": "medir-o-erro", "mundo": "09", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Medir o erro da previsão", "Measuring forecast error"),
    "seo": {"slug": "mape-erro-de-previsao",
            "titulo": P("MAPE: como medir o erro de uma previsão (aula grátis)", "MAPE: how to measure forecast error (free lesson)"),
            "descricao": P("Erro percentual absoluto médio (MAPE) explicado com números de verdade: calcule, compare métodos e apresente a previsão com o seu limite, grátis.",
                           "Mean absolute percentage error (MAPE) explained with real numbers: calculate it, compare methods and present the forecast with its limit, for free.")},
    "cartoes": [
        cartao(P("Como saber se uma previsão foi boa? Medindo o **erro** depois que o mês acontece. O mais usado em negócio é o **MAPE**: o erro percentual de cada mês, sem sinal, e depois a média.",
                 "How do you know if a forecast was good? By measuring the **error** after the month happens. The most used in business is **MAPE**: each month's percentage error, unsigned, then the average."),
               titulo=P("Quanto erramos?", "How far off were we?"),
               termo=(P("MAPE", "MAPE"), P("Erro percentual absoluto médio: média de |previsto − real| ÷ real.", "Mean absolute percentage error: average of |forecast − actual| ÷ actual.")),
               formula=P("MAPE = média( |previsto − real| ÷ real )", "MAPE = average( |forecast − actual| ÷ actual )")),
        cartao(P("Um MAPE de 8% quer dizer: “em média, erro uns 8% para cima ou para baixo”. É isso que vai junto da previsão na apresentação: o número **e** o tamanho típico do erro.",
                 "An 8% MAPE means: “on average, I'm off by about 8% up or down”. That's what goes with the forecast in the presentation: the number **and** the typical size of the error."),
               titulo=P("O erro vai junto", "The error goes along"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        num(P("Previmos 100 e o real foi 80. Qual o erro percentual (sem sinal)?", "We forecast 100 and actual was 80. What's the percentage error (unsigned)?"), 25,
            pistas(("|previsto − real| ÷ real.", "|forecast − actual| ÷ actual."), ("|100 − 80| = 20.", "|100 − 80| = 20."), ("Demonstração: 20 ÷ 80 = **25%**.", "Walkthrough: 20 ÷ 80 = **25%**.")),
            P("25%: o erro se mede contra o que aconteceu.", "25%: error is measured against what happened."),
            erros=[erro(20, "20% seria dividir pelo previsto (100). O MAPE divide pelo real (80).", "20% would be dividing by the forecast (100). MAPE divides by actual (80).")], tol=0.05, unidade="%"),
        num(P("Três meses com erros de 4%, 8% e 12%. Qual o MAPE?", "Three months with errors of 4%, 8% and 12%. What's the MAPE?"), 8,
            pistas(("É a média dos erros.", "It's the average of the errors."), ("4 + 8 + 12 = 24.", "4 + 8 + 12 = 24."), ("Demonstração: 24 ÷ 3 = **8%**.", "Walkthrough: 24 ÷ 3 = **8%**.")),
            P("MAPE de 8%.", "MAPE of 8%."), tol=0.05, unidade="%"),
        esc(P("Um erro de +10% num mês e −10% no outro. Por que o MAPE usa o erro **sem sinal**?", "An error of +10% one month and −10% the next. Why does MAPE use the **unsigned** error?"), [
            op("Para os erros não se anularem: com sinal, a média daria 0% e pareceria perfeito", "So errors don't cancel out: signed, the average would be 0% and look perfect", True, "Errar para cima e para baixo continua sendo errar.", "Erring up and down is still erring."),
            op("Porque erro negativo não existe", "Because negative error doesn't exist", False, "Existe (previsão abaixo do real); o MAPE só ignora o sinal para medir o tamanho.", "It does (forecast below actual); MAPE just ignores the sign to measure size."),
            op("Para o número ficar maior: assim o erro chama mais atenção e a equipe se esforça mais", "To make the number bigger: that way the error gets more attention and the team tries harder", False, "O objetivo é medir o tamanho do erro sem cancelamento.", "The goal is to measure the size of the error without cancellation.")],
            pistas(("Some +10 e −10.", "Add +10 and −10."), ("Dá zero. Isso é honesto?", "It's zero. Is that honest?"),
                   ("Demonstração: com sinal, (+10 − 10) ÷ 2 = 0%. Sem sinal, (10 + 10) ÷ 2 = **10%**.", "Walkthrough: signed, (+10 − 10) ÷ 2 = 0%. Unsigned, (10 + 10) ÷ 2 = **10%**.")),
            P("MAPE mede o tamanho do erro; o sinal (viés) se olha à parte.", "MAPE measures the size of the error; the sign (bias) is looked at separately.")),
    ],
    "diario": P("**MAPE** = média de |previsto − real| ÷ real. Apresente a previsão junto com o erro típico.", "**MAPE** = average of |forecast − actual| ÷ actual. Present the forecast with its typical error."),
}

d_forecast = {
    "id": "desafio-previsao-do-cafe", "mundo": "09", "tipo": "desafio", "minutos": 8, "quem": Q_OWL,
    "titulo": P("Desafio: a previsão do Café Órion", "Challenge: Café Órion's forecast"),
    "exercicios": [
        banc(P("O Café Órion quer prever abril a junho de 2026. Teste as linhas de base: nenhuma ganha sempre.", "Café Órion wants to forecast April to June 2026. Try the baselines: none wins every time."),
             prevb(ORION_H, ORION_R, ["ultimo", "media3", "sazonal"], "ultimo", P("Café Órion: previsão contra o real (R$ mil)", "Café Órion: forecast vs actual ($ thousand)"),
                   fb={"ultimo": P("Repetir março (92) erra uns 8%: o café cresce rápido, e o mês mais recente carrega esse crescimento.", "Repeating March (92) errs about 8%: the café grows fast, and the most recent month carries that growth."),
                       "media3": P("A média de jan a mar (88) inclui fevereiro, o mês mais fraco: erra uns 12%.", "The Jan to Mar average (88) includes February, the weakest month: errs about 12%."),
                       "sazonal": P("O mesmo mês de 2025 ignora um ano de crescimento: erra uns 10%. Aqui a estação pesa pouco.", "The same month in 2025 ignores a year of growth: errs about 10%. Here the season weighs little.")}),
             pistas(("O café tem sazonalidade forte em abril a junho?", "Does the café have strong seasonality in April to June?"), ("Compare os três erros médios.", "Compare the three average errors."),
                    ("Demonstração: **repetir o último mês** erra uns 8%, menos que a sazonal (10%) e a média (12%).", "Walkthrough: **repeat the last month** errs about 8%, less than seasonal (10%) and average (12%).")),
             P("Cada série pede o seu teste: aqui o crescimento pesa mais que a estação.", "Each series needs its own test: here growth weighs more than season.")),
        num(P("Qual o MAPE da linha “repetir o último mês” (92 contra 96, 100 e 104)? Uma casa decimal.", "What's the MAPE of “repeat the last month” (92 against 96, 100 and 104)? One decimal place."), 7.9,
            pistas(("Erros: 4 ÷ 96, 8 ÷ 100 e 12 ÷ 104.", "Errors: 4 ÷ 96, 8 ÷ 100 and 12 ÷ 104."), ("≈ 4,2%, 8,0% e 11,5%.", "≈ 4.2%, 8.0% and 11.5%."), ("Demonstração: (4,2 + 8,0 + 11,5) ÷ 3 ≈ **7,9%**.", "Walkthrough: (4.2 + 8.0 + 11.5) ÷ 3 ≈ **7.9%**.")),
            P("7,9%: o erro típico que vai junto da previsão.", "7.9%: the typical error that goes with the forecast."), tol=0.15, unidade="%"),
        esc(P("Como apresentar a previsão do 3º trimestre para a diretoria?", "How do you present the Q3 forecast to the board?"), [
            op("Cerca de R$ 312 mil (base), com faixa de 287 a 337 mil, porque o método erra uns 8%; premissa: as vendas seguem no nível de junho", "About $312 thousand (base), with a range of 287 to 337 thousand, because the method errs about 8%; assumption: sales stay at June's level", True,
               "Repetir junho dá 3 × 104 = 312. Número, faixa, erro e premissa: a previsão com os seus limites.", "Repeating June gives 3 × 104 = 312. Number, range, error and assumption: the forecast with its limits."),
            op("R$ 312.412,37 no trimestre", "$312,412.37 for the quarter", False, "Centavos dão uma precisão que a previsão não tem.", "Cents imply a precision the forecast doesn't have."),
            op("Não dá para prever com só dois anos de dados: é melhor não apresentar nada à diretoria do que mostrar um número que pode estar errado", "It can't be forecast with only two years of data: it is better to present nothing to the board than to show a number that might turn out wrong", False, "Dá, com limites. Sem previsão, a decisão fica no chute.", "It can, with limits. Without a forecast, the decision is a guess.")],
            pistas(("O que a diretoria precisa saber além do número?", "What does the board need to know besides the number?"), ("Quanto ele pode errar, e por quê.", "How much it can be off, and why."),
                   ("Demonstração: **base + faixa + erro típico + premissa**.", "Walkthrough: **base + range + typical error + assumption**.")),
            P("Mundo 09 completo: previsão com os seus limites.", "World 09 complete: a forecast with its limits."), quem=Q_OTAVIO),
    ],
    "diario": P("Previsão profissional: testar as linhas de base, ficar com a que erra menos e apresentar **faixa, erro e premissa**.", "Professional forecasting: test the baselines, keep the one that errs least and present **range, error and assumption**."),
}

# ===================================================================================================
# MUNDO 10 · STORY (HISTÓRIA): Farmácia Nebulosa
# ===================================================================================================
SEG_NEB = {"tipo": "segmentar", "formato": "num",
           "total": {"rot": P("Receita da Farmácia Nebulosa, maio → junho (R$ mil)", "Farmácia Nebulosa revenue, May → June ($ thousand)"), "antes": 500, "depois": 460},
           "dims": [
               {"id": "regiao", "nome": P("região", "region"), "partes": [{"nome": "Norte", "antes": 125, "depois": 115}, {"nome": "Sul", "antes": 125, "depois": 115},
                                                                          {"nome": "Centro", "antes": 125, "depois": 115}, {"nome": "Leste", "antes": 125, "depois": 115}],
                "fb": P("Por região a queda se espalha igual (−10 em cada uma). A causa não está aqui.", "By region the drop spreads evenly (−10 in each). The cause isn't here.")},
               {"id": "canal", "nome": P("canal", "channel"), "partes": [{"nome": P("Loja física", "Store"), "antes": 300, "depois": 298}, {"nome": P("Aplicativo", "App"), "antes": 200, "depois": 162}],
                "fb": P("O aplicativo caiu 38 dos 40: −19%. A loja física ficou estável.", "The app fell 38 of the 40: −19%. The store stayed stable.")},
               {"id": "categoria", "nome": P("categoria", "category"), "partes": [{"nome": P("Remédios", "Medicines"), "antes": 300, "depois": 276}, {"nome": P("Higiene", "Personal care"), "antes": 200, "depois": 184}],
                "fb": P("Por categoria, as duas caem 8%: espalhado de novo.", "By category, both fall 8%: spread out again.")}],
           "certa": "canal"}

l_mensagem = {
    "id": "a-mensagem-em-uma-frase", "mundo": "10", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("A mensagem em uma frase", "The message in one sentence"),
    "seo": {"slug": "storytelling-com-dados-mensagem-principal",
            "titulo": P("Storytelling com dados: a mensagem em uma frase (aula grátis)", "Data storytelling: the message in one sentence (free lesson)"),
            "descricao": P("Título que conclui em vez de título que rotula. Aprenda a escrever a mensagem principal de uma análise e a estrutura contexto, problema, causa e recomendação.",
                           "A title that concludes instead of a title that labels. Learn to write an analysis' main message and the context, problem, cause and recommendation structure.")},
    "cartoes": [
        cartao(P("A Farmácia Nebulosa perdeu R$ 40 mil de receita em junho. A diretora tem **dois minutos** para ler. Se a análise não couber numa frase, ela não vai ler o resto. Eu treino isso: **qual é a mensagem?**",
                 "Farmácia Nebulosa lost $40 thousand in revenue in June. The director has **two minutes** to read. If the analysis doesn't fit in one sentence, she won't read the rest. I practise this: **what's the message?**"),
               titulo=P("Dois minutos", "Two minutes")),
        cartao(P("Uma boa mensagem tem **o quê** (o fato, com número), **por quê** (a causa) e **e agora** (a implicação). “Receita de junho” é rótulo. “Receita cai 8% em junho, puxada pelo aplicativo” é mensagem.",
                 "A good message has **what** (the fact, with a number), **why** (the cause) and **so what** (the implication). “June revenue” is a label. “Revenue falls 8% in June, driven by the app” is a message."),
               titulo=P("Rótulo contra mensagem", "Label versus message"),
               termo=(P("Título-mensagem", "Message title"), P("Título que diz a conclusão (fato + causa), não só o assunto.", "A title that states the conclusion (fact + cause), not just the subject."))),
    ],
    "exercicios": [
        esc(P("Qual título é uma **mensagem**?", "Which title is a **message**?"), [
            op("Receita cai 8% em junho, puxada pela queda do aplicativo", "Revenue falls 8% in June, driven by the app's drop", True, "Fato, número e causa.", "Fact, number and cause."),
            op("Análise de receita de junho", "June revenue analysis", False, "É o assunto, não a conclusão.", "That's the subject, not the conclusion."),
            op("Gráficos de vendas", "Sales charts", False, "Descreve o formato, não o que se descobriu.", "It describes the format, not what was found.")],
            pistas(("Qual dos títulos você entenderia sem ver o gráfico?", "Which title would you understand without seeing the chart?"), ("Procure número e causa.", "Look for a number and a cause."),
                   ("Demonstração: **“Receita cai 8% em junho, puxada pelo aplicativo”** já conta a história.", "Walkthrough: **“Revenue falls 8% in June, driven by the app”** already tells the story.")),
            P("O título carrega a conclusão.", "The title carries the conclusion.")),
        banc(P("Coloque a história da análise na ordem que a diretora deve ouvir.", "Put the analysis story in the order the director should hear it."),
             ordenar([P("Contexto: a receita vinha estável em R$ 500 mil", "Context: revenue had been stable at $500 thousand"), P("Problema: caiu para R$ 460 mil em junho", "Problem: it fell to $460 thousand in June"),
                      P("Causa: o aplicativo perdeu 19%", "Cause: the app lost 19%"), P("Recomendação: corrigir o checkout do aplicativo", "Recommendation: fix the app's checkout")], [3, 1, 0, 2]),
             pistas(("Comece pelo que ela já sabe.", "Start with what she already knows."), ("Depois o que mudou, por que mudou e o que fazer.", "Then what changed, why it changed and what to do."),
                    ("Demonstração: **contexto → problema → causa → recomendação**.", "Walkthrough: **context → problem → cause → recommendation**.")),
             P("Contexto, problema, causa, recomendação: a espinha de toda apresentação.", "Context, problem, cause, recommendation: the backbone of every presentation.")),
        banc(P("Separe: **mensagem** ou **rótulo**?", "Sort: **message** or **label**?"),
             classificar([
                 (P("Ticket médio sobe 5% com o combo de vitaminas", "Average ticket rises 5% with the vitamin bundle"), "msg", None),
                 (P("Vendas por região", "Sales by region"), "rot", P("Diz o assunto, não a conclusão.", "Says the subject, not the conclusion.")),
                 (P("Estoque de protetor solar acaba antes do verão", "Sunscreen stock runs out before summer"), "msg", None),
                 (P("Painel de clientes, junho", "Customer dashboard, June"), "rot", None),
             ], [("msg", P("Mensagem", "Message")), ("rot", P("Rótulo", "Label"))]),
             pistas(("Tem um fato com direção (sobe, cai, acaba)?", "Is there a fact with a direction (rises, falls, runs out)?"), ("Rótulo só diz o assunto.", "A label only says the subject."),
                    ("Demonstração: **mensagens** = ticket sobe, estoque acaba. **Rótulos** = vendas por região, painel de clientes.", "Walkthrough: **messages** = ticket rises, stock runs out. **Labels** = sales by region, customer dashboard.")),
             P("Se o título pode ser lido em voz alta como notícia, é mensagem.", "If the title can be read aloud as news, it's a message.")),
    ],
    "diario": P("**Mensagem** = fato com número + causa (+ implicação). Ordem: contexto → problema → causa → recomendação.", "**Message** = fact with a number + cause (+ implication). Order: context → problem → cause → recommendation."),
}

l_segmentar = {
    "id": "segmentar-para-achar-a-causa", "mundo": "10", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Segmentar para achar a causa", "Segmenting to find the cause"),
    "seo": {"slug": "analise-de-causa-segmentacao-drill-down",
            "titulo": P("Achar a causa de uma queda: segmentar a variação (aula grátis)", "Finding the cause of a drop: segmenting the change (free lesson)"),
            "descricao": P("A receita caiu. Por região, canal ou categoria? Abra a variação por cada dimensão até ver onde ela se concentra. Análise de causa na prática, grátis.",
                           "Revenue fell. By region, channel or category? Break the change down by each dimension until you see where it concentrates. Root-cause analysis in practice, free.")},
    "cartoes": [
        cartao(P("A receita da Nebulosa caiu 40. Onde? Eu **segmento**: abro a variação por cada dimensão (região, canal, categoria) e procuro aquela em que a queda **se concentra** num pedaço. Se ela se espalha igual, a causa está em outro lugar.",
                 "Nebulosa's revenue fell 40. Where? I **segment**: break the change down by each dimension (region, channel, category) and look for the one where the drop **concentrates** in one piece. If it spreads evenly, the cause is elsewhere."),
               titulo=P("Abrir a variação", "Break the change down"),
               termo=(P("Segmentar", "Segment"), P("Abrir um número por uma dimensão para ver quais partes explicam a variação.", "Break a number down by a dimension to see which parts explain the change."))),
        cartao(P("Concentrada quer dizer: **um** pedaço explica quase tudo. É lá que mora a pergunta seguinte.", "Concentrated means: **one** piece explains almost everything. That's where the next question lives."), quem=Q_LIA),
    ],
    "exercicios": [
        esc(P("A queda de 40 se espalha igual pelas quatro regiões (−10 em cada). O que isso diz?", "The drop of 40 spreads evenly across the four regions (−10 each). What does that say?"), [
            op("A causa não é regional: precisa abrir por outra dimensão", "The cause isn't regional: break it down by another dimension", True, "Se fosse regional, uma região cairia mais.", "If it were regional, one region would fall more."),
            op("Todas as regiões têm um problema", "Every region has a problem", False, "Pode ser uma causa só, comum a todas, que aparece em outra dimensão.", "It may be a single cause, common to all, that shows up in another dimension."),
            op("O Norte é o culpado", "Norte is the culprit", False, "O Norte caiu igual aos outros.", "Norte fell just like the others.")],
            pistas(("Quando a variação se espalha igual, essa dimensão explica alguma coisa?", "When the change spreads evenly, does that dimension explain anything?"), ("Tente outra dimensão.", "Try another dimension."),
                   ("Demonstração: −10 em cada região = **sem concentração**. Abra por canal ou categoria.", "Walkthrough: −10 in each region = **no concentration**. Break down by channel or category.")),
            P("Espalhado igual: siga procurando.", "Evenly spread: keep looking.")),
        banc(P("Abra a queda da receita por cada dimensão e aponte onde está a causa.", "Break the revenue drop down by each dimension and point to where the cause is."), SEG_NEB,
             pistas(("Abra por região, canal e categoria.", "Break down by region, channel and category."), ("Procure um pedaço que explique quase todo o −40.", "Look for one piece that explains almost all of the −40."),
                    ("Demonstração: **por canal**, o aplicativo cai 38 dos 40.", "Walkthrough: **by channel**, the app falls 38 of the 40.")),
             P("A queda está no aplicativo.", "The drop is in the app.")),
        num(P("Quanto o aplicativo caiu, em % (200 → 162)?", "How much did the app fall, in % (200 → 162)?"), -19,
            pistas(("162 ÷ 200 − 1.", "162 ÷ 200 − 1."), ("162 ÷ 200 = 0,81.", "162 ÷ 200 = 0.81."), ("Demonstração: 0,81 − 1 = **−19%**.", "Walkthrough: 0.81 − 1 = **−19%**.")),
            P("−19% no aplicativo, contra −0,7% na loja.", "−19% in the app, against −0.7% in the store."), erros=[erro(19, "Foi uma queda: o sinal é negativo.", "It was a drop: the sign is negative.")], tol=0.05, unidade="%"),
    ],
    "diario": P("**Segmentar**: abrir a variação por dimensão até achar onde ela se **concentra**. Espalhado igual = siga procurando.", "**Segment**: break the change down by dimension until you find where it **concentrates**. Evenly spread = keep looking."),
}

l_recomendacao = {
    "id": "da-analise-a-recomendacao", "mundo": "10", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Da análise à recomendação", "From analysis to recommendation"),
    "seo": {"slug": "recomendacao-acionavel-analise-de-dados",
            "titulo": P("Da análise à recomendação: o que fazer com o dado (aula grátis)", "From analysis to recommendation: what to do with the data (free lesson)"),
            "descricao": P("Achado não é recomendação. Aprenda a transformar uma análise numa ação específica, com dono, prazo e a métrica que vai mostrar se deu certo.",
                           "A finding isn't a recommendation. Learn to turn an analysis into a specific action, with an owner, a deadline and the metric that will show whether it worked.")},
    "cartoes": [
        cartao(P("Achamos a causa: o aplicativo caiu 19%, e os dados mostram que a queda começou no dia da nova versão do checkout. Isso é um **achado**. A diretora quer saber: **o que eu faço?** Isso é a **recomendação**.",
                 "We found the cause: the app fell 19%, and the data shows the drop started on the day of the new checkout version. That's a **finding**. The director wants to know: **what do I do?** That's the **recommendation**."),
               titulo=P("Achado e recomendação", "Finding and recommendation")),
        cartao(P("Recomendação boa é **específica** (o quê), tem **dono** (quem) e **prazo** (quando), e diz **qual métrica** vai mostrar se deu certo.",
                 "A good recommendation is **specific** (what), has an **owner** (who) and a **deadline** (when), and says **which metric** will show whether it worked."),
               titulo=P("O quê, quem, quando, como medir", "What, who, when, how to measure"),
               termo=(P("Recomendação acionável", "Actionable recommendation"), P("Ação específica com dono, prazo e métrica de sucesso.", "A specific action with an owner, a deadline and a success metric.")))
    ],
    "exercicios": [
        esc(P("Qual é a melhor recomendação para a Nebulosa?", "Which is the best recommendation for Nebulosa?"), [
            op("Time do aplicativo volta o checkout à versão anterior até sexta; medir a conversão do app diariamente", "The app team rolls the checkout back to the previous version by Friday; measure app conversion daily", True,
               "O quê, quem, quando e como medir.", "What, who, when and how to measure."),
            op("Melhorar o aplicativo: deixar as telas mais rápidas, mais bonitas e mais fáceis de usar para todos os clientes", "Improve the app: make the screens faster, better looking and easier to use for all of the network's customers", False, "Vago: ninguém sabe o que fazer amanhã.", "Vague: nobody knows what to do tomorrow."),
            op("O aplicativo caiu 19% em junho", "The app fell 19% in June", False, "Isso é o achado, não a recomendação.", "That's the finding, not the recommendation.")],
            pistas(("Quem faz o quê, até quando?", "Who does what, by when?"), ("E como saber se funcionou?", "And how to know whether it worked?"),
                   ("Demonstração: **voltar o checkout (o quê), time do app (quem), até sexta (quando), conversão diária (métrica)**.", "Walkthrough: **roll back checkout (what), app team (who), by Friday (when), daily conversion (metric)**.")),
            P("Recomendação que dá para executar amanhã de manhã.", "A recommendation you can carry out tomorrow morning.")),
        banc(P("Separe: **achado** ou **recomendação**?", "Sort: **finding** or **recommendation**?"),
             classificar([
                 (P("A queda começou no dia da nova versão do checkout", "The drop began on the day of the new checkout version"), "achado", None),
                 (P("Testar o novo checkout com 10% dos clientes antes de liberar para todos", "Test the new checkout with 10% of customers before releasing it to everyone"), "rec", None),
                 (P("A loja física ficou estável", "The store stayed stable"), "achado", None),
                 (P("Time de marketing manda cupom para quem abandonou o carrinho no app, esta semana", "Marketing sends a coupon to app cart abandoners, this week"), "rec", None),
             ], [("achado", P("Achado", "Finding")), ("rec", P("Recomendação", "Recommendation"))]),
             pistas(("Achado descreve o que aconteceu.", "A finding describes what happened."), ("Recomendação diz o que fazer.", "A recommendation says what to do."),
                    ("Demonstração: **achados** = começou com a versão, loja estável. **Recomendações** = testar com 10%, cupom esta semana.", "Walkthrough: **findings** = began with the version, store stable. **Recommendations** = test with 10%, coupon this week.")),
             P("Primeiro o achado, depois o que fazer com ele.", "Finding first, then what to do with it.")),
        num(P("Se a correção recuperar **metade** da queda do aplicativo (38 mil), quanto a receita volta a crescer por mês?", "If the fix recovers **half** of the app's drop (38 thousand), how much does monthly revenue grow back?"), 19,
            pistas(("Metade de 38.", "Half of 38."), ("38 ÷ 2.", "38 ÷ 2."), ("Demonstração: **19** mil por mês.", "Walkthrough: **19** thousand a month.")),
            P("R$ 19 mil por mês: o tamanho do prêmio que justifica a ação.", "$19 thousand a month: the size of the prize that justifies the action."), unidade=P("R$ mil", "$ thousand")),
    ],
    "diario": P("**Achado** diz o que aconteceu; **recomendação** diz o que fazer: o quê, quem, quando e qual métrica.", "A **finding** says what happened; a **recommendation** says what to do: what, who, when and which metric."),
}

l_sintese = {
    "id": "a-sintese-executiva", "mundo": "10", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("A síntese executiva", "The executive summary"),
    "seo": {"slug": "sintese-executiva-relatorio-de-dados",
            "titulo": P("Como escrever uma síntese executiva de dados (aula grátis)", "How to write a data executive summary (free lesson)"),
            "descricao": P("Mensagem primeiro, evidência depois, recomendação e riscos no fim. Monte uma síntese executiva de uma análise de verdade, grátis e do zero.",
                           "Message first, evidence next, recommendation and risks at the end. Build an executive summary of a real analysis, free and from zero.")},
    "cartoes": [
        cartao(P("A **síntese executiva** é a página que a diretoria lê de verdade. Ela é uma pirâmide: **mensagem** no topo, depois a **evidência** que sustenta, a **recomendação** e os **riscos e limites**. Gráficos e tabelas extras vão para o anexo.",
                 "The **executive summary** is the page the board actually reads. It's a pyramid: **message** at the top, then the **evidence** that supports it, the **recommendation** and the **risks and limits**. Extra charts and tables go in the appendix."),
               titulo=P("A página que é lida", "The page that gets read"),
               termo=(P("Síntese executiva", "Executive summary"), P("Resumo de uma página: mensagem, evidência, recomendação, riscos.", "One-page summary: message, evidence, recommendation, risks."))),
        cartao(P("E os riscos? Tudo que pode estar errado na análise: dados incompletos, um mês só de observação, uma causa provável mas não provada. Dizer o limite **aumenta** a confiança, não diminui.",
                 "And the risks? Everything that might be wrong in the analysis: incomplete data, only one month of observation, a likely but unproven cause. Stating the limit **increases** trust, it doesn't reduce it."),
               titulo=P("Dizer o limite", "State the limit"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Monte a síntese da Nebulosa na ordem da pirâmide.", "Build Nebulosa's summary in pyramid order."),
             ordenar([P("Mensagem: receita cai 8% em junho, puxada pelo aplicativo", "Message: revenue falls 8% in June, driven by the app"),
                      P("Evidência: app −19% desde a nova versão do checkout; loja estável", "Evidence: app −19% since the new checkout version; store stable"),
                      P("Recomendação: voltar o checkout até sexta e medir a conversão", "Recommendation: roll back checkout by Friday and measure conversion"),
                      P("Riscos: só um mês de dados; a concorrência também lançou promoção", "Risks: only one month of data; a competitor also launched a promotion")], [2, 0, 3, 1]),
             pistas(("O que vem primeiro numa pirâmide?", "What comes first in a pyramid?"), ("A mensagem; os riscos fecham.", "The message; the risks close."),
                    ("Demonstração: **mensagem → evidência → recomendação → riscos**.", "Walkthrough: **message → evidence → recommendation → risks**.")),
             P("Quem para de ler depois da primeira linha já sabe o essencial.", "Whoever stops reading after the first line already knows the essentials.")),
        esc(P("Qual destes vai para o **anexo**, não para a síntese?", "Which of these goes in the **appendix**, not the summary?"), [
            op("A tabela com a receita de cada loja em cada dia de junho", "The table with each store's revenue on each day of June", True, "Detalhe para quem quiser conferir.", "Detail for anyone who wants to check."),
            op("A recomendação", "The recommendation", False, "É o coração da síntese.", "It's the heart of the summary."),
            op("O principal risco da análise, em uma frase, com o efeito dele na decisão", "The main risk of the analysis, in one sentence, with its effect on the decision", False, "Os riscos ficam na síntese: mudam a decisão.", "Risks stay in the summary: they change the decision.")],
            pistas(("A síntese tem uma página.", "The summary is one page."), ("O que é detalhe de conferência?", "What's detail for checking?"),
                   ("Demonstração: a **tabela dia a dia** vai para o anexo.", "Walkthrough: the **day-by-day table** goes in the appendix.")),
            P("Síntese curta, anexo completo.", "Short summary, complete appendix.")),
        esc(P("A Lia quer tirar o risco “só um mês de dados” para a síntese “parecer mais firme”. O que você diz?", "Lia wants to remove the risk “only one month of data” so the summary “looks firmer”. What do you say?"), [
            op("Manter: a diretoria decide melhor sabendo o limite, e a confiança na análise aumenta", "Keep it: the board decides better knowing the limit, and trust in the analysis grows", True, "Esconder o limite é a forma mais rápida de perder a confiança.", "Hiding the limit is the fastest way to lose trust."),
            op("Tirar: a diretoria se assusta com risco e, sem essa linha, a recomendação fica mais curta e mais convincente", "Remove it: risk scares the board and, without that line, the recommendation becomes shorter and more convincing", False, "Se o risco acontecer, a análise perde a credibilidade.", "If the risk happens, the analysis loses credibility."),
            op("Trocar por “os dados são 100% confiáveis”", "Replace it with “the data is 100% reliable”", False, "Não é verdade, e todo mundo sabe.", "It isn't true, and everyone knows it.")],
            pistas(("O que acontece se o risco se confirmar e ninguém tiver avisado?", "What happens if the risk materialises and nobody warned?"), ("Limite dito é limite controlado.", "A stated limit is a controlled limit."),
                   ("Demonstração: **manter o risco**. Ele sustenta a confiança.", "Walkthrough: **keep the risk**. It sustains trust.")),
            P("Honestidade sobre o limite faz parte da mensagem.", "Honesty about the limit is part of the message."), quem=Q_LIA),
    ],
    "diario": P("**Síntese executiva** em pirâmide: mensagem → evidência → recomendação → riscos. Detalhe vai para o anexo.", "**Executive summary** as a pyramid: message → evidence → recommendation → risks. Detail goes in the appendix."),
}

SEG_ORION = {"tipo": "segmentar", "formato": "num",
             "total": {"rot": P("Clientes por dia no Café Órion, agosto → setembro", "Customers per day at Café Órion, August → September"), "antes": 600, "depois": 540},
             "dims": [
                 {"id": "loja", "nome": P("loja", "store"), "partes": [{"nome": "Norte", "antes": 200, "depois": 180}, {"nome": "Sul", "antes": 200, "depois": 180}, {"nome": "Centro", "antes": 200, "depois": 180}],
                  "fb": P("As três lojas caem 10%: espalhado.", "All three stores fall 10%: spread out.")},
                 {"id": "turno", "nome": P("turno", "shift"), "partes": [{"nome": P("Manhã", "Morning"), "antes": 300, "depois": 244}, {"nome": P("Tarde", "Afternoon"), "antes": 200, "depois": 198}, {"nome": P("Noite", "Evening"), "antes": 100, "depois": 98}],
                  "fb": P("A manhã perdeu 56 dos 60 clientes: −19%. Setembro é quando as aulas da faculdade vizinha mudaram de horário.", "Mornings lost 56 of the 60 customers: −19%. September is when the nearby university's classes changed times.")},
                 {"id": "produto", "nome": P("produto principal", "main product"), "partes": [{"nome": P("Café", "Coffee"), "antes": 400, "depois": 360}, {"nome": P("Bolo", "Cake"), "antes": 200, "depois": 180}],
                  "fb": P("Café e bolo caem 10% cada: espalhado.", "Coffee and cake fall 10% each: spread out.")}],
             "certa": "turno"}

d_story = {
    "id": "desafio-a-historia-do-cafe", "mundo": "10", "tipo": "desafio", "minutos": 8, "quem": Q_OWL,
    "titulo": P("Desafio: a história do Café Órion", "Challenge: Café Órion's story"),
    "exercicios": [
        banc(P("O Café Órion perdeu 10% dos clientes em setembro. Ache onde a queda se concentra.", "Café Órion lost 10% of its customers in September. Find where the drop concentrates."), SEG_ORION,
             pistas(("Abra por loja, turno e produto.", "Break down by store, shift and product."), ("Qual pedaço explica quase todo o −60?", "Which piece explains almost all of the −60?"),
                    ("Demonstração: **por turno**, a manhã cai 56 dos 60.", "Walkthrough: **by shift**, mornings fall 56 of the 60.")),
             P("A queda é da manhã.", "The drop is in the mornings.")),
        esc(P("Qual é a mensagem do relatório?", "What's the report's message?"), [
            op("Clientes caem 10% em setembro, quase tudo de manhã, quando as aulas da faculdade vizinha mudaram de horário", "Customers fall 10% in September, almost all in the morning, when the nearby university's classes changed times", True,
               "Fato, número e causa provável.", "Fact, number and likely cause."),
            op("Análise de clientes de setembro", "September customer analysis", False, "Rótulo, não mensagem.", "Label, not message."),
            op("As três lojas estão com problema em setembro: todas perderam clientes, em todos os horários do dia, e precisam de atenção", "All three stores have a problem in September: they all lost customers, at every time of the day, and they need attention", False, "Por loja a queda é igual: a causa é o turno.", "By store the drop is even: the cause is the shift.")],
            pistas(("Mensagem = fato + número + causa.", "Message = fact + number + cause."), ("Onde a queda se concentrou?", "Where did the drop concentrate?"),
                   ("Demonstração: **“Clientes caem 10%, quase tudo de manhã...”**.", "Walkthrough: **“Customers fall 10%, almost all in the morning...”**.")),
            P("Mensagem pronta para o título.", "Message ready for the title.")),
        esc(P("E a recomendação?", "And the recommendation?"), [
            op("Gerentes das três lojas testam um combo de café da manhã às 9h30 (novo intervalo das aulas) por 4 semanas; medir clientes da manhã", "Managers of all three stores test a breakfast combo at 9:30 (the new class break) for 4 weeks; measure morning customers", True,
               "O quê, quem, quando e métrica.", "What, who, when and metric."),
            op("Atrair mais clientes nas três lojas com promoções, divulgação nas redes sociais e um atendimento melhor, e acompanhar os resultados ao longo do tempo", "Attract more customers to all three stores with promotions, social media posts and better service, and keep track of the results over the course of time", False, "Vago.", "Vague."),
            op("Fechar de manhã", "Close in the mornings", False, "A manhã ainda é o maior turno (244 clientes).", "Mornings are still the biggest shift (244 customers).")],
            pistas(("Ligue a ação à causa: o horário das aulas mudou.", "Link the action to the cause: class times changed."), ("Tem dono, prazo e métrica?", "Does it have an owner, deadline and metric?"),
                   ("Demonstração: **combo às 9h30, gerentes, 4 semanas, clientes da manhã**.", "Walkthrough: **combo at 9:30, managers, 4 weeks, morning customers**.")),
            P("Recomendação ligada à causa.", "A recommendation tied to the cause.")),
        banc(P("Monte a síntese executiva na ordem da pirâmide.", "Build the executive summary in pyramid order."),
             ordenar([P("Clientes caem 10% em setembro, quase tudo de manhã", "Customers fall 10% in September, almost all in the morning"),
                      P("Manhã −19% (−56 clientes); tarde e noite estáveis; mudança no horário das aulas", "Morning −19% (−56 customers); afternoon and evening stable; change in class times"),
                      P("Testar combo às 9h30 nas três lojas por 4 semanas", "Test a 9:30 combo in all three stores for 4 weeks"),
                      P("Risco: a causa é provável, não provada; o teste vai confirmar", "Risk: the cause is likely, not proven; the test will confirm it")], [1, 3, 0, 2]),
             pistas(("Mensagem primeiro.", "Message first."), ("Evidência, recomendação, risco.", "Evidence, recommendation, risk."),
                    ("Demonstração: **mensagem → evidência → recomendação → risco**.", "Walkthrough: **message → evidence → recommendation → risk**.")),
             P("Mundo 10 completo: você conta a história que os dados contam.", "World 10 complete: you tell the story the data tells."), quem=Q_OTAVIO),
    ],
    "diario": P("História com dados: **segmentar** até achar a causa, **mensagem** com número, **recomendação** acionável e **riscos** à vista.", "Data story: **segment** until you find the cause, a **message** with a number, an actionable **recommendation** and **risks** in view."),
}

# ===================================================================================================
# MUNDO 11 · GOVERN (GOVERNANÇA)
# ===================================================================================================
T_RLS = tabela(P("Vendas da Farmácia Nebulosa", "Farmácia Nebulosa sales"),
               [col("id", "VendaId", "SaleId"), col("regiao", "Região", "Region"), col("loja", "Loja", "Store"), col("valor", "Valor", "Amount", "moeda")],
               [["N1", "Sul", P("Sul 1", "South 1"), 300], ["N2", "Norte", P("Norte 1", "North 1"), 250], ["N3", "Sul", P("Sul 2", "South 2"), 180],
                ["N4", "Leste", P("Leste 1", "East 1"), 220], ["N5", "Norte", P("Norte 2", "North 2"), 140], ["N6", "Sul", P("Sul 1", "South 1"), 120]])

l_dicionario = {
    "id": "o-dicionario-de-indicadores", "mundo": "11", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("O dicionário de indicadores", "The indicator dictionary"),
    "seo": {"slug": "dicionario-de-dados-indicadores-kpi",
            "titulo": P("Dicionário de indicadores: como documentar um KPI (aula grátis)", "Indicator dictionary: how to document a KPI (free lesson)"),
            "descricao": P("Nome, fórmula, grão, filtros, dono e atualização: o que todo indicador precisa ter escrito para duas áreas não discutirem números diferentes. Grátis.",
                           "Name, formula, grain, filters, owner and refresh: what every indicator needs written down so two departments don't argue over different numbers. Free.")},
    "cartoes": [
        cartao(P("Reunião na Nebulosa: o comercial diz que há **12 mil clientes ativos**; o marketing diz **9 mil**. Os dois estão certos: cada um conta de um jeito. Sem uma definição escrita, o número vira opinião.",
                 "Meeting at Nebulosa: sales says there are **12 thousand active customers**; marketing says **9 thousand**. Both are right: each counts differently. Without a written definition, the number becomes an opinion."),
               titulo=P("Dois números para a mesma coisa", "Two numbers for the same thing")),
        cartao(P("O **dicionário de indicadores** fixa cada definição: **nome**, **pergunta** que responde, **fórmula**, **grão** (por cliente, por dia...), **filtros** (o que entra e o que sai), **dono** e **frequência** de atualização.",
                 "The **indicator dictionary** pins down each definition: **name**, the **question** it answers, **formula**, **grain** (per customer, per day...), **filters** (what's in and what's out), **owner** and refresh **frequency**."),
               titulo=P("Uma definição só", "One single definition"),
               termo=(P("Dicionário de indicadores", "Indicator dictionary"), P("Documento com a definição oficial de cada indicador: fórmula, grão, filtros, dono e atualização.", "A document with each indicator's official definition: formula, grain, filters, owner and refresh.")))
    ],
    "exercicios": [
        esc(P("Qual definição de **cliente ativo** está pronta para o dicionário?", "Which definition of **active customer** is ready for the dictionary?"), [
            op("Clientes com pelo menos 1 compra paga nos últimos 90 dias, contados por CPF, sem funcionários; dono: CRM; atualiza todo dia", "Customers with at least 1 paid purchase in the last 90 days, counted by tax ID, excluding staff; owner: CRM; refreshed daily", True,
               "Fórmula, janela, grão, filtro, dono e atualização.", "Formula, window, grain, filter, owner and refresh."),
            op("Clientes que compram com frequência, têm um bom relacionamento com a loja e costumam responder às campanhas de e-mail do marketing", "Customers who buy often, have a good relationship with the store and usually respond to the marketing team's email campaigns", False, "“Frequência” é quanto? Cada área vai contar diferente.", "“Often” is how much? Each department will count differently."),
            op("Clientes ativos no sistema", "Customers active in the system", False, "Circular: ativo é quem é ativo.", "Circular: active is whoever is active.")],
            pistas(("Duas pessoas, lendo a definição, chegariam no mesmo número?", "Would two people reading the definition arrive at the same number?"), ("Procure janela de tempo, grão e filtros.", "Look for a time window, grain and filters."),
                   ("Demonstração: **90 dias, por CPF, sem funcionários, dono CRM, diário**.", "Walkthrough: **90 days, by tax ID, excluding staff, CRM owner, daily**.")),
            P("Definição boa não deixa espaço para dois números.", "A good definition leaves no room for two numbers.")),
        banc(P("Quais itens fazem parte da ficha de um indicador no dicionário?", "Which items belong on an indicator's dictionary entry?"),
             classificar([
                 (P("Fórmula", "Formula"), "sim", None), (P("Grão (por cliente, por dia...)", "Grain (per customer, per day...)"), "sim", None),
                 (P("Dono do indicador", "Indicator owner"), "sim", None),
                 (P("A cor do cartão no painel", "The card's colour on the dashboard"), "nao", P("É visual, não definição.", "That's visual, not definition.")),
                 (P("Filtros: o que entra e o que sai", "Filters: what's in and what's out"), "sim", None),
                 (P("O nome de quem pediu o painel", "The name of who asked for the dashboard"), "nao", P("Quem pediu não define o número; o dono sim.", "Who asked doesn't define the number; the owner does.")),
             ], [("sim", P("Vai na ficha", "Goes on the entry")), ("nao", P("Não vai", "Doesn't"))]),
             pistas(("O que muda o número?", "What changes the number?"), ("Fórmula, grão e filtros mudam; a cor não.", "Formula, grain and filters change it; colour doesn't."),
                    ("Demonstração: **fórmula, grão, dono, filtros** vão; **cor e quem pediu** não.", "Walkthrough: **formula, grain, owner, filters** go in; **colour and who asked** don't.")),
             P("A ficha guarda tudo que muda o número, e quem responde por ele.", "The entry holds everything that changes the number, and who answers for it.")),
        esc(P("Comercial (12 mil) e marketing (9 mil) contam cliente ativo diferente. Qual é o próximo passo?", "Sales (12 thousand) and marketing (9 thousand) count active customers differently. What's the next step?"), [
            op("Combinar uma definição com o dono do indicador, publicar no dicionário e usar nos dois painéis", "Agree one definition with the indicator's owner, publish it in the dictionary and use it on both dashboards", True, "Uma definição, um número, todos os painéis.", "One definition, one number, every dashboard."),
            op("Fazer a média entre os dois números, 10,5 mil, e usar esse valor nos dois painéis até alguém reclamar", "Take the average of the two numbers, 10.5 thousand, and use that value on both dashboards until somebody complains", False, "A média de duas definições não é definição nenhuma.", "The average of two definitions isn't any definition."),
            op("Deixar cada área com o seu número", "Let each department keep its own number", False, "A discussão volta em toda reunião.", "The argument comes back in every meeting.")],
            pistas(("Quem decide a definição?", "Who decides the definition?"), ("E onde ela fica escrita?", "And where is it written?"),
                   ("Demonstração: **dono decide, dicionário publica, painéis usam**.", "Walkthrough: **owner decides, dictionary publishes, dashboards use**.")),
            P("Governança começa por uma definição só.", "Governance starts with one single definition."), quem=Q_OTAVIO),
    ],
    "diario": P("**Dicionário**: nome, pergunta, fórmula, grão, filtros, dono e atualização. Uma definição, um número.", "**Dictionary**: name, question, formula, grain, filters, owner and refresh. One definition, one number."),
}

l_linhagem = {
    "id": "linhagem-de-onde-vem-o-numero", "mundo": "11", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Linhagem: de onde vem o número", "Lineage: where the number comes from"),
    "seo": {"slug": "linhagem-de-dados-data-lineage",
            "titulo": P("Linhagem de dados (data lineage): de onde vem o número do painel (aula grátis)", "Data lineage: where the dashboard number comes from (free lesson)"),
            "descricao": P("Do caixa da loja ao cartão do painel: monte a cadeia de linhagem e aprenda a investigar um número estranho voltando passo a passo, grátis e do zero.",
                           "From the store till to the dashboard card: build the lineage chain and learn to investigate a strange number by stepping back, free and from zero.")},
    "cartoes": [
        cartao(P("O painel diz que a loja Sul 1 vendeu **zero** ontem. Caiu o movimento? Ou o dado se perdeu no caminho? Para saber, eu sigo a **linhagem**: o caminho do número, da fonte até o painel.",
                 "The dashboard says store Sul 1 sold **zero** yesterday. Did business drop? Or did the data get lost on the way? To know, I follow the **lineage**: the number's path, from source to dashboard."),
               titulo=P("O zero suspeito", "The suspicious zero"),
               termo=(P("Linhagem", "Lineage"), P("O caminho de um dado: sistema de origem, extração, tratamento, modelo, medida, painel.", "A piece of data's path: source system, extraction, cleaning, model, measure, dashboard."))),
        cartao(P("Investigar é andar **de trás para frente**: o painel mostra a medida; a medida lê o modelo; o modelo vem da tabela tratada; a tabela tratada vem da extração; a extração vem do caixa. Em algum degrau o número mudou.",
                 "Investigating means walking **backwards**: the dashboard shows the measure; the measure reads the model; the model comes from the cleaned table; the cleaned table comes from the extraction; the extraction comes from the till. On some step the number changed."),
               titulo=P("De trás para frente", "Backwards")),
    ],
    "exercicios": [
        banc(P("Monte a linhagem do número “Receita” da fonte até o painel.", "Build the lineage of the “Revenue” number from source to dashboard."),
             ordenar([P("Caixa da loja (sistema de origem)", "Store till (source system)"), P("Extração diária para o banco", "Daily extraction to the database"),
                      P("Tabela tratada (sem duplicatas, datas certas)", "Cleaned table (no duplicates, correct dates)"), P("Modelo estrela", "Star model"),
                      P("Medida Receita", "Revenue measure"), P("Cartão no painel", "Card on the dashboard")], [4, 1, 5, 0, 3, 2]),
             pistas(("Onde o número nasce?", "Where is the number born?"), ("Ele passa por extração, tratamento e modelo antes da medida.", "It goes through extraction, cleaning and model before the measure."),
                    ("Demonstração: **caixa → extração → tabela tratada → modelo → medida → painel**.", "Walkthrough: **till → extraction → cleaned table → model → measure → dashboard**.")),
             P("Seis degraus: o número tem endereço em cada um.", "Six steps: the number has an address on each one.")),
        esc(P("O painel mostra zero para a Sul 1. O caixa da loja mostra R$ 4 mil de vendas ontem. Onde investigar **primeiro**?", "The dashboard shows zero for Sul 1. The store till shows $4 thousand in sales yesterday. Where do you investigate **first**?"), [
            op("Na extração: o caixa tem venda, então o dado se perdeu entre a fonte e o banco", "In the extraction: the till has sales, so the data got lost between source and database", True, "A fonte está certa; o primeiro degrau depois dela é a extração.", "The source is right; the first step after it is extraction."),
            op("No gráfico do painel: um visual mal configurado é o motivo mais comum de um número aparecer zerado", "In the dashboard chart: a badly set up visual is the most common reason for a number to show up as zero", False, "O painel só mostra o que recebe.", "The dashboard only shows what it receives."),
            op("Ligar para a loja e perguntar se abriu", "Call the store and ask whether it opened", False, "O caixa já mostra que abriu e vendeu.", "The till already shows it opened and sold.")],
            pistas(("A fonte tem o número certo.", "The source has the right number."), ("Qual é o próximo degrau depois da fonte?", "What's the next step after the source?"),
                   ("Demonstração: fonte ok → olhar a **extração** de ontem.", "Walkthrough: source ok → look at yesterday's **extraction**.")),
            P("Linhagem transforma “o número está errado” em “o número se perdeu aqui”.", "Lineage turns “the number is wrong” into “the number got lost here”.")),
        esc(P("Vão mudar a regra de tratamento das devoluções. Por que a linhagem ajuda **antes** da mudança?", "The cleaning rule for returns is going to change. Why does lineage help **before** the change?"), [
            op("Mostra quais medidas e painéis dependem daquela tabela, para avisar quem vai ver o número mudar", "It shows which measures and dashboards depend on that table, to warn whoever will see the number change", True, "É a análise de impacto.", "That's impact analysis."),
            op("Não ajuda: a linhagem só serve para achar a origem de um erro, depois que alguém reclama do número", "It doesn't: lineage is only for finding the source of an error, after somebody has complained about the number", False, "Serve também para prever o impacto de mudanças.", "It also serves to predict the impact of changes."),
            op("Apaga os dados antigos", "It deletes the old data", False, "Linhagem é um mapa, não uma ferramenta de apagar.", "Lineage is a map, not a deletion tool.")],
            pistas(("Quem usa a tabela tratada?", "Who uses the cleaned table?"), ("Siga a linhagem para a frente.", "Follow the lineage forwards."),
                   ("Demonstração: para a frente, a linhagem lista **todos os painéis afetados**.", "Walkthrough: forwards, lineage lists **every affected dashboard**.")),
            P("Para trás: investigar. Para a frente: avisar.", "Backwards: investigate. Forwards: warn.")),
    ],
    "diario": P("**Linhagem**: fonte → extração → tratamento → modelo → medida → painel. Para trás investiga, para a frente mede o impacto.", "**Lineage**: source → extraction → cleaning → model → measure → dashboard. Backwards investigates, forwards measures impact."),
}

l_rls = {
    "id": "seguranca-por-linha", "mundo": "11", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Segurança por linha", "Row-level security"),
    "seo": {"slug": "seguranca-em-nivel-de-linha-rls",
            "titulo": P("Segurança em nível de linha (RLS) no Power BI explicada (aula grátis)", "Row-level security (RLS) in Power BI explained (free lesson)"),
            "descricao": P("Um painel só, e cada gerente vê apenas a sua região. Entenda a segurança em nível de linha praticando numa tabela de vendas, grátis e do zero.",
                           "One dashboard, and each manager sees only their region. Understand row-level security by practising on a sales table, free and from zero.")},
    "cartoes": [
        cartao(P("A Nebulosa quer **um painel só** para todos os gerentes. Mas a gerente do Sul não pode ver os números do Norte. A solução é a **segurança em nível de linha** (RLS): uma regra que filtra as linhas conforme quem está olhando.",
                 "Nebulosa wants **one single dashboard** for every manager. But the Sul manager can't see Norte's numbers. The solution is **row-level security** (RLS): a rule that filters rows depending on who's looking."),
               titulo=P("Um painel, várias visões", "One dashboard, many views"),
               termo=(P("Segurança em nível de linha (RLS)", "Row-level security (RLS)"), P("Regra que esconde as linhas que a pessoa não pode ver, antes de qualquer cálculo.", "A rule that hides the rows a person can't see, before any calculation.")),
               formula=P("Papel “Gerente Sul”: [Região] = \"Sul\"", "Role “South manager”: [Region] = \"South\""),
               bancada=dados(T_RLS)),
        cartao(P("O filtro de segurança vem **antes** de tudo: as medidas, os totais e até o segmentador só enxergam as linhas permitidas. Por isso o total da gerente do Sul é o total do Sul, não o da rede.",
                 "The security filter comes **before** everything: measures, totals and even the slicer only see the allowed rows. That's why the Sul manager's total is Sul's total, not the network's."),
               titulo=P("Antes de tudo", "Before everything")),
    ],
    "exercicios": [
        banc(P("Você é o sistema. A **gerente do Sul** abriu o painel: marque as linhas que ela **não pode ver** e veja o total que sobra para ela.", "You're the system. The **Sul manager** opened the dashboard: mark the rows she **can't see** and watch the total that's left for her."),
             {"tipo": "linhas", "modo": "marcar", **T_RLS, "alvo": [1, 3, 4],
              "total": {"c": "valor", "rotulo": P("Total que a gerente do Sul vê", "Total the Sul manager sees")},
              "rotuloMarca": P("escondida", "hidden"),
              "instrucao": P("Marque as linhas que a regra de segurança esconde dela.", "Mark the rows the security rule hides from her."),
              "fb": P("A regra é Região = Sul: tudo que não é Sul fica escondido.", "The rule is Region = Sul: everything that isn't Sul is hidden."),
              "ok": P("Ela vê só N1, N3 e N6: R$ 600.", "She sees only N1, N3 and N6: $600.")},
             pistas(("A regra é Região = Sul.", "The rule is Region = Sul."), ("Esconda Norte e Leste.", "Hide Norte and Leste."),
                    ("Demonstração: marque **N2, N4 e N5**. Sobram 300 + 180 + 120 = 600.", "Walkthrough: mark **N2, N4 and N5**. What's left: 300 + 180 + 120 = 600.")),
             P("O total dela é o do Sul.", "Her total is Sul's.")),
        num(P("Quantas linhas a gerente do Sul enxerga?", "How many rows does the Sul manager see?"), 3,
            pistas(("Conte as linhas com Região = Sul.", "Count the rows with Region = Sul."), ("N1, N3...", "N1, N3..."), ("Demonstração: N1, N3 e N6 = **3**.", "Walkthrough: N1, N3 and N6 = **3**.")),
            P("3 linhas, R$ 600.", "3 rows, $600."), unidade=P("linhas", "rows"), bancada=dados(T_RLS)),
        esc(P("Por que não basta pôr um **segmentador** de região travado em “Sul” no painel da gerente?", "Why isn't it enough to put a region **slicer** locked to “Sul” on the manager's dashboard?"), [
            op("Segmentador é escolha de quem olha, dá para mexer e exportar; a RLS é regra do modelo, vale em qualquer visual", "A slicer is the viewer's choice, it can be changed and exported; RLS is a model rule, valid in every visual", True,
               "Segurança tem que valer mesmo se a pessoa tentar contornar.", "Security must hold even if the person tries to get around it."),
            op("Porque um segmentador é mais lento: o painel recalcula tudo a cada clique, e a RLS deixa os dados já prontos", "Because a slicer is slower: the dashboard recalculates everything on each click, while RLS has the data ready in advance", False, "O problema é segurança, não velocidade.", "The problem is security, not speed."),
            op("Basta, dá no mesmo", "It's enough, it's the same", False, "Um filtro de visual não protege o dado.", "A visual filter doesn't protect the data.")],
            pistas(("Quem controla o segmentador?", "Who controls the slicer?"), ("E quem controla a regra de RLS?", "And who controls the RLS rule?"),
                   ("Demonstração: segmentador = **conveniência**; RLS = **segurança** no modelo.", "Walkthrough: slicer = **convenience**; RLS = **security** in the model.")),
            P("Filtro de visual ajuda a ler; RLS protege.", "A visual filter helps reading; RLS protects.")),
    ],
    "diario": P("**RLS**: regra no modelo que esconde linhas conforme quem olha, antes de qualquer cálculo. Segmentador não é segurança.", "**RLS**: a model rule that hides rows depending on who's looking, before any calculation. A slicer isn't security."),
}

DIMS_Q = [("completo", P("Completude", "Completeness")), ("unico", P("Unicidade", "Uniqueness")), ("valido", P("Validade", "Validity")), ("atual", P("Atualidade", "Timeliness"))]
l_qualidade = {
    "id": "monitorar-a-qualidade", "mundo": "11", "tipo": "licao", "minutos": 4, "quem": Q_OWL,
    "titulo": P("Monitorar a qualidade", "Monitoring quality"),
    "seo": {"slug": "qualidade-de-dados-monitoramento",
            "titulo": P("Qualidade de dados: completude, unicidade, validade e atualidade (aula grátis)", "Data quality: completeness, uniqueness, validity and timeliness (free lesson)"),
            "descricao": P("Regras automáticas que avisam antes do painel mentir. Aprenda as quatro dimensões da qualidade de dados e quando disparar um alerta, grátis.",
                           "Automatic rules that warn before the dashboard lies. Learn the four dimensions of data quality and when to raise an alert, for free.")},
    "cartoes": [
        cartao(P("No Mundo 02 você aprendeu a **desconfiar** dos dados. Agora, a gente automatiza a desconfiança: **regras de qualidade** que rodam a cada carga e avisam antes de alguém tomar decisão com número errado.",
                 "In World 02 you learned to be **suspicious** of data. Now we automate the suspicion: **quality rules** that run on every load and warn before anyone makes a decision with a wrong number."),
               titulo=P("Desconfiança automática", "Automatic suspicion")),
        cartao(P("Quatro perguntas cobrem quase tudo. **Completude**: falta dado? **Unicidade**: tem repetido? **Validade**: o valor faz sentido? **Atualidade**: chegou na hora?",
                 "Four questions cover almost everything. **Completeness**: is data missing? **Uniqueness**: is anything repeated? **Validity**: does the value make sense? **Timeliness**: did it arrive on time?"),
               titulo=P("Quatro perguntas", "Four questions"),
               termo=(P("Regra de qualidade", "Quality rule"), P("Teste automático na carga dos dados (ex.: “nenhuma VendaId repetida”) que dispara alerta quando falha.", "An automatic test on data load (e.g. “no repeated SaleId”) that raises an alert when it fails.")))
    ],
    "exercicios": [
        banc(P("Cada regra testa qual dimensão da qualidade?", "Which quality dimension does each rule test?"),
             classificar([
                 (P("Nenhuma VendaId repetida", "No repeated SaleId"), "unico", None),
                 (P("A carga de ontem chegou até 6h", "Yesterday's load arrived by 6 am"), "atual", None),
                 (P("Nenhum preço negativo", "No negative price"), "valido", None),
                 (P("Toda venda tem loja preenchida", "Every sale has a store filled in"), "completo", None),
             ], DIMS_Q),
             pistas(("Repetido, atrasado, sem sentido ou faltando?", "Repeated, late, nonsensical or missing?"), ("Preço negativo não faz sentido: validade.", "A negative price makes no sense: validity."),
                    ("Demonstração: **VendaId → unicidade; 6h → atualidade; preço → validade; loja → completude**.", "Walkthrough: **SaleId → uniqueness; 6 am → timeliness; price → validity; store → completeness**.")),
             P("Quatro dimensões, uma regra para cada.", "Four dimensions, one rule for each.")),
        num(P("Ontem chegaram 2.000 vendas, e 50 vieram **sem loja**. Qual o percentual de completude da coluna loja? Uma casa decimal.", "Yesterday 2,000 sales arrived, and 50 came **without a store**. What's the store column's completeness percentage? One decimal place."), 97.5,
            pistas(("Completude = preenchidas ÷ total.", "Completeness = filled ÷ total."), ("2.000 − 50 = 1.950 preenchidas.", "2,000 − 50 = 1,950 filled."), ("Demonstração: 1.950 ÷ 2.000 = **97,5%**.", "Walkthrough: 1,950 ÷ 2,000 = **97.5%**.")),
            P("97,5%: se a regra exige 99%, o alerta dispara.", "97.5%: if the rule requires 99%, the alert fires."), erros=[erro(2.5, "2,5% é o que falta. A completude é o que está preenchido.", "2.5% is what's missing. Completeness is what's filled in.")], tol=0.05, unidade="%"),
        esc(P("A regra de atualidade falhou: a carga de hoje não chegou. O que o painel deve fazer?", "The timeliness rule failed: today's load didn't arrive. What should the dashboard do?"), [
            op("Mostrar um aviso “dados até ontem” e o dono do pipeline recebe o alerta", "Show a “data up to yesterday” warning, and the pipeline owner gets the alert", True, "Quem lê sabe o limite; quem conserta fica sabendo.", "The reader knows the limit; the fixer finds out."),
            op("Mostrar os números de ontem como se fossem de hoje, para ninguém ficar sem painel", "Show yesterday's numbers as if they were today's, so nobody goes without a dashboard", False, "Alguém vai decidir com dado velho sem saber.", "Someone will decide with old data without knowing."),
            op("Apagar o painel até a carga chegar", "Delete the dashboard until the load arrives", False, "Exagero: o dado de ontem ainda é útil, com aviso.", "Overkill: yesterday's data is still useful, with a warning.")],
            pistas(("Quem precisa saber do problema?", "Who needs to know about the problem?"), ("Quem lê e quem conserta.", "Who reads and who fixes."),
                   ("Demonstração: **aviso no painel + alerta para o dono**.", "Walkthrough: **warning on the dashboard + alert to the owner**.")),
            P("Qualidade monitorada: o problema aparece antes da decisão.", "Monitored quality: the problem shows up before the decision.")),
    ],
    "diario": P("Qualidade: **completude, unicidade, validade, atualidade**, com regra automática, aviso no painel e alerta para o dono.", "Quality: **completeness, uniqueness, validity, timeliness**, with an automatic rule, a dashboard warning and an alert to the owner."),
}

d_govern = {
    "id": "desafio-definicao-rastreavel", "mundo": "11", "tipo": "desafio", "minutos": 7, "quem": Q_OWL,
    "titulo": P("Desafio: publicar uma definição rastreável", "Challenge: publishing a traceable definition"),
    "exercicios": [
        esc(P("A Nebulosa vai publicar o indicador **Ticket médio**. Qual ficha está pronta?", "Nebulosa is publishing the **Average ticket** indicator. Which entry is ready?"), [
            op("Receita líquida ÷ número de vendas (VendaId distintas), por loja e dia, sem devoluções; dono: Comercial; atualiza às 6h", "Net revenue ÷ number of sales (distinct SaleIds), by store and day, excluding returns; owner: Sales; refreshed at 6 am", True,
               "Fórmula, grão, filtro, dono e atualização.", "Formula, grain, filter, owner and refresh."),
            op("Média dos preços dos produtos", "Average of product prices", False, "Esse é o KPI inflado do Mundo 04.", "That's the inflated KPI from World 04."),
            op("Quanto cada cliente gasta, mais ou menos", "How much each customer spends, roughly", False, "“Mais ou menos” não vai para um dicionário.", "“Roughly” doesn't go in a dictionary.")],
            pistas(("Lembra do KPI inflado?", "Remember the inflated KPI?"), ("Procure fórmula com DIVIDE, grão, filtro, dono e atualização.", "Look for a formula with DIVIDE, grain, filter, owner and refresh."),
                   ("Demonstração: **receita ÷ vendas distintas, por loja e dia, sem devoluções, Comercial, 6h**.", "Walkthrough: **revenue ÷ distinct sales, by store and day, no returns, Sales, 6 am**.")),
            P("Ficha completa.", "Complete entry.")),
        banc(P("Monte a linhagem do Ticket médio, da fonte ao painel.", "Build the Average ticket lineage, from source to dashboard."),
             ordenar([P("Caixa das lojas", "Store tills"), P("Extração às 5h", "Extraction at 5 am"), P("Tabela tratada (sem devoluções nem duplicatas)", "Cleaned table (no returns or duplicates)"),
                      P("Medida Ticket médio = DIVIDE(Receita, Vendas)", "Average ticket measure = DIVIDE(Revenue, Sales)"), P("Painel do Comercial", "Sales dashboard")], [3, 0, 4, 2, 1]),
             pistas(("Da fonte ao painel.", "From source to dashboard."), ("A medida vem depois da tabela tratada.", "The measure comes after the cleaned table."),
                    ("Demonstração: **caixa → extração → tratada → medida → painel**.", "Walkthrough: **till → extraction → cleaned → measure → dashboard**.")),
             P("Definição com endereço em cada degrau.", "A definition with an address on every step.")),
        banc(P("Que regras de qualidade protegem o Ticket médio?", "Which quality rules protect the Average ticket?"),
             classificar([
                 (P("VendaId única na tabela tratada", "Unique SaleId in the cleaned table"), "unico", P("Venda duplicada soma a receita em dobro sem aumentar as vendas distintas: o ticket infla.", "A duplicated sale doubles the revenue without adding distinct sales: the ticket inflates.")),
                 (P("Receita da venda maior que zero", "Sale revenue greater than zero"), "valido", None),
                 (P("Carga concluída até 6h", "Load finished by 6 am"), "atual", None),
                 (P("Toda venda com loja preenchida", "Every sale with a store filled in"), "completo", P("Sem loja, a venda some do ticket por loja.", "Without a store, the sale vanishes from the per-store ticket.")),
             ], DIMS_Q),
             pistas(("Uma regra para cada dimensão.", "One rule for each dimension."), ("Única, válida, na hora, completa.", "Unique, valid, on time, complete."),
                    ("Demonstração: **VendaId → unicidade; > 0 → validade; 6h → atualidade; loja → completude**.", "Walkthrough: **SaleId → uniqueness; > 0 → validity; 6 am → timeliness; store → completeness**.")),
             P("Indicador governado: definido, rastreável e vigiado.", "A governed indicator: defined, traceable and watched.")),
        esc(P("O gerente do Norte reclama que o Ticket médio dele “sumiu” do painel. A RLS está certa (Região = Norte). O que você confere primeiro?", "The Norte manager complains his Average ticket “vanished” from the dashboard. RLS is right (Region = Norte). What do you check first?"), [
            op("A regra de completude: vendas do Norte podem ter chegado sem região e ficado fora do filtro", "The completeness rule: Norte sales may have arrived without a region and fallen outside the filter", True,
               "Linha sem região não passa em nenhum filtro de RLS.", "A row without a region doesn't pass any RLS filter."),
            op("Trocar a RLS para mostrar tudo", "Change RLS to show everything", False, "Isso quebra a segurança para resolver um problema de qualidade.", "That breaks security to fix a quality problem."),
            op("Recriar o painel do zero: quando um número some, o arquivo costuma estar corrompido", "Rebuild the dashboard from scratch: when a number disappears, the file is usually corrupted", False, "O painel não é o problema.", "The dashboard isn't the problem.")],
            pistas(("O que acontece com uma linha cuja região está vazia?", "What happens to a row whose region is empty?"), ("Ela passa no filtro Região = Norte?", "Does it pass the Region = Norte filter?"),
                   ("Demonstração: região vazia → **some da RLS**. Confira a completude.", "Walkthrough: empty region → **vanishes from RLS**. Check completeness.")),
            P("Mundo 11 completo: segurança, qualidade e linhagem trabalhando juntas.", "World 11 complete: security, quality and lineage working together."), quem=Q_OTAVIO),
    ],
    "diario": P("Definição rastreável = ficha no **dicionário** + **linhagem** + **regras de qualidade** + **RLS** coerente.", "A traceable definition = **dictionary** entry + **lineage** + **quality rules** + consistent **RLS**."),
}

# ===================================================================================================
# MUNDO 12 · INTELLIGENCE (INTELIGÊNCIA): a Rede Mercúrio e o projeto final (Distribuidora Andrômeda)
# ===================================================================================================
T_MERC = tabela(P("Vendas da Rede Mercúrio (julho)", "Rede Mercúrio sales (July)"),
                [col("loja", "Loja", "Store"), col("prod", "Produto", "Product"), col("un", "Unidades", "Units", "num"), col("preco", "Preço", "Price", "moeda")],
                [["Centro", P("Livros", "Books"), 30, 40], ["Centro", P("Café", "Coffee"), 200, 6], ["Porto", P("Livros", "Books"), 20, 40],
                 ["Porto", P("Café", "Coffee"), 300, 6], ["Serra", P("Livros", "Books"), 25, 40], ["Serra", P("Café", "Coffee"), 50, 6]])
REC = {"f": "SOMAX", "x": {"mul": [{"col": "un"}, {"col": "preco"}]}}
PCT_LOJA = {"div": [REC, {"calc": REC, "todas": ["loja"]}]}
FIXA_REC = {"nome": P("Receita", "Revenue"), "m": REC, "formato": "moeda"}

l_caso = {
    "id": "o-caso-da-rede-mercurio", "mundo": "12", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("O caso da rede Mercúrio", "The Mercury network case"),
    "seo": {"slug": "caso-de-bi-do-inicio-ao-fim",
            "titulo": P("Caso de BI do início ao fim: da pergunta à decisão (aula grátis)", "A BI case from start to finish: from question to decision (free lesson)"),
            "descricao": P("Um caso integrador de Business Intelligence: pergunta de negócio, métricas acionáveis e o plano do projeto, com a Rede Mercúrio. Grátis e do zero.",
                           "An integrating Business Intelligence case: business question, actionable metrics and the project plan, with Rede Mercúrio. Free and from zero.")},
    "cartoes": [
        cartao(P("Último mundo. A **Rede Mercúrio**, de livrarias com café, chegou ao observatório com uma decisão grande: **abrir a quarta loja ou reformar a Serra**, a que menos vende. Vamos usar tudo que você aprendeu, da pergunta à recomendação.",
                 "The last world. **Rede Mercúrio**, a chain of bookshops with cafés, came to the observatory with a big decision: **open a fourth store or refurbish Serra**, the weakest seller. We'll use everything you've learned, from the question to the recommendation."),
               titulo=P("A última constelação", "The last constellation"), bancada=dados(T_MERC)),
        cartao(P("O Sr. Otávio é o conselheiro da rede. Ele avisa: “não quero um painel com tudo. Quero saber **onde investir o próximo real**”.", "Mr Otávio is the network's adviser. He warns: “I don't want a dashboard with everything. I want to know **where to invest the next real**”."), quem=Q_OTAVIO),
    ],
    "exercicios": [
        esc(P("Qual é a pergunta de negócio do caso?", "What's the case's business question?"), [
            op("Onde o próximo investimento traz mais receita: loja nova ou reforma da Serra?", "Where does the next investment bring more revenue: a new store or refurbishing Serra?", True, "Ligada à decisão, com o critério (receita).", "Tied to the decision, with the criterion (revenue)."),
            op("Quanto a rede vendeu em julho?", "How much did the network sell in July?", False, "É um dado útil, mas não decide nada sozinho.", "It's useful data, but it decides nothing alone."),
            op("Quais são todos os números da rede?", "What are all the network's numbers?", False, "O painel com tudo que o Sr. Otávio não quer.", "The everything-dashboard Mr Otávio doesn't want.")],
            pistas(("Qual decisão a rede precisa tomar?", "What decision does the network need to make?"), ("Pergunta boa nasce da decisão.", "A good question is born from the decision."),
                   ("Demonstração: **loja nova ou reforma, pelo critério da receita**.", "Walkthrough: **new store or refurbishment, by the revenue criterion**.")),
            P("Toda a análise vai servir a essa pergunta.", "The whole analysis will serve this question.")),
        banc(P("Quais métricas ajudam essa decisão?", "Which metrics help this decision?"),
             classificar([
                 (P("Receita por loja e por m²", "Revenue per store and per m²"), "ajuda", None),
                 (P("Seguidores da rede no Instagram", "The network's Instagram followers"), "nao", P("Não muda a escolha entre loja nova e reforma.", "It doesn't change the choice between new store and refurbishment.")),
                 (P("Variação da receita da Serra contra o ano passado", "Serra's revenue change against last year"), "ajuda", None),
                 (P("Número de livros no catálogo", "Number of books in the catalogue"), "nao", P("Tamanho do catálogo não diz onde investir.", "Catalogue size doesn't say where to invest.")),
             ], SIM_NAO),
             pistas(("A métrica mudaria a decisão?", "Would the metric change the decision?"), ("Receita e variação, sim; seguidores, não.", "Revenue and change, yes; followers, no."),
                    ("Demonstração: **ajudam** = receita por loja e m², variação da Serra. **Não** = Instagram, catálogo.", "Walkthrough: **help** = revenue per store and m², Serra's change. **Don't** = Instagram, catalogue.")),
             P("Métricas que mudam a decisão.", "Metrics that change the decision.")),
        banc(P("Coloque o plano do caso na ordem em que você aprendeu.", "Put the case plan in the order you learned it."),
             ordenar([P("Pergunta e métricas", "Question and metrics"), P("Conferir os dados (grão, duplicatas)", "Check the data (grain, duplicates)"), P("Modelo estrela", "Star model"),
                      P("Medidas", "Measures"), P("Painel e variação", "Dashboard and variance"), P("Nota executiva", "Executive note")], [5, 2, 0, 4, 1, 3]),
             pistas(("Do Mundo 01 ao 10.", "From World 01 to 10."), ("Pergunta primeiro, nota por último.", "Question first, note last."),
                    ("Demonstração: **pergunta → dados → modelo → medidas → painel → nota**.", "Walkthrough: **question → data → model → measures → dashboard → note**.")),
             P("O caminho do observatório, inteiro.", "The observatory's whole path.")),
    ],
    "diario": P("Caso integrador: começa na **decisão** (loja nova ou reforma) e percorre dados, modelo, medidas, painel e nota.", "Integrating case: starts from the **decision** (new store or refurbishment) and goes through data, model, measures, dashboard and note."),
}

l_modelo_caso = {
    "id": "modelo-e-medidas-do-caso", "mundo": "12", "tipo": "licao", "minutos": 5, "quem": Q_OWL,
    "titulo": P("Modelo e medidas do caso", "The case's model and measures"),
    "seo": {"slug": "modelagem-e-medidas-caso-pratico-bi",
            "titulo": P("Modelagem e medidas num caso prático de BI (aula grátis)", "Modelling and measures in a practical BI case (free lesson)"),
            "descricao": P("Separe fato e dimensões, crie a medida de receita com SUMX e a participação de cada loja com ALL, num caso de BI de verdade. Grátis e do zero.",
                           "Separate fact and dimensions, create the revenue measure with SUMX and each store's share with ALL, in a real BI case. Free and from zero.")},
    "cartoes": [
        cartao(P("A Mercúrio mandou as vendas de julho. Antes de medir, eu organizo: o que é **fato** (o acontecimento, com números) e o que é **dimensão** (quem, o quê, onde, quando).",
                 "Mercúrio sent July's sales. Before measuring, I organise: what's a **fact** (the event, with numbers) and what's a **dimension** (who, what, where, when)."),
               titulo=P("Primeiro o modelo", "Model first"), bancada=dados(T_MERC)),
        cartao(P("Depois, as medidas: **Receita** com SUMX (unidades × preço, linha a linha) e **% da rede** com ALL, para ver o peso de cada loja.", "Then, the measures: **Revenue** with SUMX (units × price, row by row) and **% of network** with ALL, to see each store's weight."),
               titulo=P("Depois as medidas", "Then the measures"), formula=P("% da rede = DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Loja])))", "% of network = DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Store])))")),
    ],
    "exercicios": [
        banc(P("Separe as colunas do caso: **fato** ou **dimensão**?", "Sort the case's columns: **fact** or **dimension**?"),
             classificar([
                 (P("Unidades vendidas", "Units sold"), "fato", None), (P("Nome da loja", "Store name"), "dim", None),
                 (P("Preço praticado na venda", "Price charged on the sale"), "fato", None), (P("Categoria do produto", "Product category"), "dim", None),
                 (P("Cidade da loja", "Store city"), "dim", None),
             ], FATO_DIM),
             pistas(("Números do acontecimento ficam no fato.", "Event numbers go in the fact."), ("Descrições de loja e produto são dimensões.", "Store and product descriptions are dimensions."),
                    ("Demonstração: **fato** = unidades, preço. **Dimensão** = loja, categoria, cidade.", "Walkthrough: **fact** = units, price. **Dimension** = store, category, city.")),
             P("Fato no centro, dimensões em volta.", "Fact in the centre, dimensions around.")),
        num(P("Qual a **receita total** da rede em julho? (Some unidades × preço de cada linha.)", "What's the network's **total revenue** in July? (Add units × price on each row.)"), 6300,
            pistas(("Centro: 30 × 40 + 200 × 6.", "Centro: 30 × 40 + 200 × 6."), ("Centro 2.400, Porto 2.600, Serra 1.300.", "Centro 2,400, Porto 2,600, Serra 1,300."), ("Demonstração: 2.400 + 2.600 + 1.300 = **6.300**.", "Walkthrough: 2,400 + 2,600 + 1,300 = **6,300**.")),
            P("R$ 6.300 em julho.", "$6,300 in July."), unidade=P("R$", "$"), bancada=dados(T_MERC)),
        banc(P("Crie **% da rede** para ver o peso de cada loja.", "Create **% of network** to see each store's weight."),
             dax(T_MERC, "loja", P("% da rede", "% of network"), PCT_LOJA, [
                 (P("DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Loja])))", "DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Store])))"), PCT_LOJA, P("Centro 38%, Porto 41%, Serra 21%.", "Centro 38%, Porto 41%, Serra 21%.")),
                 (P("DIVIDE([Receita], SUM(Vendas[Unidades]))", "DIVIDE([Revenue], SUM(Sales[Units]))"), {"div": [REC, {"f": "SOMA", "c": "un"}]}, P("Isso é o preço médio por unidade, não participação.", "That's the average price per unit, not share.")),
                 (P("DIVIDE(SUM(Vendas[Unidades]), CALCULATE(SUM(Vendas[Unidades]), ALL(Vendas[Loja])))", "DIVIDE(SUM(Sales[Units]), CALCULATE(SUM(Sales[Units]), ALL(Sales[Store])))"),
                  {"div": [{"f": "SOMA", "c": "un"}, {"calc": {"f": "SOMA", "c": "un"}, "todas": ["loja"]}]}, P("Participação em unidades: um café de R$ 6 pesa igual a um livro de R$ 40. A pergunta é de receita.", "Share in units: a $6 coffee weighs the same as a $40 book. The question is about revenue.")),
             ], fixas=[FIXA_REC], formato="pct"),
             pistas(("A participação é da receita.", "The share is of revenue."), ("Denominador com ALL na loja.", "Denominator with ALL on store."),
                    ("Demonstração: **DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Loja])))**.", "Walkthrough: **DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Store])))**.")),
             P("A Serra pesa 21% da rede.", "Serra weighs 21% of the network.")),
    ],
    "diario": P("Caso: **fato** (unidades, preço) + **dimensões** (loja, produto), **Receita** com SUMX e **% da rede** com ALL.", "Case: **fact** (units, price) + **dimensions** (store, product), **Revenue** with SUMX and **% of network** with ALL."),
}

PAINEL_MERC = {"tipo": "painel", "titulo": P("Rede Mercúrio · Onde investir", "Rede Mercúrio · Where to invest"), "vagas": VAGAS_PAINEL,
               "opcoes": [VIS[k] for k in ["medidor", "kpi_receita", "barras_loja", "tabela_prod", "kpi_yoy", "linha_mes", "kpi_ticket"]],
               "solucao": {"k1": KPIS, "k2": KPIS, "k3": KPIS, "principal": "linha_mes", "lado": "barras_loja", "detalhe": "tabela_prod"},
               "ok": P("Números no topo, tendência e comparação por loja no meio, detalhe embaixo.", "Numbers at the top, trend and per-store comparison in the middle, detail at the bottom.")}
l_painel_caso = {
    "id": "painel-e-variacao-do-caso", "mundo": "12", "tipo": "licao", "minutos": 6, "quem": Q_OWL,
    "titulo": P("Painel e análise de variação", "Dashboard and variance analysis"),
    "seo": {"slug": "painel-e-analise-de-variacao-caso-bi",
            "titulo": P("Painel de vendas e análise de variação num caso de BI (aula grátis)", "Sales dashboard and variance analysis in a BI case (free lesson)"),
            "descricao": P("Monte o painel da decisão e explique a variação da receita com volume, preço e mix, numa ponte que fecha. Caso prático de BI, grátis e do zero.",
                           "Build the decision dashboard and explain the revenue change with volume, price and mix, in a bridge that closes. A practical BI case, free and from zero.")},
    "cartoes": [
        cartao(P("Com o modelo e as medidas prontos, falta o **painel** que a diretoria vai abrir e a **ponte** que explica por que a receita do segundo trimestre mudou.", "With the model and measures ready, what's left is the **dashboard** the board will open and the **bridge** that explains why second-quarter revenue changed."),
               titulo=P("Mostrar e explicar", "Show and explain")),
        cartao(P("No 2º trimestre, a Mercúrio vendeu **12.000** unidades (eram 10.000), subiu o preço do livro (R$ 40 → 42) e do café (R$ 6 → 6,50), mas o mix mudou: proporcionalmente, **menos livros** (os caros) e **mais café**.",
                 "In Q2, Mercúrio sold **12,000** units (up from 10,000), raised the price of books ($40 → 42) and coffee ($6 → 6.50), but the mix changed: proportionally, **fewer books** (the pricey ones) and **more coffee**."),
               titulo=P("O trimestre", "The quarter"),
               bancada=dados(tabela(P("Rede Mercúrio: 2º trimestre", "Rede Mercúrio: Q2"),
                                    [col("prod", "Produto", "Product"), col("u25", "Unid. 2025", "Units 2025", "num"), col("p25", "Preço 2025", "Price 2025", "moeda"), col("u26", "Unid. 2026", "Units 2026", "num"), col("p26", "Preço 2026", "Price 2026", "moeda")],
                                    [[P("Livros", "Books"), 2000, 40, 1800, 42], [P("Café", "Coffee"), 8000, 6, 10200, 6.5]]))),
    ],
    "exercicios": [
        banc(P("Monte o painel da Rede Mercúrio.", "Build Rede Mercúrio's dashboard."), PAINEL_MERC,
             pistas(("Pirâmide invertida.", "Inverted pyramid."), ("O medidor fica de fora.", "The gauge stays out."),
                    ("Demonstração: topo = **três cartões**; centro = **linha** e **barras por loja**; embaixo = **tabela**.", "Walkthrough: top = **three cards**; middle = **line** and **bars by store**; bottom = **table**.")),
             P("Painel da decisão montado.", "Decision dashboard built.")),
        banc(P("Feche a ponte da receita do 2º trimestre: 128.000 → 141.900. Preço médio de 2025 = R$ 12,80; mix de 2025 = 20% livros, 80% café.", "Close the Q2 revenue bridge: 128,000 → 141,900. 2025 average price = $12.80; 2025 mix = 20% books, 80% coffee."),
             ponte((P("Receita T2 2025", "Revenue Q2 2025"), 128000), (P("Receita T2 2026", "Revenue Q2 2026"), 141900), [
                 ("vol", E_VOL, 25600, P("(12.000 − 10.000) × R$ 12,80.", "(12,000 − 10,000) × $12.80."), False),
                 ("preco", E_PRECO, 8700, P("Livros: 2 × 1.800 = 3.600; café: 0,50 × 10.200 = 5.100.", "Books: 2 × 1,800 = 3,600; coffee: 0.50 × 10,200 = 5,100."), False),
                 ("mix", E_MIX, -20400, P("Com o mix antigo, seriam 2.400 livros e 9.600 cafés. Foram 1.800 e 10.200: −600 × 40 + 600 × 6.", "At the old mix, it would be 2,400 books and 9,600 coffees. It was 1,800 and 10,200: −600 × 40 + 600 × 6."), False)],
                   P("128.000 + 25.600 + 8.700 − 20.400 = 141.900.", "128,000 + 25,600 + 8,700 − 20,400 = 141,900."), titulo=P("Ponte da receita da Rede Mercúrio", "Rede Mercúrio revenue bridge")),
             pistas(("Volume: unidades a mais × preço médio antigo.", "Volume: extra units × old average price."), ("Mix: compare 2.400/9.600 com 1.800/10.200.", "Mix: compare 2,400/9,600 with 1,800/10,200."),
                    ("Demonstração: volume **25.600**, preço **8.700**, mix **−20.400**.", "Walkthrough: volume **25,600**, price **8,700**, mix **−20,400**.")),
             P("Volume puxou; o mix contra os livros comeu quase tudo.", "Volume drove it; the mix against books ate almost all of it.")),
        esc(P("O que a ponte diz para a decisão da Mercúrio?", "What does the bridge say about Mercúrio's decision?"), [
            op("A rede atrai mais gente (volume), mas vende proporcionalmente menos livros: a decisão precisa olhar onde os livros caíram", "The network draws more people (volume), but sells proportionally fewer books: the decision must look at where books fell", True,
               "A pergunta seguinte é segmentar a queda dos livros.", "The next question is to segment the books drop."),
            op("Está tudo ótimo: a receita subiu, o volume cresceu e, por isso, qualquer uma das duas opções de investimento vai dar certo", "Everything is great: revenue rose, volume grew and, because of that, either one of the two investment options is going to work", False, "O mix de −20.400 é um sinal grande.", "The −20,400 mix is a big signal."),
            op("O aumento de preço foi o problema", "The price rise was the problem", False, "O preço somou +8.700.", "Price added +8,700.")],
            pistas(("Qual degrau é negativo e grande?", "Which step is negative and big?"), ("O mix: menos livros.", "The mix: fewer books."),
                   ("Demonstração: **volume bom, mix ruim**: segmentar os livros.", "Walkthrough: **good volume, bad mix**: segment books.")),
            P("A ponte aponta a próxima pergunta.", "The bridge points to the next question.")),
    ],
    "diario": P("Painel da decisão + ponte que fecha: **volume +25.600, preço +8.700, mix −20.400**. Próximo passo: segmentar os livros.", "Decision dashboard + closing bridge: **volume +25,600, price +8,700, mix −20,400**. Next step: segment books."),
}

SEG_MERC = {"tipo": "segmentar", "formato": "num",
            "total": {"rot": P("Livros vendidos na Rede Mercúrio, T2 2025 → T2 2026", "Books sold at Rede Mercúrio, Q2 2025 → Q2 2026"), "antes": 2000, "depois": 1800},
            "dims": [
                {"id": "loja", "nome": P("loja", "store"), "partes": [{"nome": "Centro", "antes": 800, "depois": 790}, {"nome": "Porto", "antes": 700, "depois": 690}, {"nome": "Serra", "antes": 500, "depois": 320}],
                 "fb": P("A Serra perdeu 180 dos 200 livros: −36%. As outras lojas ficaram estáveis.", "Serra lost 180 of the 200 books: −36%. The other stores stayed stable.")},
                {"id": "canal", "nome": P("canal", "channel"), "partes": [{"nome": P("Loja", "Store"), "antes": 1500, "depois": 1350}, {"nome": P("Site", "Website"), "antes": 500, "depois": 450}],
                 "fb": P("Loja e site caem 10% cada: espalhado.", "Store and website fall 10% each: spread out.")},
                {"id": "genero", "nome": P("gênero", "genre"), "partes": [{"nome": P("Ficção", "Fiction"), "antes": 1200, "depois": 1080}, {"nome": P("Não ficção", "Non-fiction"), "antes": 800, "depois": 720}],
                 "fb": P("Os dois gêneros caem 10%: espalhado.", "Both genres fall 10%: spread out.")}],
            "certa": "loja"}

l_defender = {
    "id": "defender-a-decisao", "mundo": "12", "tipo": "licao", "minutos": 6, "quem": Q_OWL,
    "titulo": P("Defender a decisão para a diretoria", "Defending the decision to the board"),
    "seo": {"slug": "apresentar-analise-de-dados-para-diretoria",
            "titulo": P("Como defender uma decisão com dados para a diretoria (aula grátis)", "How to defend a data-driven decision to the board (free lesson)"),
            "descricao": P("Da causa à recomendação: segmente a queda, escolha a ação, antecipe as objeções e escreva a nota executiva. O fechamento do caso de BI, grátis.",
                           "From cause to recommendation: segment the drop, choose the action, anticipate objections and write the executive note. The BI case's finale, free.")},
    "cartoes": [
        cartao(P("Hora de responder ao Sr. Otávio: **loja nova ou reforma da Serra?** Primeiro, achar onde os livros caíram. Depois, a recomendação, com evidência e riscos.", "Time to answer Mr Otávio: **new store or refurbishing Serra?** First, find where books fell. Then, the recommendation, with evidence and risks."),
               titulo=P("A reunião", "The meeting")),
        cartao(P("Uma diretoria sempre faz **objeções**. Eu me preparo para as três mais comuns: “e se for passageiro?”, “quanto custa?” e “como vamos saber se deu certo?”.",
                 "A board always raises **objections**. I prepare for the three most common: “what if it's temporary?”, “how much does it cost?” and “how will we know it worked?”."),
               titulo=P("As objeções", "The objections"), quem=Q_OTAVIO),
    ],
    "exercicios": [
        banc(P("Abra a queda dos livros e ache onde ela se concentra.", "Break down the books drop and find where it concentrates."), SEG_MERC,
             pistas(("Abra por loja, canal e gênero.", "Break down by store, channel and genre."), ("Qual pedaço explica quase todo o −200?", "Which piece explains almost all of the −200?"),
                    ("Demonstração: **por loja**, a Serra perde 180.", "Walkthrough: **by store**, Serra loses 180.")),
             P("A queda dos livros é da Serra.", "The books drop is Serra's.")),
        esc(P("Qual é a recomendação para a Rede Mercúrio?", "What's the recommendation for Rede Mercúrio?"), [
            op("Reformar a Serra primeiro: ela concentra a queda dos livros (−36%); medir os livros da Serra mês a mês e só depois avaliar a loja nova", "Refurbish Serra first: it concentrates the books drop (−36%); measure Serra's books month by month and only then assess the new store", True,
               "Ação ligada à causa, com métrica e sequência.", "Action tied to the cause, with a metric and a sequence."),
            op("Abrir a quarta loja agora, enquanto a rede cresce: uma loja nova traz mais receita total, e a Serra pode ser avaliada depois, com calma", "Open the fourth store now, while the network is growing: a new store brings more total revenue, and Serra can be assessed later, without rushing it", False, "Abre loja nova com um problema sem resolver na Serra.", "It opens a new store with an unsolved problem at Serra."),
            op("Fechar a Serra", "Close Serra", False, "A Serra ainda faz 21% da receita; a queda tem causa localizada.", "Serra still makes 21% of revenue; the drop has a localised cause.")],
            pistas(("Onde a causa está?", "Where's the cause?"), ("A ação deve atacar a causa e ter métrica.", "The action should attack the cause and have a metric."),
                    ("Demonstração: **reforma da Serra**, medida pelos livros da Serra.", "Walkthrough: **refurbish Serra**, measured by Serra's books.")),
            P("Decisão defendida com causa e métrica.", "A decision defended with cause and metric.")),
        banc(P("Ligue cada objeção da diretoria à resposta preparada.", "Match each board objection to the prepared answer."),
             classificar([
                 (P("“E se a queda da Serra for passageira?”", "“What if Serra's drop is temporary?”"), "dados", P("Responda com a série: a queda vem há um trimestre inteiro.", "Answer with the series: the drop has lasted a whole quarter.")),
                 (P("“Quanto custa e quanto volta?”", "“How much does it cost and how much comes back?”"), "custo", None),
                 (P("“Como saber se deu certo?”", "“How will we know it worked?”"), "metrica", None),
             ], [("dados", P("Série de três meses com a queda", "Three-month series showing the drop")), ("custo", P("Custo da reforma contra a receita recuperável", "Refurbishment cost against recoverable revenue")),
                 ("metrica", P("Livros da Serra por mês, com meta de voltar a 500 por trimestre", "Serra's books per month, targeting a return to 500 per quarter"))]),
             pistas(("Cada objeção pede um tipo de evidência.", "Each objection calls for a type of evidence."), ("Passageira → série; custo → conta; deu certo → métrica.", "Temporary → series; cost → maths; worked → metric."),
                    ("Demonstração: **passageira → série; custo → custo × retorno; deu certo → livros da Serra por mês**.", "Walkthrough: **temporary → series; cost → cost × return; worked → Serra's books per month**.")),
             P("Objeção antecipada é objeção respondida.", "An anticipated objection is an answered objection.")),
    ],
    "diario": P("Defender a decisão: **causa** (segmentar), **recomendação** com métrica e **objeções** respondidas com evidência.", "Defending the decision: **cause** (segment), **recommendation** with a metric and **objections** answered with evidence."),
}

# ---------- PROJETO FINAL (GDD): Distribuidora Andrômeda ----------
T_AND = tabela(P("Vendas da Distribuidora Andrômeda", "Distribuidora Andrômeda sales"),
               [col("reg", "Região", "Region"), col("cat", "Categoria", "Category"), col("un", "Unidades", "Units", "num"), col("preco", "Preço", "Price", "moeda")],
               [["Norte", P("Cadernos", "Notebooks"), 100, 10], ["Norte", P("Canetas", "Pens"), 400, 2], ["Sul", P("Cadernos", "Notebooks"), 300, 10],
                ["Sul", P("Canetas", "Pens"), 200, 2], ["Leste", P("Cadernos", "Notebooks"), 50, 10], ["Leste", P("Canetas", "Pens"), 500, 2]])
PCT_REG = {"div": [REC, {"calc": REC, "todas": ["reg"]}]}
SEG_AND = {"tipo": "segmentar", "formato": "num",
           "total": {"rot": P("Clientes ativos da Andrômeda, T1 → T2 2026", "Andrômeda active customers, Q1 → Q2 2026"), "antes": 240, "depois": 210},
           "dims": [
               {"id": "regiao", "nome": P("região", "region"), "partes": [{"nome": "Norte", "antes": 80, "depois": 70}, {"nome": "Sul", "antes": 100, "depois": 88}, {"nome": "Leste", "antes": 60, "depois": 52}],
                "fb": P("As três regiões caem uns 12%: espalhado.", "All three regions fall about 12%: spread out.")},
               {"id": "canal", "nome": P("canal", "channel"), "partes": [{"nome": P("Vendedor", "Sales rep"), "antes": 160, "depois": 158}, {"nome": P("Portal on-line", "Online portal"), "antes": 80, "depois": 52}],
                "fb": P("O portal perdeu 28 dos 30 clientes: −35%. Os vendedores mantiveram a carteira.", "The portal lost 28 of the 30 customers: −35%. Sales reps kept their accounts.")},
               {"id": "porte", "nome": P("porte do cliente", "customer size"), "partes": [{"nome": P("Pequeno", "Small"), "antes": 140, "depois": 122}, {"nome": P("Grande", "Large"), "antes": 100, "depois": 88}],
                "fb": P("Pequenos e grandes caem uns 12%: espalhado.", "Small and large both fall about 12%: spread out.")}],
           "certa": "canal"}
PAINEL_AND = {"tipo": "painel", "titulo": P("Distribuidora Andrômeda · Performance comercial", "Distribuidora Andrômeda · Sales performance"), "vagas": VAGAS_PAINEL,
              "opcoes": [VIS[k] for k in ["kpi_ticket", "rosca3d", "tabela_prod", "kpi_receita", "barras_loja", "linha_mes", "kpi_yoy"]],
              "solucao": {"k1": KPIS, "k2": KPIS, "k3": KPIS, "principal": "linha_mes", "lado": "barras_loja", "detalhe": "tabela_prod"},
              "ok": P("Painel de performance pronto: resumo, tendência, comparação e detalhe.", "Performance dashboard ready: summary, trend, comparison and detail.")}


def rub(ex, dim, essencial=None):
    ex["rubrica"] = dim
    if essencial:
        ex["essencial"] = essencial
    return ex


projeto = {
    "id": "projeto-final-painel-comercial", "mundo": "12", "tipo": "projeto", "minutos": 15, "quem": Q_OWL,
    "titulo": P("Projeto final: o painel da Distribuidora Andrômeda", "Final project: Distribuidora Andrômeda's dashboard"),
    "cartoes": [cartao(P("A Distribuidora Andrômeda pediu um **painel de performance comercial** com dicionário, esquema estrela, análise de variação e nota executiva. "
               "Você faz tudo sozinha agora: a rubrica do observatório avalia **Compreensão (20%)**, **Aplicação (30%)**, **Transferência (30%)** e **Justificativa (20%)**. "
               "Para passar: **80%** e todos os critérios essenciais. Acertar de primeira vale 1; com duas pistas, 0,75; errar ou ver a demonstração, 0. Se não passar, você refaz.",
               "Distribuidora Andrômeda asked for a **sales performance dashboard** with a dictionary, star schema, variance analysis and executive note. "
               "You do it all on your own now: the observatory's rubric scores **Understanding (20%)**, **Application (30%)**, **Transfer (30%)** and **Justification (20%)**. "
               "To pass: **80%** and every essential criterion. Right first time scores 1; with two hints, 0.75; a mistake or the walkthrough, 0. If you don't pass, you redo it."),
                        titulo=P("O pedido da Andrômeda", "Andrômeda's request"), bancada=dados(T_AND))],
    "exercicios": [
        rub(esc(P("A diretora da Andrômeda diz: “quero um painel com tudo das vendas”. Qual pergunta você leva para ela?", "Andrômeda's director says: “I want a dashboard with everything about sales”. Which question do you bring her?"), [
            op("Que decisão comercial o painel vai apoiar este trimestre: onde pôr esforço de venda (região, canal ou categoria)?", "Which sales decision will the dashboard support this quarter: where to put sales effort (region, channel or category)?", True,
               "A pergunta nasce da decisão.", "The question is born from the decision."),
            op("Quantos gráficos cabem na tela?", "How many charts fit on the screen?", False, "Formato antes da pergunta.", "Format before the question."),
            op("Nenhuma: fazer o painel com tudo e ver o que ela usa", "None: build the everything-dashboard and see what she uses", False, "O painel com tudo é o pedido vago do Mundo 01.", "The everything-dashboard is World 01's vague request.")],
            pistas(("Mundo 01: que decisão esse número muda?", "World 01: which decision does this number change?"), ("Procure a pergunta ligada a uma ação.", "Look for the question tied to an action."),
                   ("Demonstração: **“que decisão comercial o painel apoia?”**.", "Walkthrough: **“which sales decision does the dashboard support?”**.")),
            P("Pergunta de negócio definida.", "Business question defined.")),
            "compreensao", P("Pergunta de negócio ligada a uma decisão", "Business question tied to a decision")),
        rub(esc(P("Qual ficha vai para o **dicionário** como “Receita”?", "Which entry goes in the **dictionary** as “Revenue”?"), [
            op("Soma de unidades × preço por linha de venda, sem devoluções, por região e mês; dono: Comercial; atualiza todo dia às 6h", "Sum of units × price per sales row, excluding returns, by region and month; owner: Sales; refreshed daily at 6 am", True,
               "Fórmula, filtro, grão, dono e atualização.", "Formula, filter, grain, owner and refresh."),
            op("O dinheiro que entra", "The money coming in", False, "Vago demais: cada área conta de um jeito.", "Too vague: each department counts differently."),
            op("SUM(Unidades) × SUM(Preço)", "SUM(Units) × SUM(Price)", False, "Multiplica totais: o erro do Mundo 07.", "It multiplies totals: World 07's mistake.")],
            pistas(("Mundo 11: o que a ficha precisa ter?", "World 11: what must the entry have?"), ("Fórmula certa (linha a linha), grão, filtro, dono, atualização.", "The right formula (row by row), grain, filter, owner, refresh."),
                   ("Demonstração: **unidades × preço por linha, sem devoluções, região e mês, Comercial, 6h**.", "Walkthrough: **units × price per row, no returns, region and month, Sales, 6 am**.")),
            P("Definição publicada.", "Definition published.")),
            "compreensao"),
        rub(banc(P("Monte o esquema estrela: cada coluna é **fato** ou **dimensão**?", "Build the star schema: is each column a **fact** or a **dimension**?"),
                 classificar([
                     (P("Unidades vendidas", "Units sold"), "fato", None), (P("Região do cliente", "Customer region"), "dim", None),
                     (P("Preço praticado", "Price charged"), "fato", None), (P("Categoria do produto", "Product category"), "dim", None),
                     (P("Data da venda (ligada ao calendário)", "Sale date (linked to the calendar)"), "dim", P("A data liga o fato à dimensão Calendário.", "The date links the fact to the Calendar dimension.")),
                     (P("Canal (vendedor ou portal)", "Channel (sales rep or portal)"), "dim", None),
                 ], FATO_DIM),
                 pistas(("Números do acontecimento → fato.", "Event numbers → fact."), ("Quem, o quê, onde, quando → dimensões.", "Who, what, where, when → dimensions."),
                        ("Demonstração: **fato** = unidades, preço. **Dimensões** = região, categoria, data, canal.", "Walkthrough: **fact** = units, price. **Dimensions** = region, category, date, channel.")),
                 P("Estrela montada.", "Star built.")),
            "aplicacao", P("Esquema estrela com fato e dimensões", "Star schema with fact and dimensions")),
        rub(banc(P("Crie a medida **% da receita** de cada região (precisa dar certo em todas as linhas e no total).", "Create the **% of revenue** measure for each region (it must be right on every row and in the total)."),
                 dax(T_AND, "reg", P("% da receita", "% of revenue"), PCT_REG, [
                     (P("DIVIDE([Receita], [Receita])", "DIVIDE([Revenue], [Revenue])"), {"div": [REC, REC]}, P("Dá 100% em toda linha.", "It gives 100% on every row.")),
                     (P("DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Região])))", "DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Region])))"), PCT_REG, P("Norte 27%, Sul 51%, Leste 22%.", "Norte 27%, Sul 51%, Leste 22%.")),
                     (P("DIVIDE(SUM(Vendas[Unidades]), CALCULATE(SUM(Vendas[Unidades]), ALL(Vendas[Região])))", "DIVIDE(SUM(Sales[Units]), CALCULATE(SUM(Sales[Units]), ALL(Sales[Region])))"),
                      {"div": [{"f": "SOMA", "c": "un"}, {"calc": {"f": "SOMA", "c": "un"}, "todas": ["reg"]}]}, P("Participação em unidades: caneta de R$ 2 pesa igual a caderno de R$ 10.", "Share in units: a $2 pen weighs the same as a $10 notebook.")),
                 ], fixas=[FIXA_REC], formato="pct"),
                 pistas(("Numerador: receita da linha. Denominador: receita sem filtro de região.", "Numerator: the row's revenue. Denominator: revenue without the region filter."), ("CALCULATE com ALL(Região).", "CALCULATE with ALL(Region)."),
                        ("Demonstração: **DIVIDE([Receita], CALCULATE([Receita], ALL(Vendas[Região])))**.", "Walkthrough: **DIVIDE([Revenue], CALCULATE([Revenue], ALL(Sales[Region])))**.")),
                 P("Medida certa em todos os contextos.", "Measure right in every context.")),
            "aplicacao", P("Medida certa em todos os filtros", "Measure right in every filter")),
        rub(banc(P("Monte o painel de performance comercial.", "Build the sales performance dashboard."), PAINEL_AND,
                 pistas(("Pirâmide invertida.", "Inverted pyramid."), ("Rosca 3D distorce.", "The 3D donut distorts."),
                        ("Demonstração: topo = **três cartões**; centro = **linha** e **barras**; embaixo = **tabela**.", "Walkthrough: top = **three cards**; middle = **line** and **bars**; bottom = **table**.")),
                 P("Painel no ar.", "Dashboard live.")),
            "aplicacao"),
        rub(banc(P("Explique a variação da receita: 16.000 (2025) → 19.000 (2026). Preço médio de 2025 = R$ 4; mix de 2025 = 25% cadernos, 75% canetas. Cadernos: 1.000 → 1.000 un., R$ 10 → 11. Canetas: 3.000 → 4.000 un., R$ 2.", "Explain the revenue change: 16,000 (2025) → 19,000 (2026). 2025 average price = $4; 2025 mix = 25% notebooks, 75% pens. Notebooks: 1,000 → 1,000 units, $10 → 11. Pens: 3,000 → 4,000 units, $2."),
                 ponte((R25, 16000), (R26, 19000), [
                     ("vol", E_VOL, 4000, P("(5.000 − 4.000) × R$ 4.", "(5,000 − 4,000) × $4."), False),
                     ("preco", E_PRECO, 1000, P("Só cadernos mudaram: R$ 1 × 1.000.", "Only notebooks changed: $1 × 1,000."), False),
                     ("mix", E_MIX, -2000, P("Com o mix antigo, 5.000 seriam 1.250 cadernos e 3.750 canetas: −250 × 10 + 250 × 2.", "At the old mix, 5,000 would be 1,250 notebooks and 3,750 pens: −250 × 10 + 250 × 2."), False)],
                       P("16.000 + 4.000 + 1.000 − 2.000 = 19.000. Fecha.", "16,000 + 4,000 + 1,000 − 2,000 = 19,000. It closes."), titulo=P("Ponte da receita da Andrômeda", "Andrômeda revenue bridge")),
                 pistas(("Volume com o preço médio antigo; preço com o volume novo.", "Volume at the old average price; price at the new volume."), ("Mix: compare 1.250/3.750 com 1.000/4.000.", "Mix: compare 1,250/3,750 with 1,000/4,000."),
                        ("Demonstração: volume **4.000**, preço **1.000**, mix **−2.000**.", "Walkthrough: volume **4,000**, price **1,000**, mix **−2,000**.")),
                 P("Ponte fechada.", "Bridge closed.")),
            "transferencia", P("Ponte de variação que fecha", "A variance bridge that closes")),
        rub(banc(P("Os clientes ativos caíram de 240 para 210. Ache onde a queda se concentra.", "Active customers fell from 240 to 210. Find where the drop concentrates."), SEG_AND,
                 pistas(("Abra por região, canal e porte.", "Break down by region, channel and size."), ("Procure o pedaço que explica quase todo o −30.", "Look for the piece that explains almost all of the −30."),
                        ("Demonstração: **por canal**, o portal perde 28.", "Walkthrough: **by channel**, the portal loses 28.")),
                 P("A queda é do portal.", "The drop is the portal's.")),
            "transferencia"),
        rub(num(P("Qual o crescimento da receita, ano contra ano (16.000 → 19.000), em %? Uma casa decimal.", "What's the year-over-year revenue growth (16,000 → 19,000), in %? One decimal place."), 18.8,
                pistas(("19.000 ÷ 16.000 − 1.", "19,000 ÷ 16,000 − 1."), ("= 0,1875.", "= 0.1875."), ("Demonstração: **18,8%**.", "Walkthrough: **18.8%**.")),
                P("+18,8% contra o mesmo período.", "+18.8% against the same period."), tol=0.1, unidade="%"),
            "transferencia"),
        rub(esc(P("Qual **nota executiva** vai para a diretora?", "Which **executive note** goes to the director?"), [
            op("Receita +18,8%, puxada por volume (+4.000), mas o mix pende para canetas (−2.000) e o portal perdeu 35% dos clientes. Recomendação: time digital corrige o portal em 30 dias, medindo clientes ativos do portal. Limite: só dois trimestres de dados.",
               "Revenue +18.8%, driven by volume (+4,000), but the mix leans toward pens (−2,000) and the portal lost 35% of its customers. Recommendation: the digital team fixes the portal in 30 days, measuring portal active customers. Limit: only two quarters of data.", True,
               "Mensagem, evidência, recomendação com dono, prazo e métrica, e o limite.", "Message, evidence, a recommendation with owner, deadline and metric, and the limit."),
            op("A receita subiu 18,8%. Parabéns a todos.", "Revenue rose 18.8%. Congratulations everyone.", False, "Esconde o mix e a queda do portal.", "It hides the mix and the portal drop."),
            op("Segue em anexo o painel com todos os números.", "Attached is the dashboard with all the numbers.", False, "Sem mensagem nem recomendação.", "No message and no recommendation.")],
            pistas(("Mundo 10: mensagem, evidência, recomendação, riscos.", "World 10: message, evidence, recommendation, risks."), ("A recomendação tem dono, prazo e métrica? Diz o limite?", "Does the recommendation have an owner, deadline and metric? Does it state the limit?"),
                   ("Demonstração: a nota com **+18,8%, ponte, portal, ação em 30 dias e limite**.", "Walkthrough: the note with **+18.8%, bridge, portal, 30-day action and limit**.")),
            P("Nota executiva entregue.", "Executive note delivered.")),
            "justificativa", P("Nota executiva com recomendação e limites", "Executive note with recommendation and limits")),
        rub(esc(P("A diretora pergunta: “posso confiar que o portal é a causa?”. O que você responde?", "The director asks: “can I trust that the portal is the cause?”. What do you answer?"), [
            op("É a causa mais provável (28 dos 30 clientes perdidos estão lá), mas não está provada; o conserto em 30 dias funciona como teste", "It's the most likely cause (28 of the 30 lost customers are there), but it isn't proven; the 30-day fix works as a test", True,
               "Evidência forte, limite dito e um jeito de confirmar.", "Strong evidence, the limit stated and a way to confirm it."),
            op("Sim, 100% de certeza", "Yes, 100% certain", False, "Dado observado mostra associação, não prova.", "Observed data shows association, not proof."),
            op("Não dá para saber nada: sem falar com cada um dos 30 clientes perdidos, qualquer causa é chute, então é melhor nem agir", "Nothing can be known: without talking to each one of the 30 lost customers, any cause is a guess, so it's better not to act at all", False, "A concentração no portal é uma evidência forte.", "The concentration in the portal is strong evidence.")],
            pistas(("Concentração prova a causa?", "Does concentration prove the cause?"), ("Diga a força da evidência e como testar.", "State the strength of the evidence and how to test it."),
                   ("Demonstração: **provável, não provado; o conserto é o teste**.", "Walkthrough: **likely, not proven; the fix is the test**.")),
            P("Justificativa com limites: o projeto está completo.", "Justification with limits: the project is complete.")),
            "justificativa"),
    ],
    "diario": P("Projeto final: **pergunta**, **dicionário**, **estrela**, **medidas**, **painel**, **ponte**, **segmentação** e **nota executiva** com limites, avaliados pela rubrica.", "Final project: **question**, **dictionary**, **star**, **measures**, **dashboard**, **bridge**, **segmentation** and an **executive note** with limits, scored by the rubric."),
}

ABERTURAS_09_12 = {
    "09": P("Prever é comparar com o simples primeiro. Linha de base, estação, cenários e o tamanho do erro: a previsão chega à diretoria com os seus limites.",
            "Forecasting means comparing with the simple first. Baseline, season, scenarios and the size of the error: the forecast reaches the board with its limits."),
    "10": P("Os números já falam; agora você conta a história. Mensagem em uma frase, a causa achada por segmentação, a recomendação e a síntese executiva.",
            "The numbers already speak; now you tell the story. A one-sentence message, the cause found by segmentation, the recommendation and the executive summary."),
    "11": P("Um número só vale se todo mundo confia nele. Dicionário, linhagem, segurança por linha e qualidade: o observatório põe ordem na casa.",
            "A number is only worth something if everyone trusts it. Dictionary, lineage, row-level security and quality: the observatory puts the house in order."),
    "12": P("A última constelação. A Rede Mercúrio precisa decidir onde investir, e depois vem o projeto final: o painel da Distribuidora Andrômeda, avaliado pela rubrica do observatório.",
            "The last constellation. Rede Mercúrio needs to decide where to invest, and then comes the final project: Distribuidora Andrômeda's dashboard, scored by the observatory's rubric."),
}
LICOES_09_12 = {"09": [l_base, l_sazonal, l_cenarios, l_erro], "10": [l_mensagem, l_segmentar, l_recomendacao, l_sintese],
                "11": [l_dicionario, l_linhagem, l_rls, l_qualidade], "12": [l_caso, l_modelo_caso, l_painel_caso, l_defender]}
DESAFIOS_09_12 = {"09": d_forecast, "10": d_story, "11": d_govern, "12": projeto}

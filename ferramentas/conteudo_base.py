"""Owl.bi · peças comuns do conteúdo (usadas por gerar_conteudo.py e pelos arquivos de cada lote de mundos)."""


def P(pt, en):
    return {"pt": pt, "en": en}


def op(pt, en, ok=False, fb_pt="", fb_en=""):
    o = {"texto": P(pt, en), "ok": ok}
    if fb_pt:
        o["fb"] = P(fb_pt, fb_en)
    return o


def cartao(texto, titulo=None, quem=None, termo=None, formula=None, bancada=None):
    c = {"texto": texto}
    if titulo:
        c["titulo"] = titulo
    if quem:
        c["quem"] = quem
    if termo:
        c["termo"] = {"termo": termo[0], "def": termo[1]}
    if formula:
        c["formula"] = formula
    if bancada:
        c["bancada"] = bancada
    return c


def esc(pergunta, opcoes, pistas, explica, quem=None, formula=None, bancada=None):
    e = {"tipo": "escolha", "pergunta": pergunta, "opcoes": opcoes, "pistas": pistas, "explicacao": explica}
    if quem:
        e["quem"] = quem
    if formula:
        e["formula"] = formula
    if bancada:
        e["ver"] = bancada
    return e


def num(pergunta, valor, pistas, explica, erros=(), tol=0, unidade=None, quem=None, formula=None, bancada=None):
    e = {"tipo": "numero", "pergunta": pergunta, "valor": valor, "tol": tol, "erros": list(erros), "pistas": pistas, "explicacao": explica}
    if unidade:
        e["unidade"] = unidade
    if quem:
        e["quem"] = quem
    if formula:
        e["formula"] = formula
    if bancada:
        e["ver"] = bancada
    return e


def banc(pergunta, bancada, pistas, explica, previsao=None, quem=None):
    e = {"tipo": "bancada", "pergunta": pergunta, "bancada": bancada, "pistas": pistas, "explicacao": explica}
    if previsao:
        e["previsao"] = previsao
    if quem:
        e["quem"] = quem
    return e


def prev(pergunta, opcoes, certa, explica):
    return {"pergunta": pergunta, "opcoes": opcoes, "certa": certa, "explica": explica}


def erro(valor, pt, en):
    return {"valor": valor, "fb": P(pt, en)}


def pistas(a, b, c):
    """Três degraus: pergunta orientadora, exemplo parcial e demonstração comentada (a última conta como resposta)."""
    return [P(*a), P(*b), P(*c)]


def col(id_, pt, en, tipo="texto"):
    return {"id": id_, "pt": pt, "en": en, "tipo": tipo}


def tabela(nome, colunas, linhas, **kw):
    d = {"tabela": nome, "colunas": colunas, "linhas": linhas}
    d.update({k: v for k, v in kw.items() if v is not None})
    return d


def dados(t, legenda=None):
    return {"tipo": "dados", **t, **({"legenda": legenda} if legenda else {})}


def classificar(itens, categorias):
    """itens: [(texto, id_da_categoria_certa, fb)]; categorias: [(id, texto)]"""
    return {"tipo": "classificar", "categorias": [{"id": c, "texto": t} for c, t in categorias],
            "itens": [{"texto": t, "certa": c, **({"fb": fb} if fb else {})} for t, c, fb in itens]}


def ordenar(cartoes, embaralho):
    return {"tipo": "ordenar", "cartoes": [{"texto": c} for c in cartoes], "embaralho": embaralho}


def tab_(nome_pt, nome_en, cols, nome_curto=None):
    return P(nome_pt, nome_en)


Q_OWL, Q_LIA, Q_OTAVIO = "owl", "lia", "otavio"
SIM_NAO = [("ajuda", P("Ajuda a decidir", "Helps decide")), ("nao", P("Não muda a decisão", "Doesn't change the decision"))]
VAIDADE = [("vaidade", P("Vaidade", "Vanity")), ("acao", P("Acionável", "Actionable"))]
FATO_DIM = [("fato", P("Fato", "Fact")), ("dim", P("Dimensão", "Dimension"))]

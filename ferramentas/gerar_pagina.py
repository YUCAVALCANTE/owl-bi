#!/usr/bin/env python3
"""Gera index.html (o jogo, no endereço raiz, como no Coral.py e no Silk.web) e as imagens vetoriais
img/icone.svg e img/favicon.svg do Owl.bi. A ementa (ementa/index.html) é gerada por scripts/gerar.py.

Uso:
  python3 ferramentas/gerar_pagina.py             # regrava os arquivos
  python3 ferramentas/gerar_pagina.py --conferir  # falha se algum estiver desatualizado (CI)
"""
import html, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import arte  # noqa: E402

RAIZ = os.path.dirname(AQUI)
URL = "https://yucavalcante.com/owl-bi/"
TITULO = "Curso de BI grátis: Power BI, modelagem e métricas · Owl.bi"
DESC = ("Curso de Business Intelligence grátis, do zero e jogando: pergunta de negócio, árvore de métricas, chaves e "
        "duplicatas, modelo estrela (fato e dimensão) e medidas que não enganam. Serve para Power BI, Looker e Tableau.")
OG_ALT = "A Owl, uma coruja-buraqueira, no parapeito de um observatório sob o céu gravado de um atlas celeste antigo."
SUPABASE = "https://mssudkzjvzbbdnlwnxso.supabase.co"
VERSAO = "2"


def e(s):
    return html.escape(s, quote=True)


def mundos():
    return json.load(open(os.path.join(RAIZ, "conteudo", "mundos.json"), encoding="utf-8"))["mundos"]


def json_ld():
    secoes = [{"@type": "Syllabus", "name": f"Mundo {m['numero']}: {m['titulo']['pt']}", "description": m["competencia"]["pt"]}
              for m in mundos()]
    dado = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": "Curso de BI grátis do zero · Owl.bi",
        "description": ("Aprenda Business Intelligence e modelagem de dados jogando: pergunta de negócio, KPIs e árvore de "
                        "métricas, chaves, granularidade e duplicatas, modelo estrela com fatos e dimensões, medidas e "
                        "contexto de filtro, até inteligência de tempo, painéis, DAX e storytelling. 12 mundos, PT e EN."),
        "url": URL,
        "inLanguage": ["pt-BR", "en"],
        "isAccessibleForFree": True,
        "educationalLevel": "Iniciante",
        "teaches": ["Business Intelligence", "Power BI", "Modelagem de dados", "Modelo estrela", "Tabela fato",
                    "Tabela dimensão", "Granularidade", "KPI", "Árvore de métricas", "Métrica de vaidade", "Medidas DAX",
                    "Contexto de filtro", "Contagem distinta", "Qualidade de dados"],
        "image": URL + "img/capa.png",
        "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
        "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
        "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT36H"},
        "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
        "syllabusSections": secoes,
    }
    return json.dumps(dado, ensure_ascii=False, indent=1)


def bloco_seo():
    """Texto de verdade no HTML do jogo, antes do JavaScript (para quem busca e para quem está sem JavaScript)."""
    itens, aulas = [], []
    for m in mundos():
        if m.get("jogavel"):
            itens.append(f'      <li><strong>Mundo {m["numero"]} · {e(m["titulo"]["pt"])}</strong>: {e(m["competencia"]["pt"])}</li>')
        else:
            itens.append(f'      <li>Mundo {m["numero"]} · {e(m["titulo"]["pt"])} (em breve): {e(m["competencia"]["pt"])}</li>')
        for mid in m.get("licoes", []):
            seo = json.load(open(os.path.join(RAIZ, "conteudo", "licoes", mid + ".json"), encoding="utf-8"))["seo"]
            aulas.append(f'      <li><a href="aulas/{seo["slug"]}/">{e(seo["titulo"]["pt"].split(":")[0])}</a></li>')
    return f'''    <h1>Owl.bi: curso de Business Intelligence grátis, jogando</h1>
    <p>Aprenda BI e modelagem de dados no Observatório Mercúrio, com a coruja Owl: transformar um pedido vago numa pergunta de negócio, separar métrica de vaidade de indicador, montar a árvore de métricas, achar a chave de uma tabela, caçar duplicatas, desenhar o modelo estrela (fato no centro, dimensões em volta) e escrever medidas que continuam certas em qualquer filtro. Gratuito, open source, em português e inglês, e serve para Power BI, Looker e Tableau. Abrindo o observatório…</p>
    <h2>Para quem é</h2>
    <p>Para quem usa planilhas e quer começar em BI, ou já monta painéis e quer entender modelagem de verdade. A primeira lição leva dois minutos e não pede nenhum conhecimento antes.</p>
    <h2>Os 12 mundos</h2>
    <ol>
{chr(10).join(itens)}
    </ol>
    <h2>Aulas abertas</h2>
    <ul>
{chr(10).join(aulas)}
    </ul>
    <p><a href="ementa/">Ver a ementa completa / See the full syllabus</a></p>
    <noscript><p>O jogo precisa de JavaScript ligado. / The game needs JavaScript enabled.</p></noscript>'''


def jogo():
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; connect-src 'self' {SUPABASE} https://*.goatcounter.com; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{TITULO}</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#121829">
<meta name="color-scheme" content="dark light">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
<link rel="icon" href="img/icone.svg" type="image/svg+xml">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="Owl.bi · curso de BI grátis, jogando">
<meta property="og:description" content="Business Intelligence do zero, jogando: pergunta de negócio, árvore de métricas, modelo estrela e medidas que não enganam. Grátis, open source e bilíngue.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/capa.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fontes/dm-serif-display-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/ibm-plex-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/jogo.css?v={VERSAO}">
<link rel="stylesheet" href="css/atlas.css?v={VERSAO}">
<link rel="modulepreload" href="js/jogo/app.js">
<script type="application/ld+json">
{json_ld()}
</script>
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<svg class="simbolos" width="0" height="0" aria-hidden="true" focusable="false"><defs>
    {arte.simbolos()}
    {arte.glifos_simbolos()}
    {arte.visuais_simbolos()}
    {arte.icone_simbolo()}
</defs></svg>
<template id="tpl-owl"><svg viewBox="0 0 240 240">{arte.owl("owl", "v")}</svg></template>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="envelope carregando">
{bloco_seo()}
  </div>
</main>
<div id="anuncio" class="visualmente-oculto" aria-live="polite"></div>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''


def main():
    alvos = {
        "index.html": jogo(),
        os.path.join("img", "icone.svg"): arte.ICONE,
        os.path.join("img", "favicon.svg"): arte.ICONE,
        os.path.join("conteudo", "arte", "mascote.svg"): arte.cena_ementa() + "\n",
        **{os.path.join("conteudo", "arte", f"{k}.svg"): v for k, v in arte.rostos_ementa().items()},
    }
    conferir = "--conferir" in sys.argv
    falhou = False
    for rel, saida in alvos.items():
        alvo = os.path.join(RAIZ, rel)
        if conferir:
            atual = open(alvo, encoding="utf-8").read() if os.path.exists(alvo) else ""
            if atual != saida:
                print(f"{rel} está desatualizado: rode python3 ferramentas/gerar_pagina.py")
                falhou = True
            continue
        os.makedirs(os.path.dirname(alvo) or RAIZ, exist_ok=True)
        with open(alvo, "w", encoding="utf-8") as f:
            f.write(saida)
        print(f"{rel} gerado")
    if conferir:
        if falhou:
            sys.exit(1)
        print("jogo e imagens em dia")


if __name__ == "__main__":
    main()

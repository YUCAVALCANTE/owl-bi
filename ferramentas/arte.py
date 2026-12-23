"""Arte do Owl.bi em SVG, desenhada à mão em código (sem imagens externas).

Owl (coruja-orelhuda caramelo, analista-chefe do Observatório Mercúrio), Lia (morceguinha aprendiz que ama gráfico
bonito) e Sr. Otávio (jabuti, diretor e mentor de campo), na paleta do jogo: noite #121829, painel #1A2238,
ouro #E6B347, creme #F4EAD6 e ciano #6CC3D5. Estética do GDD: infografia editorial, painéis modulares, azul profundo.
Usado por gerar_pagina.py (jogo) e gerar_aulas.py.
"""

NOITE = "#121829"
OURO = "#E6B347"
TINTA = "#1B1A26"

# Owl: penas caramelo com sombra castanha, peito creme com chevrons, disco facial claro com aro escuro


def owl(classe="owl", com_id="", raiz=""):
    """A Owl (viewBox 0 0 240 240): coruja-buraqueira (Athene cunicularia), gravada como num atlas celeste (gravura.py).
    As camadas são imagens prontas de atlas.py, então mexer a cabeça e as asas não custa nada ao navegador. Partes animáveis:
    .owl-corpo (respira), .owl-asa (a1, a2), .owl-cabeca (gira), .pupilas (seguem o ponteiro), .palp (pisca), .owl-sobrancelha."""
    ident = f' id="{com_id}"' if com_id else ""

    def camada(nome, extra=""):
        return f'<image href="{raiz}img/atlas/owl-{nome}.webp" x="0" y="0" width="240" height="246"{extra}/>'
    pupila = "".join(f'<circle cx="{x}" cy="92" r="6" fill="#17131A"/><circle cx="{x + 2.4}" cy="89.4" r="2.1" fill="#fff"/>' for x in (99, 141))
    return f'''<g class="{classe}"{ident}>
  <ellipse class="sombra-chao" cx="120" cy="241" rx="42" ry="4" fill="{TINTA}" opacity=".35"/>
  <g class="owl-corpo">{camada("corpo")}
    <g class="owl-asa a1">{camada("asa")}</g>
    <g class="owl-asa a2">{camada("asa", ' transform="translate(240 0) scale(-1 1)"')}</g>
  </g>
  <g class="owl-cabeca"><g transform="translate(0 7)">{camada("cabeca")}
    <g class="owl-olhos"><g class="pupilas">{pupila}</g>
      <g class="palpebras" fill="#CDA976"><rect class="palp" x="85" y="78" width="28" height="0" rx="4"/><rect class="palp" x="127" y="78" width="28" height="0" rx="4"/></g></g>
    <g class="owl-sobrancelha">{camada("sobrancelha")}</g>
  </g></g>
</g>'''


def lia(raiz=""):
    """Lia, morceguinha-beija-flor aprendiz (viewBox 0 0 120 120)."""
    return f'<image class="lia" href="{raiz}img/atlas/lia.webp" x="0" y="0" width="120" height="120"/>'


def otavio(raiz=""):
    """Sr. Otávio, jabuti-piranga diretor (viewBox 0 0 120 120)."""
    return f'<image class="otavio" href="{raiz}img/atlas/otavio.webp" x="0" y="0" width="120" height="120"/>'


def retrato_owl():
    return f'''<svg x="4" y="6" width="112" height="112" viewBox="52 30 136 136"><use href="#owl" width="240" height="240"/></svg>'''


def simbolos():
    """<symbol> para reutilizar com <use>: a Owl inteira e os retratos redondos dos três personagens."""
    def moldura(qid, fundo, borda, miolo):
        return (f'<symbol id="retrato-{qid}" viewBox="0 0 120 120"><circle cx="60" cy="60" r="57" fill="{fundo}" stroke="{borda}" stroke-width="2.5"/>'
                f'<clipPath id="corte-retrato-{qid}"><circle cx="60" cy="60" r="55.5"/></clipPath><g clip-path="url(#corte-retrato-{qid})">{miolo}</g></symbol>')
    return "\n    ".join([
        f'<symbol id="owl" viewBox="0 0 240 240">{owl()}</symbol>',
        moldura("owl", "#22305A", OURO, retrato_owl()),
        moldura("lia", "#2B2550", "#9C8BD0", f'<svg x="4" y="8" width="112" height="112" viewBox="0 0 120 120">{lia()}</svg>'),
        moldura("otavio", "#26324A", "#D9906B", f'<svg x="4" y="8" width="112" height="112" viewBox="0 0 120 120">{otavio()}</svg>'),
    ])


def _icone():
    """Ícone do app: o rosto da Owl em gravura, sob três estrelas ligadas."""
    import gravura as gr
    import re
    miolo = gr.owl_cabeca() + gr.owl_sobrancelha() + "".join(f'<circle cx="{x}" cy="92" r="6.4" fill="#17131A"/><circle cx="{x + 2.6}" cy="89.2" r="2.4" fill="#fff"/>' for x in (99, 141))
    hach = "".join(re.findall(r'<pattern id="h-tinta".*?</pattern>', gr.DEFS))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<defs>{hach}</defs>
<rect width="64" height="64" rx="14" fill="{NOITE}"/>
<path d="M-6 22A60 60 0 0 0 70 22M-6 40A78 78 0 0 0 70 40" fill="none" stroke="{OURO}" stroke-width=".8" stroke-opacity=".5"/>
<path d="M9 13L22 7L38 9L54 5" fill="none" stroke="{OURO}" stroke-width="1" stroke-opacity=".8"/><circle cx="9" cy="13" r="1.8" fill="#FFF3CF"/><circle cx="22" cy="7" r="1.5" fill="#FFF3CF"/><circle cx="38" cy="9" r="1.5" fill="#FFF3CF"/><circle cx="54" cy="5" r="2" fill="#FFF3CF"/>
<g transform="translate(-22 -5.500) scale(.45)">{miolo}</g>
</svg>
'''


ICONE = _icone()

# Glifos dos mundos (32x32, traço currentColor): constelações e instrumentos de cada parte do observatório
GLIFOS = {
    "01": '<circle cx="16" cy="16" r="11"/><circle cx="16" cy="16" r="6"/><circle cx="16" cy="16" r="1.6" fill="currentColor"/><path d="M16 2v4M16 26v4M2 16h4M26 16h4"/>',
    "02": '<rect x="4" y="6" width="24" height="20" rx="2"/><path d="M4 12h24M4 19h24M13 6v20"/><path d="M18 15.5h6" stroke-width="3"/>',
    "03": '<circle cx="16" cy="16" r="3.4" fill="currentColor"/><circle cx="16" cy="4.5" r="2"/><circle cx="27" cy="12" r="2"/><circle cx="23" cy="26" r="2"/><circle cx="9" cy="26" r="2"/><circle cx="5" cy="12" r="2"/><path d="M16 12.6V6.5M19.2 15l5.9-2.3M18 18.8l3.9 5.4M14 18.8l-3.9 5.4M12.8 15L6.9 12.7"/>',
    "04": '<path d="M24 6H8l9 10-9 10h16"/>',
    "05": '<rect x="4" y="6" width="24" height="22" rx="2"/><path d="M4 12h24M10 3v6M22 3v6"/><path d="M9 17h3M15 17h3M21 17h3M9 22h3M15 22h3" />',
    "06": '<rect x="3" y="5" width="26" height="22" rx="2"/><path d="M8 22v-5M13 22v-9M18 22v-7"/><circle cx="24" cy="12" r="3"/>',
    "07": '<path d="M5 24c4 0 4-16 8-16s2 8 6 8 3-8 8-8"/><path d="M4 28h24"/>',
    "08": '<path d="M4 26V12h6v14M13 26V6h6v20M22 26V16h6v10"/>',
    "09": '<path d="M4 24l7-6 6 4 11-12"/><path d="M17 22l11-6" stroke-dasharray="2 3"/><path d="M28 10v6h-6"/>',
    "10": '<path d="M6 6h20v14H14l-6 6v-6H6z"/><path d="M10 11h12M10 15h8"/>',
    "11": '<path d="M16 3l11 4v8c0 7-5 12-11 14C10 27 5 22 5 15V7z"/><path d="M11 16l4 4 7-8"/>',
    "12": '<path d="M16 3l3.6 7.4 8.1 1.2-5.9 5.7 1.4 8.1L16 21.6l-7.2 3.8 1.4-8.1-5.9-5.7 8.1-1.2z"/>',
}


def glifos_simbolos():
    return "\n    ".join(f'<symbol id="g{n}" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</g></symbol>' for n, d in GLIFOS.items())


# ícones dos visuais de painel (bancadas painel e grafico): 24 x 24, traço da cor do texto
VISUAIS = {
    "barras": '<path d="M4 20V11M10 20V5M16 20V14M21 20H3"/>',
    "linha": '<path d="M3 17l5-6 4 3 7-8M3 21h18"/>',
    "pizza": '<path d="M12 3a9 9 0 1 0 9 9h-9z"/><path d="M15 3.5A9 9 0 0 1 20.5 9H15z"/>',
    "cartao": '<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M7 14V10M11 14v-2M15 14V9"/>',
    "tabela": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3 10h18M3 14.5h18M9 5v14"/>',
    "cascata": '<path d="M4 20V8M8 8v4M12 12v-3M16 9v6M20 20V15M3 20h18"/>',
    "mapa": '<path d="M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2z"/><path d="M9 4v14M15 6v14"/>',
    "rosca3d": '<ellipse cx="12" cy="10" rx="9" ry="5"/><path d="M3 10v4c0 2.8 4 5 9 5s9-2.2 9-5v-4"/><ellipse cx="12" cy="10" rx="3.5" ry="2"/>',
    "medidor": '<path d="M4 17a8 8 0 1 1 16 0"/><path d="M12 17l4-6"/>',
    "segmentador": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9h10M7 13h6M7 17h8"/><circle cx="17.5" cy="13" r="1.2"/>',
    "texto": '<path d="M5 6h14M5 10h14M5 14h9M5 18h11"/>',
}


def visuais_simbolos():
    return "\n    ".join(f'<symbol id="vis-{k}" viewBox="0 0 24 24"><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{d}</g></symbol>' for k, d in VISUAIS.items())


def icone_simbolo():
    corpo = ICONE.split("\n", 1)[1].rsplit("</svg>", 1)[0]
    return f'<symbol id="icone-app" viewBox="0 0 64 64">{corpo}</symbol>'


def cena_ementa(raiz="../"):
    """Cena do topo da ementa: um medalhão do atlas, com a Owl no parapeito e a constelação Noctua no céu."""
    from gravura import FIGURAS
    _, e, l = FIGURAS["12"]
    ligas = "".join(f'<path d="M{e[a][0]} {e[a][1]}L{e[b][0]} {e[b][1]}" stroke="#FFF3CF" stroke-opacity=".6" stroke-width="1"/>' for a, b in l)
    furos = "".join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#FFF3CF"/>' for x, y in e)
    return f'''<svg viewBox="0 0 440 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="owl-t"><title id="owl-t">Owl, uma coruja-buraqueira, no parapeito do observatório sob o céu de um atlas celeste antigo</title>
<defs><clipPath id="corte-e"><circle cx="220" cy="200" r="190"/></clipPath></defs>
<circle cx="220" cy="200" r="196" fill="none" stroke="{OURO}" stroke-width="2" opacity=".7"/><circle cx="220" cy="200" r="203" fill="none" stroke="{OURO}" stroke-width="7" stroke-dasharray="1.5 9" opacity=".45"/>
<g clip-path="url(#corte-e)"><image href="{raiz}img/atlas/ceu-cel.webp" x="10" y="-420" width="420" height="756"/>
<g transform="translate(316 118) scale(1.15)"><image href="{raiz}img/atlas/figura-12.webp" x="-64" y="-64" width="128" height="128"/>{ligas}{furos}</g></g>
<svg x="60" y="24" width="248" height="248" viewBox="0 0 240 240" overflow="visible">{owl("owl", "e", raiz)}</svg>
</svg>'''


def rostos_ementa(raiz="../"):
    """Os três retratos da ementa."""
    def r(fundo, borda, cid, miolo):
        return (f'<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><clipPath id="{cid}"><circle cx="60" cy="60" r="55.5"/></clipPath>'
                f'<circle cx="60" cy="60" r="57" fill="{fundo}" stroke="{borda}" stroke-width="2.5"/><g clip-path="url(#{cid})">{miolo}</g></svg>\n')
    return {
        "p-owl": r("#22305A", OURO, "c-r1", f'<svg x="4" y="6" width="112" height="112" viewBox="52 30 136 136">{owl(raiz=raiz)}</svg>'),
        "p-aprendiz": r("#2B2550", "#9C8BD0", "c-r2", f'<svg x="4" y="8" width="112" height="112" viewBox="0 0 120 120">{lia(raiz)}</svg>'),
        "p-mentor": r("#26324A", "#D9906B", "c-r3", f'<svg x="4" y="2" width="112" height="112" viewBox="0 0 120 120">{otavio(raiz)}</svg>'),
    }

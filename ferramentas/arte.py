"""Arte do Owl.bi em SVG, desenhada à mão em código (sem imagens externas).

Owl (coruja-orelhuda caramelo, analista-chefe do Observatório Mercúrio), Lia (morceguinha aprendiz que ama gráfico
bonito) e Sr. Otávio (jabuti, diretor e mentor de campo), na paleta do jogo: noite #121829, painel #1A2238,
ouro #E6B347, creme #F4EAD6 e ciano #6CC3D5. Estética do GDD: infografia editorial, painéis modulares, azul profundo.
Usado por gerar_pagina.py (jogo) e gerar_aulas.py.
"""

NOITE = "#121829"
PAINEL = "#1A2238"
OURO = "#E6B347"
OURO_ESC = "#B9862A"
CREME = "#F4EAD6"
CIANO = "#6CC3D5"
TINTA = "#1B1A26"

# Owl: penas caramelo com sombra castanha, peito creme com chevrons, disco facial claro com aro escuro
CARAMELO = "#B9814F"
CARAMELO_CLARO = "#D29A63"
CASTANHO = "#7A4B2A"
CASTANHO_ESC = "#5A3520"
PEITO = "#F1DDB6"
DISCO = "#F6E6C4"
IRIS = "#F2A33A"
IRIS_ESC = "#D9701C"
PES = "#E9B44C"
LENCO = "#24396A"
ROSA = "#E9967A"


def owl(classe="owl", com_id=""):
    """A coruja inteira (viewBox 0 0 240 240), pousada num corrimão de latão, com um lenço azul e o broche de estrela
    do observatório. Partes animáveis: .owl-corpo (respira), .owl-cabeca (inclina e gira), .owl-tufo (t1, t2),
    .owl-olhos .pupilas (seguem o ponteiro), .palp (piscar), .owl-asa (a1, a2: abre e bate), .owl-sobrancelha."""
    ident = f' id="{com_id}"' if com_id else ""
    # chevrons do peito (fileiras alternadas)
    chevs = []
    for k, (y, xs) in enumerate([(150, (108, 132)), (163, (99, 120, 141)), (176, (106, 128)), (189, (98, 120, 142)), (201, (109, 131))]):
        for x in xs:
            chevs.append(f'M{x - 5} {y}q5 4.5 10 0')
    chev = "".join(chevs)
    return f'''<g class="{classe}"{ident}>
  <ellipse class="sombra-chao" cx="120" cy="229" rx="70" ry="6" fill="{TINTA}" opacity=".28"/>
  <g class="owl-corpo">
    <g class="owl-asa a1">
      <path d="M78 128C56 140 50 178 62 208C68 220 82 222 90 212C84 190 84 160 92 136Z" fill="{CASTANHO}"/>
      <path d="M74 150C68 168 68 190 74 206M82 140C76 160 76 186 82 210" stroke="{CASTANHO_ESC}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>
      <path d="M64 176l10 2M63 190l11 1M66 203l10-1" stroke="{CARAMELO_CLARO}" stroke-width="3" stroke-linecap="round" opacity=".65"/>
    </g>
    <g class="owl-asa a2">
      <path d="M162 128C184 140 190 178 178 208C172 220 158 222 150 212C156 190 156 160 148 136Z" fill="{CASTANHO}"/>
      <path d="M166 150C172 168 172 190 166 206M158 140C164 160 164 186 158 210" stroke="{CASTANHO_ESC}" stroke-width="3" stroke-linecap="round" fill="none" opacity=".7"/>
      <path d="M176 176l-10 2M177 190l-11 1M174 203l-10-1" stroke="{CARAMELO_CLARO}" stroke-width="3" stroke-linecap="round" opacity=".65"/>
    </g>
    <path d="M120 112C86 112 72 146 74 178C76 206 94 222 120 222S164 206 166 178C168 146 154 112 120 112Z" fill="{CARAMELO}"/>
    <path d="M150 124C162 140 168 162 164 184C160 204 148 216 130 220C150 206 158 186 158 164C158 150 155 136 150 124Z" fill="{CASTANHO}" opacity=".35"/>
    <path d="M84 150q5 4 10 0M80 166q5 4 10 0M82 184q5 4 10 0M146 150q5 4 10 0M150 166q5 4 10 0M148 184q5 4 10 0" stroke="{CASTANHO}" stroke-width="2.4" stroke-linecap="round" fill="none" opacity=".55"/>
    <path d="M120 136C98 136 90 160 92 184C94 204 104 214 120 214S146 204 148 184C150 160 142 136 120 136Z" fill="{PEITO}"/>
    <path d="{chev}" stroke="{CASTANHO}" stroke-width="2.6" stroke-linecap="round" fill="none" opacity=".75"/>
    <g class="owl-lenco">
      <path d="M88 130C104 142 136 142 152 130L150 142C134 152 106 152 90 142Z" fill="{LENCO}"/>
      <path d="M110 146L104 168L118 158Z M130 146L136 168L122 158Z" fill="{LENCO}"/>
      <path d="M120 140l3.2 6.6 7.2.9-5.3 5 1.4 7.1-6.5-3.5-6.5 3.5 1.4-7.1-5.3-5 7.2-.9z" fill="{OURO}" stroke="{OURO_ESC}" stroke-width="1.2" stroke-linejoin="round"/>
    </g>
  </g>
  <g class="owl-pes" fill="{PES}" stroke="{OURO_ESC}" stroke-width="1.4">
    <path d="M100 214c-4 8-6 12-4 16h5l2-8 2 8h5l2-8 2 8h5c2-4 0-8-4-16z"/>
    <path d="M140 214c4 8 6 12 4 16h-5l-2-8-2 8h-5l-2-8-2 8h-5c-2-4 0-8 4-16z"/>
  </g>
  <g class="owl-cabeca">
    <g class="owl-tufo t1"><path d="M70 66C62 44 64 26 70 14C78 30 90 44 98 58Z" fill="{CARAMELO}"/><path d="M72 56C68 42 69 30 72 22M80 56C77 46 77 38 78 32" stroke="{CASTANHO}" stroke-width="2.6" stroke-linecap="round" fill="none"/></g>
    <g class="owl-tufo t2"><path d="M170 66C178 44 176 26 170 14C162 30 150 44 142 58Z" fill="{CARAMELO}"/><path d="M168 56C172 42 171 30 168 22M160 56C163 46 163 38 162 32" stroke="{CASTANHO}" stroke-width="2.6" stroke-linecap="round" fill="none"/></g>
    <path d="M120 38C80 38 58 60 58 90C58 120 84 140 120 140S182 120 182 90C182 60 160 38 120 38Z" fill="{CARAMELO}"/>
    <path d="M166 56C178 70 182 90 176 108C170 124 156 134 140 138C160 124 170 106 170 88C170 76 168 66 166 56Z" fill="{CASTANHO}" opacity=".3"/>
    <path d="M108 48l3 3 3-3M126 48l3 3 3-3M117 44l3 3 3-3M98 54l2.6 2.6 2.6-2.6M137 54l2.6 2.6 2.6-2.6" stroke="{CASTANHO}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" fill="none" opacity=".7"/>
    <path d="M84 50C96 42 108 40 118 40" stroke="{CARAMELO_CLARO}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".8"/>
    <path d="M120 66C112 54 94 52 82 60C68 70 66 92 74 106C82 120 102 126 114 118C118 116 120 112 120 112C120 112 122 116 126 118C138 126 158 120 166 106C174 92 172 70 158 60C146 52 128 54 120 66Z" fill="{CASTANHO}"/>
    <path d="M120 70C112 60 97 58 87 65C76 73 74 91 80 103C87 115 103 120 113 113C117 110 120 106 120 106C120 106 123 110 127 113C137 120 153 115 160 103C166 91 164 73 153 65C143 58 128 60 120 70Z" fill="{DISCO}"/>
    <g class="owl-olhos">
      <circle cx="99" cy="88" r="17" fill="#FFF7E4"/><circle cx="141" cy="88" r="17" fill="#FFF7E4"/>
      <g class="pupilas">
        <circle cx="99" cy="89" r="13" fill="url(#owl-iris)"/><circle cx="141" cy="89" r="13" fill="url(#owl-iris)"/>
        <circle cx="99" cy="90" r="7.4" fill="{TINTA}"/><circle cx="141" cy="90" r="7.4" fill="{TINTA}"/>
        <circle cx="103.5" cy="84.5" r="3.6" fill="#fff"/><circle cx="145.5" cy="84.5" r="3.6" fill="#fff"/>
        <circle cx="95.5" cy="94" r="1.6" fill="#fff" opacity=".8"/><circle cx="137.5" cy="94" r="1.6" fill="#fff" opacity=".8"/>
      </g>
      <circle cx="99" cy="88" r="17" fill="none" stroke="{CASTANHO_ESC}" stroke-width="2.4"/><circle cx="141" cy="88" r="17" fill="none" stroke="{CASTANHO_ESC}" stroke-width="2.4"/>
      <g class="palpebras" fill="{CARAMELO}"><rect class="palp" x="81" y="70" width="36" height="0" rx="4"/><rect class="palp" x="123" y="70" width="36" height="0" rx="4"/></g>
    </g>
    <g class="owl-sobrancelha"><path d="M80 70C88 62 102 62 112 70" stroke="{DISCO}" stroke-width="5" stroke-linecap="round" fill="none"/><path d="M128 70C138 62 152 62 160 70" stroke="{DISCO}" stroke-width="5" stroke-linecap="round" fill="none"/></g>
    <path d="M114 104C116 100 124 100 126 104L121.5 116C121 117.5 119 117.5 118.5 116Z" fill="#4A3A2E"/>
    <path d="M116 104.5C118 102.6 122 102.6 124 104.5" stroke="#8A7563" stroke-width="1.6" stroke-linecap="round" fill="none"/>
    <ellipse cx="82" cy="110" rx="7" ry="4" fill="{ROSA}" opacity=".45"/><ellipse cx="158" cy="110" rx="7" ry="4" fill="{ROSA}" opacity=".45"/>
  </g>
</g>'''


def defs_owl():
    return f'''<radialGradient id="owl-iris" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#FFD27A"/><stop offset=".55" stop-color="{IRIS}"/><stop offset="1" stop-color="{IRIS_ESC}"/></radialGradient>'''


def lia():
    """Lia, morceguinha aprendiz (viewBox 0 0 120 120): orelhas grandes, asinhas e um mini gráfico de barras."""
    return f'''<g class="lia">
  <path d="M10 92C14 70 26 64 40 72C36 60 44 52 52 60L60 98L68 60C76 52 84 60 80 72C94 64 106 70 110 92C100 86 92 90 88 98C82 92 74 94 70 102H50C46 94 38 92 32 98C28 90 20 86 10 92Z" fill="#5B4B86"/>
  <path d="M40 72L48 96M80 72L72 96" stroke="#3E3266" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M36 50L30 16L56 38Z" fill="#7A69A8"/><path d="M39 44L36 25L50 38Z" fill="#E9A3B8"/>
  <path d="M84 50L90 16L64 38Z" fill="#7A69A8"/><path d="M81 44L84 25L70 38Z" fill="#E9A3B8"/>
  <ellipse cx="60" cy="62" rx="28" ry="26" fill="#7A69A8"/>
  <ellipse cx="60" cy="72" rx="16" ry="11" fill="#C9BCE6"/>
  <circle cx="49" cy="58" r="8" fill="#fff"/><circle cx="71" cy="58" r="8" fill="#fff"/>
  <circle cx="50" cy="59.5" r="5" fill="{TINTA}"/><circle cx="72" cy="59.5" r="5" fill="{TINTA}"/>
  <circle cx="52" cy="57" r="1.8" fill="#fff"/><circle cx="74" cy="57" r="1.8" fill="#fff"/>
  <path d="M56 70Q60 74 64 70" stroke="{TINTA}" stroke-width="2" stroke-linecap="round" fill="none"/>
  <path d="M57.5 71.5l1 3 1.5-3M60.5 71.5l1.5 3 1-3" fill="#fff"/>
  <ellipse cx="42" cy="68" rx="5" ry="3" fill="#E9A3B8" opacity=".75"/><ellipse cx="78" cy="68" rx="5" ry="3" fill="#E9A3B8" opacity=".75"/>
  <rect x="78" y="86" width="26" height="20" rx="3" fill="{CREME}" stroke="{TINTA}" stroke-width="1.6"/>
  <path d="M83 101v-4M89 101v-7M95 101v-10M100 101v-6" stroke="{CIANO}" stroke-width="3" stroke-linecap="round"/>
</g>'''


def otavio():
    """Sr. Otávio, jabuti diretor (viewBox 0 0 120 120): casco hexagonal, óculos redondos e gravata."""
    return f'''<g class="otavio">
  <path d="M30 112C30 96 42 86 60 86S90 96 90 112Z" fill="#3A4466"/>
  <path d="M52 88L60 104L68 88Z" fill="{CREME}"/><path d="M57 92L60 108L63 92Z" fill="#D9906B"/>
  <path d="M22 86C22 60 40 46 60 46S98 60 98 86Z" fill="#7C8A4A"/>
  <path d="M60 50L72 58V72L60 80L48 72V58Z M34 64L46 60L48 72L40 82L28 80Z M86 64L74 60L72 72L80 82L92 80Z" fill="#A3AE63" stroke="#56612E" stroke-width="2"/>
  <path d="M50 52C50 60 54 66 60 66S70 60 70 52Z" fill="#8F9A5C"/>
  <path d="M53 58Q60 61 67 58M54 62Q60 64.5 66 62" stroke="#6B7540" stroke-width="1.6" stroke-linecap="round" fill="none"/>
  <path d="M40 40C40 26 49 20 60 20S80 26 80 40C80 50 72 56 60 56S40 50 40 40Z" fill="#A4AE6E"/>
  <path d="M52 25l3 2.5M60 23v3.2M68 25l-3 2.5M47 30l3 1.5M73 30l-3 1.5" stroke="#6B7540" stroke-width="1.8" stroke-linecap="round"/>
  <g fill="none" stroke="{TINTA}" stroke-width="2.2"><circle cx="52" cy="40" r="6"/><circle cx="68" cy="40" r="6"/><path d="M58 40h4"/></g>
  <circle cx="52" cy="41" r="2.2" fill="{TINTA}"/><circle cx="68" cy="41" r="2.2" fill="{TINTA}"/>
  <path d="M50 49Q60 53 70 49" stroke="{TINTA}" stroke-width="2" stroke-linecap="round" fill="none"/>
  <ellipse cx="45" cy="46" rx="3.6" ry="2.2" fill="{ROSA}" opacity=".5"/><ellipse cx="75" cy="46" rx="3.6" ry="2.2" fill="{ROSA}" opacity=".5"/>
</g>'''


def retrato_owl():
    return f'''<svg x="4" y="6" width="112" height="112" viewBox="52 16 136 136"><use href="#owl" width="240" height="240"/></svg>'''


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


# Ícone do app: o rosto da Owl sobre o céu noturno, com três barras douradas
ICONE = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<defs>{defs_owl()}</defs>
<rect width="64" height="64" rx="14" fill="{NOITE}"/>
<circle cx="50" cy="12" r="1.2" fill="{CREME}"/><circle cx="10" cy="16" r="1" fill="{CREME}" opacity=".7"/><circle cx="56" cy="30" r=".9" fill="{CREME}" opacity=".6"/>
<path d="M10 56V46M16 56V40M48 56V42M54 56V36" stroke="{OURO}" stroke-width="4" stroke-linecap="round" opacity=".85"/>
<svg x="6" y="4" width="52" height="52" viewBox="56 10 128 128">{owl(classe="owl-icone")}</svg>
</svg>
'''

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


def cena_ementa():
    """Cena do topo da ementa: a Owl do jogo pousada sobre um gráfico de barras, num círculo de céu com uma constelação."""
    estrelas = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREME}" opacity="{o}"/>' for x, y, r, o in [
        (96, 92, 1.6, .8), (150, 60, 1.2, .6), (318, 70, 1.4, .7), (360, 132, 1.1, .5), (80, 190, 1.2, .5), (372, 230, 1.5, .7),
        (120, 140, 1, .5), (262, 48, 1.1, .6), (300, 170, 1, .45), (60, 260, 1.3, .55)])
    constel = [(250, 96), (290, 118), (330, 104), (318, 150)]
    linhas = "".join(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{OURO}" stroke-width="1.6" opacity=".75"/>' for a, b in zip(constel, constel[1:]))
    pontos = "".join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#FFF1C2"/>' for x, y in constel)
    barras = "".join(f'<rect x="{x}" y="{y}" width="34" height="{330 - y}" rx="5" fill="{c}"/>' for x, y, c in [
        (128, 276, CIANO), (172, 246, "#9C8BD0"), (216, 262, CIANO), (260, 226, OURO)])
    return f'''<svg viewBox="0 0 440 420" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="owl-t"><title id="owl-t">Owl, a coruja analista de cachecol azul, pousada sobre um gráfico de barras numa noite estrelada</title>
<defs>{defs_owl()}<radialGradient id="ceu-e" cx="50%" cy="35%" r="65%"><stop offset="0" stop-color="#2C3A6E"/><stop offset=".7" stop-color="#1B2547"/><stop offset="1" stop-color="{NOITE}"/></radialGradient>
<clipPath id="corte-e"><circle cx="220" cy="200" r="190"/></clipPath></defs>
<circle cx="220" cy="200" r="194" fill="none" stroke="{OURO}" stroke-width="2" opacity=".55"/>
<g clip-path="url(#corte-e)"><rect width="440" height="420" fill="url(#ceu-e)"/>{estrelas}{linhas}{pontos}
<circle cx="110" cy="110" r="22" fill="{CREME}"/><circle cx="121" cy="102" r="20" fill="#24305A"/>
<path d="M20 330H420V420H20Z" fill="#0E1428"/><path d="M110 330H310" stroke="{OURO}" stroke-width="3" stroke-linecap="round"/>{barras}</g>
<svg x="190" y="92" width="150" height="150" viewBox="0 0 240 240">{owl("owl", "e")}</svg>
</svg>'''

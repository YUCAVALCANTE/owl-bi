"""Gravura de atlas celeste: a técnica da arte do Owl.bi.

Como nos cartões de astronomia do século 19 (Urania's Mirror, de 1824): linhas de cobre com hachuras, tinta aplicada à mão
e as estrelas furadas no papel, para a luz passar. Aqui o papel é azul-noite e a linha é dourada.
"""
import math
import random

C = dict(noite='#121829', azul='#1C2747', anil='#2B3C6B', ouro='#E2B75A', claro='#F6E3B0', petroleo='#3F7F88', ferrugem='#B8623F',
         umbra='#7B5434', umbra2='#573820', bege='#CDA976', creme='#F3E6C8', oliva='#8A9150', oliva2='#5E6636', malva='#8C7098', malva2='#5F4A6E', tinta='#17131A')


def _hachura(nome, cor, passo, ang, w):
    return (f'<pattern id="h-{nome}" width="{passo}" height="{passo}" patternUnits="userSpaceOnUse" patternTransform="rotate({ang})">'
            f'<path d="M0 {passo / 2}H{passo}" stroke="{cor}" stroke-width="{w}"/></pattern>')


DEFS = ('<filter id="buril" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="4" result="r"/>'
        '<feDisplacementMap in="SourceGraphic" in2="r" scale="1.3" xChannelSelector="R" yChannelSelector="G"/></filter>'
        '<radialGradient id="luz"><stop offset="0" stop-color="#FFF3CF"/><stop offset=".25" stop-color="#F6D98C" stop-opacity=".75"/><stop offset="1" stop-color="#F0C76A" stop-opacity="0"/></radialGradient>'
        + _hachura('leve', C['claro'], 3.4, -38, .55) + _hachura('densa', C['claro'], 2.1, -38, .6) + _hachura('cruz', C['claro'], 2.6, 48, .5)
        + _hachura('tinta', C['tinta'], 2.4, -38, .75) + _hachura('tinta2', C['tinta'], 2.8, 52, .6) + _hachura('chao', C['ouro'], 3.2, -8, .55) + _hachura('chao2', C['ouro'], 2.4, 24, .55))


def n(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def fig(d, cor='anil', op=.62, hach='leve', w=1.5, linha='ouro', extra=''):
    """Uma forma gravada: tinta à mão, hachura por dentro e contorno de buril."""
    h = f'<path d="{d}" fill="url(#h-{hach})" opacity=".55"{extra}/>' if hach else ''
    return f'<path d="{d}" fill="{C.get(cor, cor)}" fill-opacity="{op}"{extra}/>{h}<path d="{d}" fill="none" stroke="{C.get(linha, linha)}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def som(d, hach='densa', op=.8):
    return f'<path d="{d}" fill="url(#h-{hach})" opacity="{op}"/>'


def tr(d, cor='ouro', w=1.1, op=1):
    return f'<path d="{d}" fill="none" stroke="{C.get(cor, cor)}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>'


def g(t, *c):
    return f'<g transform="{t}">{"".join(c)}</g>'


def buril(*c):
    return f'<g filter="url(#buril)">{"".join(c)}</g>'


def el(x, y, r, ry=None):
    ry = ry or r
    return f'M{n(x - r)} {n(y)}a{n(r)} {n(ry)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(ry)} 0 1 0 {n(-2 * r)} 0Z'


def ret(x, y, w, h):
    return f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}Z'


# ---------- as 12 figuras do céu (caixa de -60 a 60) e as estrelas furadas em cada uma ----------
FIGURAS = {}


def figura(num, estrelas, ligas):
    def reg(f):
        FIGURAS[num] = (f, estrelas, ligas)
        return f
    return reg


@figura('01', [(0, -44), (-24, -20), (24, -20), (0, 6), (-26, 38), (26, 38)], [(0, 1), (0, 2), (1, 4), (2, 5), (1, 3), (3, 2)])
def lanterna():
    """A lanterna: iluminar o caminho antes de andar."""
    return (tr('M-15-30C-15-58 15-58 15-30', w=2) + fig('M-24-20L-14-32H14L24-20Z', 'ferrugem') + fig('M-22-20H22L26 38H-26Z', '#4A4524', .7, None) + f'<circle cx="0" cy="12" r="26" fill="url(#luz)"/>'
            + fig('M0-10C12 4 12 22 0 26C-12 22-12 4 0-10Z', '#F0B24A', .95, None, 1.2, 'claro') + tr('M0 4C4 12 4 18 0 22', 'ferrugem', 1.6) + tr('M-9-20L-11 38M9-20L11 38', w=1.3) + fig('M-30 38H30L26 48H-26Z', 'ferrugem') + tr('M-8-40H8M-34 2l-14-4M-34 16h-16M34 2l14-4M34 16h16', 'claro', 1.2, .8))


@figura('02', [(-30, -32), (-14, -32), (-22, -16), (23, 45), (35, 32), (13, 32)], [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (3, 5)])
def chave():
    """A chave: a coluna que liga uma tabela à outra."""
    return g('rotate(45)', fig('M-52 0C-52-22-20-24-16-6H44V-2H48V16H38V6H32V14H22V6H-16C-20 24-52 22-52 0ZM-43 0C-43 12-25 12-24 0C-25-12-43-12-43 0Z', 'ouro', .55, 'leve', 1.6, 'claro', ' fill-rule="evenodd"'),
             som('M-16 0H44V6H-16Z'), tr('M-12-10V10M-7-9V9M-34-18V-24M-34 18V24M-52 0H-58', 'claro', 1.3), fig(el(-34, 0, 4), 'ferrugem', .9, None, 1.1, 'claro'))


@figura('03', [(0, -4), (0, -46), (40, -18), (26, 28), (-26, 28), (-40, -18)], [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)])
def armilar():
    """A esfera armilar: um centro e os anéis em volta, como o esquema estrela."""
    an = ''.join(g(f'rotate({a} 0 -4)', fig(f'M-42-4a42 {r} 0 1 0 84 0a42 {r} 0 1 0-84 0ZM-37-4a37 {r - 4} 0 1 1 74 0a37 {r - 4} 0 1 1-74 0Z', c, .6, 'leve', 1.2, 'ouro', ' fill-rule="evenodd"')) for a, r, c in ((0, 42, 'anil'), (24, 14, 'petroleo'), (-38, 16, 'ferrugem'), (90, 12, 'anil')))
    return fig('M-6 38H6L9 48H22V54H-22V48H-9Z', 'umbra', .8) + an + tr('M0-56V44', 'claro', 1.6) + fig(el(0, -4, 9), 'ouro', .9, 'tinta', 1.3, 'claro')


@figura('04', [(0, -46), (-9, -30), (9, -30), (-20, 8), (20, 8), (-34, 46), (34, 46)], [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 6), (3, 4)])
def compasso():
    """O compasso de pontas: medir sempre do mesmo jeito."""
    return (tr('M-44 52C-20 40 20 40 44 52', 'claro', 1.2, .7) + ''.join(tr(f'M{x} {y}v-6', 'claro', 1.1, .7) for x, y in ((-30, 47), (-15, 44), (0, 43), (15, 44), (30, 47)))
            + fig('M-3-34L-12-30L-37 50L-22 14L-1-26Z', 'ouro', .5, 'leve', 1.4) + fig('M3-34L12-30L37 50L22 14L1-26Z', 'ouro', .35, 'densa', 1.4) + fig('M-26 8C-12-2 12-2 26 8L24 13C12 4-12 4-24 13Z', 'petroleo', .8) + fig(el(0, -34, 10), 'ferrugem', .85) + fig('M-4-44H4V-56H-4Z', 'ouro', .6) + tr(el(0, -34, 4), 'claro', 1.2))


@figura('05', [(-24, -44), (24, -44), (0, 0), (-24, 44), (24, 44)], [(0, 1), (0, 2), (1, 2), (2, 3), (2, 4), (3, 4)])
def ampulheta():
    """A ampulheta: comparar tempos iguais."""
    return (fig('M-22-42H22C22-18 4-10 4 0C4 10 22 18 22 42H-22C-22 18-4 10-4 0C-4-10-22-18-22-42Z', '#35566B', .55, None, 1.4, 'claro') + fig('M-17-26C-8-29 8-24 17-27C14-14 3-10 0-2C-3-10-14-14-17-26Z', 'ouro', .75, 'tinta', .8) + fig('M-20 42C-16 28-6 22 0 18C6 22 16 28 20 42Z', 'ouro', .75, 'tinta', .8)
            + tr('M0 0V18', 'claro', 1.4) + fig('M-32-50H32V-42H-32ZM-32 42H32V50H-32Z', 'umbra', .85) + tr('M-28-42C-24-20-30 20-28 42M28-42C24-20 30 20 28 42', w=2.6) + fig(el(-28, 0, 3.6), 'ferrugem', .9, None, 1) + fig(el(28, 0, 3.6), 'ferrugem', .9, None, 1) + tr('M-14-36C-12-28-8-22-6-18', 'claro', 1.4, .8))


@figura('06', [(0, 0), (0, -46), (40, -23), (40, 23), (0, 46), (-40, 23), (-40, -23)], [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1), (0, 1), (0, 3), (0, 5)])
def leme():
    """O leme: o painel existe para decidir o rumo."""
    raios = ''.join(g(f'rotate({a})', fig('M-3-9L-2.500-32H2.500L3-9Z', 'umbra', .9, 'leve', 1.1), fig('M-3-40L-4.500-50C-4.500-57 4.500-57 4.500-50L3-40Z', 'umbra', .9, 'leve', 1.1)) for a in range(0, 360, 45))
    return raios + fig('M-41 0a41 41 0 1 0 82 0a41 41 0 1 0-82 0ZM-31 0a31 31 0 1 1 62 0a31 31 0 1 1-62 0Z', 'umbra', .9, 'leve', 1.4, 'ouro', ' fill-rule="evenodd"') + tr(el(0, 0, 36), 'claro', .8, .7) + fig(el(0, 0, 10), 'ouro', .8, 'tinta', 1.3, 'claro') + tr(el(0, 0, 4), 'tinta', 1.4)


@figura('07', [(-8, -40), (-10, -16), (-30, 22), (-4, 38), (16, 22), (44, 10)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 1), (0, 5)])
def alambique():
    """O alambique: a fórmula que destila uma medida."""
    return (fig('M-16-14V-34C-16-46 2-48 10-40L48 2L44 8L6-28C4-30 0-30 0-26V-14C22-6 28 18 16 36H-32C-44 18-38-6-16-14Z', '#35566B', .6, None, 1.5, 'claro') + fig('M-36 12C-24 6-12 16 0 10C8 6 16 10 21 13C22 22 20 30 16 36H-32C-37 28-38 20-36 12Z', 'ferrugem', .8, 'leve', 1)
            + ''.join(tr(el(x, y, r), 'claro', 1) for x, y, r in ((-20, 24, 3.4), (-6, 28, 2.4), (6, 21, 3), (-12, 2, 2.4), (-6, -6, 1.8))) + fig('M40 14H54L52 44C52 50 42 50 42 44Z', '#35566B', .6, None, 1.3, 'claro') + fig('M42 30H53L52 44C52 50 42 50 42 44Z', 'ouro', .85, 'tinta', .8)
            + tr('M46 10v5', 'claro', 2) + fig('M-36 40H20L24 48H-40Z', 'umbra', .85) + tr('M-26 56C-22 50-24 48-20 44M-8 56C-4 50-6 48-2 44M10 56C14 50 12 48 16 44', 'ferrugem', 1.8) + tr('M-30 4C-28-2-24-5-20-7', 'claro', 1.6, .8))


@figura('08', [(0, -14), (-32, -44), (34, -44), (34, 16), (-32, 16), (0, 46)], [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)])
def moinho():
    """O moinho: descobrir que força move o resultado."""
    pas = ''.join(g(f'translate(0 -14) rotate({a})', tr('M0 0V-46', 'ouro', 2.2), fig('M2-12H14V-46H2Z', 'creme', .28, None, 1.1), tr('M2-20H14M2-29H14M2-38H14M8-12V-46', 'claro', .8)) for a in (45, 135, 225, 315))
    return fig('M-14-12H14L22 50H-22Z', 'umbra', .8) + som('M4-12H14L22 50H8Z') + fig('M-17-12C-16-32 16-32 17-12Z', 'ferrugem', .85) + fig('M-6 50V36C-6 28 6 28 6 36V50Z', 'noite', .9, None, 1.1) + fig('M-4 8H4V18H-4Z', 'ouro', .9, None, 1) + pas + fig(el(0, -14, 5), 'ouro', .95, None, 1.2, 'claro') + tr('M-44 50H44', w=1.6)


@figura('09', [(-26, -40), (-6, -20), (24, -44), (16, -6), (-40, 14), (44, 14), (0, 46)], [(0, 1), (1, 3), (3, 2), (1, 4), (3, 5), (1, 6)])
def catavento():
    """O galo do cata-vento: prever para onde o vento vai."""
    return (tr('M0 4V52', w=2.6) + tr('M-44 14H40', w=2) + fig('M-52 14L-38 6V22Z', 'ferrugem', .9) + fig('M36 6H50L44 14L50 22H36Z', 'ferrugem', .9)
            + fig('M4 6C-14 6-24-4-24-18C-26-24-30-28-36-28L-28-34C-30-42-22-46-16-42C-10-38-12-28-6-24C4-18 12-24 14-34C18-48 36-54 48-44C38-44 34-40 34-34C42-36 48-32 50-26C42-28 36-26 32-20C40-20 44-16 44-10C36-14 30-12 26-6C20 2 14 6 4 6Z', 'ouro', .6, 'leve', 1.6, 'claro')
            + som('M-18-8C-12 4 12 8 26-6C16-2-6-2-18-8Z') + fig('M-28-42C-32-50-26-52-24-47C-24-56-17-55-18-47C-14-52-9-48-14-42Z', 'ferrugem', .95, None, 1.1) + fig('M-30-29C-32-22-26-20-25-26Z', 'ferrugem', .95, None, 1) + f'<circle cx="-22" cy="-37" r="2" fill="{C["tinta"]}"/>'
            + tr('M-6-16C2-8 12-8 18-14M-4-10C2-4 10-4 14-8M24-34C28-40 34-42 40-42M26-26C32-30 38-30 44-28', 'umbra2', 1.3) + fig('M-20 52C-8 42 8 42 20 52Z', 'umbra', .8))


@figura('10', [(-30, -44), (30, -44), (-26, -8), (26, -8), (-14, 34), (14, 34)], [(0, 2), (2, 4), (4, 5), (5, 3), (3, 1), (2, 3)])
def lira():
    """A lira: quem conta bem é lembrado."""
    return (tr('M-10-34L-7 28M-3.500-34L-2.500 28M3.500-34L2.500 28M10-34L7 28', 'claro', 1) + fig('M-20 26C-44 8-22-22-30-40C-34-50-46-48-44-38C-50-50-36-60-26-52C-12-40-30-10-14 14H14C30-10 12-40 26-52C36-60 50-50 44-38C46-48 34-50 30-40C22-22 44 8 20 26Z', 'ouro', .55, 'leve', 1.5)
            + fig('M-28-38H28V-32H-28Z', 'umbra', .9) + fig('M-24 14H24L18 42C10 50-10 50-18 42Z', 'ferrugem', .8) + som('M4 14H24L18 42C14 46 8 48 4 48Z') + tr('M-10 22H10', 'claro', 2) + tr(el(0, 34, 5), 'claro', 1.1) + fig('M-12 48H12L16 55H-16Z', 'umbra', .85))


@figura('11', [(0, -48), (-34, -34), (34, -34), (-28, 12), (28, 12), (0, 46)], [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 5)])
def escudo():
    """O escudo: cuidar de quem vê e de onde o número veio."""
    return (fig('M0-52C12-42 26-40 40-40C42-6 32 32 0 52C-32 32-42-6-40-40C-26-40-12-42 0-52Z', 'umbra', .8, None, 1.6) + fig('M0-42C10-34 20-32 31-32C32-4 24 24 0 40V-42Z', 'petroleo', .8, 'densa', 1.1) + fig('M0-42C-10-34-20-32-31-32C-32-4-24 24 0 40Z', 'anil', .9, 'leve', 1.1)
            + fig('M-13-4H13V18H-13Z', 'ouro', .95, 'tinta', 1.3, 'claro') + tr('M-8-4V-12C-8-23 8-23 8-12V-4', 'claro', 3) + f'<path d="M0 3a3.500 3.500 0 0 1 2 6.300L3 14H-3L-2 9.300A3.500 3.500 0 0 1 0 3Z" fill="{C["tinta"]}"/>' + ''.join(fig(el(x, y, 2), 'ouro', 1, None, .8) for x, y in ((-34, -20), (34, -20), (-28, 10), (28, 10), (0, 45))))


@figura('12', [(-52, -26), (-24, -30), (0, -34), (24, -30), (52, -26), (0, 8), (-10, 40), (10, 40)], [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (5, 7), (1, 5), (3, 5)])
def noctua():
    """Noctua, a coruja: constelação que os atlas antigos traziam e os modernos esqueceram."""
    asa = fig('M-8-20C-20-36-40-40-58-28C-56-20-52-18-48-18C-48-10-43-8-38-9C-37-1-31 1-26-1C-24 6-17 7-10 3Z', 'umbra', .85, 'leve', 1.4) + tr('M-52-25C-40-31-24-28-12-14M-46-19C-36-22-24-18-12-8M-36-10C-28-13-20-9-12-3', 'claro', 1)
    return (asa + g('scale(-1 1)', asa) + fig('M-12-18C-18 4-14 26 0 34C14 26 18 4 12-18Z', 'bege', .85, None, 1.4) + tr('M-8-2l3 3 3-3M2-2l3 3 3-3M-9 8l3 3 3-3M-2 8l3 3 3-3M5 8l3 3 2-3M-6 18l3 3 3-3M1 18l3 3 3-3', 'umbra2', 1.5)
            + fig('M-9 30L-14 48L-5 44L0 50L5 44L14 48L9 30C4 34-4 34-9 30Z', 'umbra', .85) + fig('M-17-24C-20-40-10-48 0-48S20-40 17-24C14-12-14-12-17-24Z', 'umbra', .95, 'leve', 1.4)
            + fig('M0-34C-5-41-15-38-14-28C-13-19-3-19 0-24C3-19 13-19 14-28C15-38 5-41 0-34Z', 'creme', .95, None, 1) + ''.join(f'<circle cx="{x}" cy="-29" r="4.200" fill="#F0B83C"/><circle cx="{x}" cy="-29" r="2.300" fill="{C["tinta"]}"/>' for x in (-7, 7)) + fig('M-2-27L0-20L2-27Z', 'tinta', 1, None, .7)
            + tr('M-6 34v8M6 34v8', 'ouro', 2))


# ---------- a Owl: coruja-buraqueira (Athene cunicularia) ----------
def _penas(sem, caixa, passo, cor, w, tam):
    r = random.Random(sem)
    x0, y0, x1, y1 = caixa
    d = ''
    y = y0
    k = 0
    while y < y1:
        x = x0 + (k % 2) * passo / 2
        while x < x1:
            d += f'M{n(x + r.uniform(-1, 1) - tam)} {n(y + r.uniform(-1, 1))}q{tam} {n(tam * .9)} {tam * 2} 0'
            x += passo
        y += passo * .72
        k += 1
    return tr(d, cor, w)


def owl_corpo():
    """Peito barrado, cauda curta e as pernas compridas de quem anda no chão."""
    corpo = 'M84 128C74 146 74 176 90 194C104 205 134 205 150 194C166 176 166 146 156 128Z'
    pernas = ''
    for x in (106, 134):
        pernas += fig(f'M{x - 10} 188C{x - 8} 202 {x - 4} 214 {x - 3.5} 233H{x + 3.5}C{x + 4} 214 {x + 8} 202 {x + 10} 188Z', 'bege', 1, 'tinta', 1.5, 'umbra2')
        pernas += fig(f'M{x - 3} 230C{x - 12} 232 {x - 16} 236 {x - 15} 240L{x - 6} 238L{x - 5} 242H{x + 5}L{x + 6} 238L{x + 15} 240C{x + 16} 236 {x + 12} 232 {x + 3} 230Z', '#B99A6A', 1, None, 1.4, 'umbra2')
    barras = ''.join(tr(f'M{n(120 - w)} {y}q{n(w / 2)} 5 {n(w)} 0q{n(w / 2)} 5 {n(w)} 0', 'umbra', 3.2, .9) for y, w in ((157, 24), (167, 26), (177, 25), (187, 21)))
    return (fig('M106 190L101 211L112 218L120 214L128 218L139 211L134 190Z', 'umbra', 1, 'tinta', 1.4, 'umbra2') + tr('M104 205C112 210 128 210 136 205', 'creme', 2.4, .8) + pernas
            + fig(corpo, 'creme', 1, None, 1.8, 'umbra2') + barras
            + fig('M82 130C92 150 148 150 158 130C160 142 158 150 152 156C136 164 104 164 88 156C80 150 80 142 82 130Z', 'umbra', 1, 'tinta', 1.2, 'umbra2') + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.800" ry="2" fill="{C["creme"]}"/>' for x, y in ((94, 148), (106, 154), (120, 156), (134, 154), (146, 148), (100, 143), (113, 147), (127, 147), (140, 143))))


def owl_asa(lado):
    a = g('translate(0 12) scale(1 .905)', fig('M88 126C70 134 62 158 66 184C68 200 76 214 88 220C94 204 98 170 98 146C98 136 94 128 88 126Z', 'umbra', 1, 'tinta', 1.8, 'umbra2') + tr('M72 176C78 190 84 204 88 218M70 164C80 182 86 196 90 210M80 158C86 172 90 186 92 198', 'umbra2', 1.6)
         + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .72}" fill="{C["creme"]}"/>' for x, y, r in ((80, 136, 2.6), (89, 138, 2.2), (74, 148, 3), (84, 149, 2.8), (93, 151, 2.2), (71, 162, 3), (82, 163, 3), (92, 166, 2.4), (75, 177, 2.6), (85, 180, 2.8), (78, 192, 2.4), (87, 196, 2.4), (84, 208, 2.2))))
    return a if lado == 1 else g('translate(240 0) scale(-1 1)', a)


def owl_cabeca():
    pint = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.400" ry="1.700" fill="{C["creme"]}"/>' for x, y in ((92, 57), (104, 51), (120, 49), (136, 51), (148, 57), (98, 63), (112, 58), (128, 58), (142, 63), (80, 68), (160, 68), (72, 82), (168, 82), (70, 97), (170, 97)))
    return (fig('M66 92C62 62 84 42 120 42S178 62 174 92C172 118 150 134 120 134S68 118 66 92Z', 'umbra', 1, 'tinta', 1.8, 'umbra2') + pint
            # garganta e "bigode" brancos, as marcas da buraqueira
            + fig('M82 108C80 128 98 140 120 140S160 128 158 108Z', 'creme', 1, None, 1.4, 'umbra2')
            + fig('M120 78C110 66 88 66 80 78C74 92 78 110 92 116C104 120 114 114 120 106C126 114 136 120 148 116C162 110 166 92 160 78C152 66 130 66 120 78Z', 'bege', 1, 'tinta', 1.5, 'umbra2')
            + tr('M84 84q-3 10 1 20M88 80q-2 6-2 10M156 84q3 10-1 20M152 80q2 6 2 10M92 112q8 3 14-1M148 112q-8 3-14-1M88 106l4 5M152 106l-4 5', 'umbra', 1.6)
            + f'<circle cx="99" cy="92" r="12.500" fill="{C["tinta"]}"/><circle cx="141" cy="92" r="12.500" fill="{C["tinta"]}"/><circle cx="99" cy="92" r="11" fill="#F2BE3E"/><circle cx="141" cy="92" r="11" fill="#F2BE3E"/>'
            + ''.join(tr(''.join(f'M{n(cx + math.cos(a) * 6.5)} {n(92 + math.sin(a) * 6.5)}L{n(cx + math.cos(a) * 10)} {n(92 + math.sin(a) * 10)}' for a in [i * math.tau / 16 for i in range(16)]), '#B9771E', 1) for cx in (99, 141)))


def owl_sobrancelha():
    """As sobrancelhas brancas e retas, que dão o olhar severo, e o bico."""
    return (fig('M116 90C108 76 94 74 78 80C84 68 104 66 118 80Z', 'creme', 1, None, 1.3, 'umbra2') + fig('M124 90C132 76 146 74 162 80C156 68 136 66 122 80Z', 'creme', 1, None, 1.3, 'umbra2')
            + fig('M114 94C115 88 125 88 126 94L122 110C121 113 119 113 118 110Z', '#C9B27A', 1, 'tinta', 1.4, 'umbra2') + tr('M118 95v2M122 95v2', 'umbra2', 1.4))


# ---------- ajudantes ----------
def lia():
    """Lia, morceguinha-beija-flor (Glossophaga soricina), pendurada de cabeça erguida: focinho comprido, folha no nariz, orelhas curtas. Caixa 0 0 120 120."""
    asa = fig('M50 58C40 46 24 42 6 50C12 60 12 70 8 82C16 80 22 84 24 92C30 88 36 90 40 98C44 92 50 90 54 92Z', 'malva2', 1, 'tinta', 1.5, 'ouro') + tr('M48 58C36 60 20 60 8 52M46 62C34 70 28 80 24 90M48 68C44 78 42 88 40 96', 'ouro', 1.2)
    return (asa + g('translate(120 0) scale(-1 1)', asa) + fig('M44 60C38 80 42 104 60 110C78 104 82 80 76 60Z', 'umbra', 1, 'tinta', 1.5, 'ouro') + tr('M52 74l3 4 3-4M62 74l3 4 3-4M50 84l3 4 3-4M58 84l3 4 3-4M66 84l3 4 3-4M55 94l3 4 3-4M63 94l3 4 3-4', 'bege', 1.4)
            + fig('M36 38C30 24 32 14 38 10C48 14 52 24 52 34Z', 'umbra', 1, 'tinta', 1.5, 'ouro') + fig('M84 38C90 24 88 14 82 10C72 14 68 24 68 34Z', 'umbra', 1, 'tinta', 1.5, 'ouro') + fig('M39 32C36 24 37 18 40 16C45 20 47 26 47 31Z', 'ferrugem', .8, None, .9) + fig('M81 32C84 24 83 18 80 16C75 20 73 26 73 31Z', 'ferrugem', .8, None, .9)
            + fig('M34 44C34 30 46 24 60 24S86 30 86 44C86 56 74 60 70 70C68 78 52 78 50 70C46 60 34 56 34 44Z', 'umbra', 1, 'tinta', 1.6, 'ouro') + fig('M50 62C54 56 66 56 70 62C72 72 66 77 60 77S48 72 50 62Z', 'bege', 1, None, 1.2, 'umbra2') + fig('M60 50L66 63C62 66 58 66 54 63Z', 'bege', 1, None, 1.3, 'umbra2') + tr('M57 65v1M63 65v1M52 71C57 74 63 74 68 71', 'umbra2', 1.5)
            + ''.join(f'<circle cx="{x}" cy="45" r="5" fill="{C["tinta"]}"/><circle cx="{x + 1.6}" cy="43.300" r="1.700" fill="#fff"/>' for x in (46, 74)))


def otavio():
    """Seu Otávio, jabuti-piranga (Chelonoidis carbonarius), de perfil: casco alto com placas de centro claro e escamas vermelhas. Caixa 0 0 120 120."""
    placas = ''
    for x, y, r in ((26, 72, 9.5), (45, 62, 11), (66, 66, 10.5), (36, 86, 8.5), (56, 85, 9.5), (74, 84, 7.5)):
        hexa = lambda q: 'M' + 'L'.join(f'{n(x + math.cos(i * math.tau / 6 + .3) * q)} {n(y + math.sin(i * math.tau / 6 + .3) * q)}' for i in range(6)) + 'Z'
        placas += fig(hexa(r), 'umbra2', 1, 'tinta', 1.2) + tr(hexa(r * .68), 'ouro', .8, .7) + fig(hexa(r * .36), 'ouro', .9, None, .8)
    esc = lambda pts: ''.join(f'<ellipse cx="{x}" cy="{y}" rx="2.300" ry="1.800" fill="#C8492F"/>' for x, y in pts)
    return (fig('M14 92C10 98 6 100 4 104L16 102Z', 'oliva2', 1, None, 1.2) + fig('M20 90C18 102 18 108 16 113H34C34 106 36 100 38 94Z', 'umbra2', 1, 'tinta', 1.5) + fig('M58 94C60 102 62 108 60 113H78C78 104 80 98 78 90Z', 'umbra2', 1, 'tinta', 1.5) + esc(((24, 104), (29, 108), (22, 110), (66, 102), (72, 106), (66, 109)))
            + fig('M74 84C84 78 86 66 84 54C84 44 92 38 102 40C112 42 117 49 116 56C114 63 106 65 100 65C100 78 94 92 80 96Z', 'umbra2', 1, 'tinta', 1.6) + fig('M95 60C102 62 110 61 116 56C115 62 108 66 100 65Z', 'bege', 1, None, 1)
            + esc(((94, 44), (100, 43), (91, 50), (89, 60), (92, 70), (90, 80), (108, 46))) + tr('M84 74q6 3 12 1M82 84q6 3 11 1', 'ouro', 1, .7)
            + f'<circle cx="103" cy="51" r="3.600" fill="{C["tinta"]}"/><circle cx="104.200" cy="49.800" r="1.200" fill="#fff"/>' + tr(el(103, 51, 6.5), 'ouro', 1.6) + tr('M96.500 50C92 48 88 49 85 51', 'ouro', 1.4)
            + fig('M10 92C10 62 24 46 48 46C74 46 88 64 86 90C66 100 28 100 10 92Z', 'umbra', 1, 'tinta', 1.8) + placas + fig('M8 90C30 98 66 98 88 88C89 94 86 97 82 98C60 104 32 104 12 98C8 96 7 93 8 90Z', 'bege', 1, 'tinta', 1.4))

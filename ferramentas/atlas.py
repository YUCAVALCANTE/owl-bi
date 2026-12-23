"""Desenha o céu do Owl.bi como um atlas celeste gravado e grava as imagens em img/atlas/.

Peças e técnica em gravura.py. Precisa do Node com o Playwright (o mesmo dos testes) e do Pillow:
  python3 ferramentas/atlas.py
Também atualiza js/jogo/figuras.js, com as estrelas furadas em cada figura.
"""
import json
import math
import os
import random
import subprocess
import tempfile

from gravura import C, DEFS, FIGURAS, buril, el, fig, g, lia, n, otavio, owl_asa, owl_cabeca, owl_corpo, owl_sobrancelha, ret, som, tr

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SAIDA = os.path.join(RAIZ, 'img', 'atlas')


def grade_do_ceu(cx, cy, raios, l, a):
    """As linhas da carta: círculos de declinação, meridianos e a faixa graduada do zodíaco."""
    s = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{C["ouro"]}" stroke-width=".8" stroke-opacity=".3"/>' for r in raios)
    s += ''.join(f'<path d="M{cx} {cy}L{n(cx + math.cos(t) * 2200)} {n(cy + math.sin(t) * 2200)}" stroke="{C["ouro"]}" stroke-width=".7" stroke-opacity=".22"/>' for t in [i * math.pi / 14 for i in range(15)])
    r = raios[len(raios) // 2]
    s += f'<circle cx="{cx}" cy="{cy}" r="{r + 5}" fill="none" stroke="{C["ouro"]}" stroke-width=".8" stroke-opacity=".5"/><circle cx="{cx}" cy="{cy}" r="{r + 2.5}" fill="none" stroke="{C["claro"]}" stroke-width="5" stroke-opacity=".16" stroke-dasharray="7 7"/>'
    return s


def poeira(l0, l1, a, q, sem, via):
    """Estrelas miúdas e a Via Láctea em pontilhado."""
    r = random.Random(sem)
    s = ''
    for _ in range(q):
        x, y = r.uniform(l0, l1), r.uniform(0, a)
        s += f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r.choice((.6, .6, .8, 1, 1.5)))}" fill="{C["claro"]}" opacity="{r.uniform(.35, .9):.2f}"/>'
    for _ in range(q * 7):
        t = r.uniform(0, 1)
        d = r.gauss(0, 1)
        x = l0 + (l1 - l0) * t
        s += f'<circle cx="{n(x)}" cy="{n(via(t) + d * 34)}" r="{n(r.uniform(.3, .9))}" fill="{C["creme"]}" opacity="{max(.08, .5 - abs(d) * .16):.2f}"/>'
    return s


def lua(x, y, r):
    d = f'M{n(x)} {n(y - r)}A{r} {r} 0 1 0 {n(x + r)} {n(y)}A{n(r * .8)} {n(r * .8)} 0 1 1 {n(x)} {n(y - r)}Z'
    raios = ''.join(tr(f'M{n(x + math.cos(t) * (r + 7))} {n(y + math.sin(t) * (r + 7))}L{n(x + math.cos(t) * (r + (18 if i % 2 else 12)))} {n(y + math.sin(t) * (r + (18 if i % 2 else 12)))}', 'ouro', 1, .7) for i, t in enumerate([k * math.tau / 28 for k in range(28)]))
    return f'<circle cx="{x}" cy="{y}" r="{r * 2.6}" fill="url(#luz)" opacity=".35"/>' + raios + fig(d, 'creme', .95, 'tinta', 1.5, 'ouro')


def colina(pontos, base, cor, hach):
    d = f'M{pontos[0][0]} {base}L{pontos[0][0]} {pontos[0][1]}'
    for (x0, y0), (x1, y1) in zip(pontos, pontos[1:]):
        m = (x0 + x1) / 2
        d += f'C{n(m)} {y0} {n(m)} {y1} {x1} {y1}'
    return fig(d + f'V{base}Z', cor, 1, hach, 1.4)


def cipreste(x, y, k):
    return g(f'translate({x} {y}) scale({k})', fig('M0 0C-9-4-11-26-6-44C-4-56-2-62 0-68C2-62 4-56 6-44C11-26 9-4 0 0Z', '#16301F', 1, 'chao', 1.1))


def cupula(x, y, k):
    """O Observatório Mercúrio no alto da colina, com a cúpula aberta."""
    return g(f'translate({x} {y}) scale({k})', fig('M-44 0V-40H44V0Z', 'azul', 1, 'leve', 1.4), som('M14-40H44V0H14Z'), fig('M-50-40H50V-46H-50Z', 'ouro', .8, None, 1),
             fig('M-46-46C-46-98 46-98 46-46Z', 'petroleo', 1, 'leve', 1.5), som('M12-84C34-78 46-64 46-46H20C22-60 20-74 12-84Z'), fig('M-12-83C-4-86 4-86 8-85L6-46H-12Z', 'noite', 1, None, 1.1), g('rotate(-24 -3 -58)', fig('M-7-104H1V-54H-7Z', 'ouro', .9, 'tinta', 1.1, 'claro')),
             ''.join(fig(f'M{i}-10V-24C{i}-32 {i + 9}-32 {i + 9}-24V-10Z', '#F0B24A', .95, None, 1) for i in (-34, -18, 10, 26)))


def tripe(x, y):
    return g(f'translate({x} {y})', fig('M-4-58H4L6-50H-6Z', 'ouro', 1, None, 1), fig('M-3-52L-30 40H-24L0-46L24 40H30L3-52Z', 'umbra', 1, 'tinta', 1.3), tr('M-17 0H17', 'ouro', 1.6))


def tubo():
    """O tubo da luneta, com o eixo em (0, 0): no jogo ele gira para o mundo escolhido."""
    return (fig('M-52-9H30V9H-52Z', 'umbra', 1, 'tinta', 1.4) + fig('M30-12H78V12H30Z', 'ouro', .95, 'tinta', 1.4, 'claro') + fig('M74-15H84V15H74Z', 'ouro', 1, None, 1.3, 'claro') + fig('M-64-6H-52V6H-64Z', 'ouro', 1, None, 1.2, 'claro')
            + tr('M-40-9V9M-20-9V9M10-9V9', 'ouro', 2.4) + fig(el(84, 0, 3.5, 13), '#9CD3DC', .9, None, 1.2, 'claro') + fig(el(0, 0, 5), 'ouro', 1, None, 1.2, 'claro'))


def balaustrada(x0, x1, y, k=1):
    """O parapeito de pedra do terraço, onde a Owl pousa."""
    s = fig(ret(x0, y + 11 * k, x1 - x0, 70), '#151E3B', 1, None, 0)
    x = x0
    while x < x1:
        s += g(f'translate({n(x)} {n(y + 11 * k)}) scale({k})', fig('M-6 0H6L5 5C13 14 12 28 5 34L7 42H-7L-5 34C-12 28-13 14-5 5Z', '#6F6A7D', 1, 'tinta', 1.1), som('M1 5C9 14 8 28 2 34L4 42H7L5 34C12 28 13 14 5 5Z', 'tinta2', .8))
        x += 34 * k
    return s + fig(ret(x0, y, x1 - x0, 12 * k), '#8A8496', 1, 'tinta', 1.4) + tr(f'M{x0} {n(y + 3.4 * k)}H{x1}', 'claro', 1, .6) + fig(ret(x0, y + 52 * k, x1 - x0, 30 * k), '#5B5669', 1, 'tinta', 1.3)


FUNDO = '<linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141B33"/><stop offset=".55" stop-color="#1E2B55"/><stop offset="1" stop-color="#34487E"/></linearGradient>'


def ceu_pc():
    s = f'<defs>{FUNDO}</defs><rect x="-360" width="1720" height="480" fill="url(#ceu)"/>'
    s += grade_do_ceu(615, -260, [330, 400, 470, 540, 610, 680, 750], 1720, 480) + poeira(-360, 1360, 420, 330, 3, lambda t: 300 - 210 * t + 50 * math.sin(t * 5))
    s += buril(lua(1012, 78, 32), colina([(-380, 372), (-180, 340), (60, 384), (330, 398), (640, 390), (880, 396), (1020, 366), (1240, 340), (1380, 366)], 490, '#1A2B4C', 'chao'), cupula(1016, 372, .9),
               colina([(-380, 410), (-120, 392), (200, 414), (600, 408), (900, 418), (1130, 396), (1380, 404)], 490, '#142338', 'chao2'), *(cipreste(*p) for p in ((-250, 404, 1.1), (-222, 408, .8), (-120, 402, .9), (1214, 404, 1.1), (1240, 406, .8), (944, 414, .7), (960, 416, .5))))
    return s + buril(tripe(8, 384), balaustrada(-380, 1380, 424))


def ceu_cel():
    s = f'<defs>{FUNDO}</defs><rect width="400" height="720" fill="url(#ceu)"/>'
    s += grade_do_ceu(200, -300, [360, 440, 520, 600, 680, 760, 840], 400, 720) + poeira(0, 400, 600, 150, 5, lambda t: 420 - 300 * t)
    s += buril(colina([(-20, 590), (120, 560), (260, 600), (420, 552)], 730, '#1A2B4C', 'chao'), colina([(-20, 626), (140, 612), (300, 632), (420, 614)], 730, '#142338', 'chao2'), cipreste(262, 626, .8), cipreste(282, 630, .56), balaustrada(-10, 410, 654))
    return s


def terraco():
    """O pé das lições: as colinas e o parapeito, sem o céu (o céu é o da página)."""
    s = buril(colina([(-20, 70), (200, 44), (520, 84), (900, 60), (1300, 88), (1600, 62), (1940, 72)], 260, '#1A2B4C', 'chao'), cupula(1650, 66, .62), colina([(-20, 104), (300, 90), (700, 112), (1200, 96), (1600, 108), (1940, 94)], 260, '#142338', 'chao2'), *(cipreste(*p) for p in ((180, 98, 1), (206, 100, .7), (560, 108, .7), (1420, 102, 1), (1444, 104, .7), (1780, 100, .9))))
    return s + buril(balaustrada(-20, 1940, 130))


def main():
    os.makedirs(SAIDA, exist_ok=True)
    arq = [('ceu', (-360, 0, 1720, 480), 1.6, ceu_pc()), ('ceu-cel', (0, 0, 400, 720), 2, ceu_cel()), ('terraco', (0, 0, 1920, 200), 1.25, terraco()), ('tubo', (-68, -20, 160, 40), 2.5, buril(tubo())), ('lia', (0, 0, 120, 120), 2.5, buril(lia())), ('otavio', (0, 0, 120, 120), 2.5, buril(otavio()))]
    cx = (0, 0, 240, 246)
    arq += [('owl-corpo', cx, 2, buril(owl_corpo())), ('owl-asa', cx, 2, buril(owl_asa(1))), ('owl-cabeca', cx, 2, buril(owl_cabeca())), ('owl-sobrancelha', cx, 2, buril(owl_sobrancelha()))]
    arq += [(f'figura-{k}', (-64, -64, 128, 128), 3.4, buril(f[0]())) for k, f in FIGURAS.items()]
    with tempfile.TemporaryDirectory() as tmp:
        lista = []
        for nome, (x, y, l, a), e, corpo in arq:
            with open(os.path.join(tmp, nome + '.html'), 'w', encoding='utf-8') as f:
                f.write(f'<body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="{l}" height="{a}" viewBox="{x} {y} {l} {a}" style="display:block"><defs>{DEFS}</defs>{corpo}</svg>')
            lista.append([nome, l, a, e])
        js = '''const {chromium}=require('playwright');(async()=>{const [d,l]=[process.argv[1],JSON.parse(process.argv[2])];const b=await chromium.launch();
for(const [n,w,h,e] of l){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:e});const p=await c.newPage();await p.goto('file://'+d+'/'+n+'.html');await p.screenshot({path:d+'/'+n+'.png',omitBackground:true});await c.close()}
await b.close()})()'''
        subprocess.run(['node', '-e', js, tmp, json.dumps(lista)], check=True)
        from PIL import Image
        for nome, *_ in lista:
            Image.open(os.path.join(tmp, nome + '.png')).save(os.path.join(SAIDA, nome + '.webp'), quality=82, method=6)
    with open(os.path.join(RAIZ, 'js', 'jogo', 'figuras.js'), 'w', encoding='utf-8') as f:
        f.write('// Gerado por ferramentas/atlas.py: as estrelas furadas em cada figura do céu (x, y numa caixa de -60 a 60) e as ligações entre elas.\nexport const FIGURAS = {\n'
                + ''.join(f"  '{k}': {{ e: {json.dumps([list(p) for p in v[1]])}, l: {json.dumps([list(p) for p in v[2]])} }},\n" for k, v in FIGURAS.items()) + '};\n')
    print('imagens geradas em img/atlas/')


if __name__ == '__main__':
    main()

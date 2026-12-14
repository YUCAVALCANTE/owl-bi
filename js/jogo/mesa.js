// Owl.bi · a mesa do astrônomo, embaixo da cúpula do Observatório Mercúrio.
// Nada de cartões: o progresso mora em instrumentos de latão (astrolábio = nível, luneta = XP, fases da lua = dias seguidos)
// e os atalhos são objetos da mesa (mapa celeste = revisão, bússola = já sei um pouco, diário = caderno,
// gaveta de espécimes = coleção, pergaminho com selo = certificado). Tudo desenhado em SVG, com texto de verdade ao lado.
import { L } from './i18n.js';
import { h, s } from './ui.js';

// gradientes de latão, madeira e pergaminho usados por todos os desenhos da mesa (uma vez por tela)
export function defsMesa() {
  const g = (id, pares, attrs = {}) => s('linearGradient', { id, x1: 0, y1: 0, x2: 0, y2: 1, ...attrs },
    pares.map(([o, c]) => s('stop', { offset: o, 'stop-color': c })));
  return s('svg', { class: 'simbolos', 'aria-hidden': 'true', focusable: 'false' }, s('defs', {},
    g('latao', [[0, '#F7D98A'], [.45, '#E6B347'], [1, '#9C6B1E']]),
    g('latao-lado', [[0, '#B9862A'], [.5, '#F3CF78'], [1, '#8A5D17']], { x2: 1, y2: 0 }),
    g('couro', [[0, '#6E3B2A'], [1, '#43231A']]),
    g('papel', [[0, '#FBF3E1'], [1, '#E8D8B4']]),
    g('noite-carta', [[0, '#26346A'], [1, '#141B33']]),
    g('madeira-gaveta', [[0, '#7A4E2E'], [1, '#4A2D19']])));
}

// ---------- instrumentos ----------
// Astrolábio: o nível no centro, o "rete" (a aranha de estrelas) girando devagar, 24 marcas na borda.
function astrolabio(nivel) {
  const marcas = Array.from({ length: 24 }, (_, i) => {
    const a = (i / 24) * Math.PI * 2, r1 = i % 6 ? 45 : 41, r2 = 50;
    return s('line', { x1: (60 + Math.cos(a) * r1).toFixed(1), y1: (64 + Math.sin(a) * r1).toFixed(1), x2: (60 + Math.cos(a) * r2).toFixed(1), y2: (64 + Math.sin(a) * r2).toFixed(1) });
  });
  return s('svg', { class: 'inst-svg astrolabio', viewBox: '0 0 120 124', 'aria-hidden': 'true' },
    s('circle', { class: 'ast-argola', cx: 60, cy: 8, r: 6 }),
    s('path', { class: 'ast-trono', d: 'M48 18Q60 4 72 18L68 22H52Z' }),
    s('circle', { class: 'ast-mater', cx: 60, cy: 64, r: 54 }),
    s('circle', { class: 'ast-face', cx: 60, cy: 64, r: 46 }),
    s('g', { class: 'ast-marcas' }, marcas),
    s('circle', { class: 'ast-tropico', cx: 60, cy: 64, r: 34 }),
    s('g', { class: 'ast-rete' },
      s('circle', { class: 'ast-ecliptica', cx: 64, cy: 58, r: 26 }),
      s('path', { class: 'ast-ponteiro', d: 'M60 64L60 20M60 64L96 72M60 64L34 92M60 64L28 44' }),
      [[60, 20], [96, 72], [34, 92], [28, 44]].map(([x, y]) => s('circle', { class: 'ast-estrela', cx: x, cy: y, r: 2.6 }))),
    s('circle', { class: 'ast-miolo', cx: 60, cy: 64, r: 17 }),
    s('text', { class: 'ast-num', x: 60, y: 72, 'text-anchor': 'middle' }, String(nivel)));
}

// Luneta no tripé: os três tubos se esticam conforme o XP do nível (0 = recolhida, 1 = toda aberta)
function luneta(p) {
  const ext = Math.round(46 * Math.max(0, Math.min(1, p)));
  return s('svg', { class: 'inst-svg luneta', viewBox: '0 0 180 124', 'aria-hidden': 'true' },
    s('path', { class: 'lun-tripe', d: 'M70 76L44 120M70 76L96 120M70 76L72 120' }),
    s('circle', { class: 'lun-junta', cx: 70, cy: 74, r: 5 }),
    s('g', { transform: 'rotate(-18 70 70)' },
      s('rect', { class: 'lun-tubo lun-t3', x: 84 + ext * .55, y: 62.5, width: 40, height: 9, rx: 2 }),
      s('rect', { class: 'lun-tubo lun-t2', x: 70 + ext * .25, y: 60, width: 48, height: 14, rx: 2.5 }),
      s('rect', { class: 'lun-tubo lun-t1', x: 18, y: 57, width: 62, height: 20, rx: 3 }),
      s('rect', { class: 'lun-anel', x: 18, y: 55, width: 7, height: 24, rx: 2 }),
      s('rect', { class: 'lun-anel', x: 74, y: 56, width: 6, height: 22, rx: 2 }),
      s('circle', { class: 'lun-lente', cx: 18, cy: 67, r: 9 }),
      s('rect', { class: 'lun-ocular', x: 120 + ext * .55, y: 63.5, width: 10, height: 7, rx: 2 })),
    s('g', { class: 'lun-brilho' }, s('path', { d: 'M8 40l2 5 5 2-5 2-2 5-2-5-5-2 5-2z' })));
}

// Fases da lua: sete luas, uma por dia da sequência, crescendo de nova a cheia
function fasesDaLua(n, total = n) {
  const P = Array.from({ length: 7 }, (_, i) => { const a = Math.PI - (i / 6) * Math.PI; return [90 + Math.cos(a) * 66, 84 - Math.sin(a) * 58]; });
  const luas = P.map(([cx, cy], i) => {
    if (i >= n) return s('circle', { class: 'lua-apagada', cx: cx.toFixed(1), cy: cy.toFixed(1), r: 10 });
    const f = (i + 1) / 7; // fração iluminada: de lua nova a cheia
    return s('g', { class: 'lua-acesa' },
      s('circle', { class: 'lua-luz', cx: cx.toFixed(1), cy: cy.toFixed(1), r: 10 }),
      f < 1 ? s('ellipse', { class: 'lua-sombra-f', cx: (cx - 10 * f * 1.8).toFixed(1), cy: cy.toFixed(1), rx: 10, ry: 10.5 }) : null);
  });
  return s('svg', { class: 'inst-svg luas', viewBox: '0 0 180 110', 'aria-hidden': 'true' },
    s('defs', {}, s('clipPath', { id: 'clip-luas' }, P.map(([cx, cy]) => s('circle', { cx: cx.toFixed(1), cy: cy.toFixed(1), r: 10 })))),
    s('path', { class: 'luas-trilho', d: 'M24 84A66 58 0 0 1 156 84' }),
    s('path', { class: 'luas-horizonte', d: 'M10 96H170' }),
    s('g', { 'clip-path': 'url(#clip-luas)' }, luas),
    s('text', { class: 'luas-num', x: 90, y: 80, 'text-anchor': 'middle' }, String(total)));
}

export function instrumentos({ nivel, nome, dentro, faixa, seq, feitas, total }) {
  const p = faixa ? dentro / faixa : 0;
  return h('ul', { class: 'instrumentos' },
    h('li', { class: 'inst' }, astrolabio(nivel),
      h('p', { class: 'inst-rot' }, h('b', {}, L(`Nível ${nivel}`, `Level ${nivel}`)), h('span', {}, nome))),
    h('li', { class: 'inst' }, luneta(p),
      h('p', { class: 'inst-rot' }, h('b', {}, `${dentro}/${faixa} XP`), h('span', {}, L('até o próximo nível', 'to the next level'))),
      h('span', { class: 'visualmente-oculto', role: 'progressbar', 'aria-label': L('XP até o próximo nível', 'XP to next level'), 'aria-valuemin': '0', 'aria-valuemax': String(faixa), 'aria-valuenow': String(dentro) })),
    h('li', { class: 'inst' }, fasesDaLua(Math.min(seq, 7), seq),
      h('p', { class: 'inst-rot' }, h('b', {}, L(`${seq} ${seq === 1 ? 'dia seguido' : 'dias seguidos'}`, `${seq} day streak`)),
        h('span', {}, L(`${feitas} de ${total} lições`, `${feitas} of ${total} lessons`)))));
}

// ---------- objetos da mesa ----------
const OBJ = {
  // mapa celeste meio desenrolado
  revisao: () => [
    s('path', { class: 'ob-sombra', d: 'M14 78h92' }),
    s('rect', { class: 'ob-mapa', x: 20, y: 22, width: 80, height: 52, rx: 3 }),
    [[34, 36], [48, 30], [60, 44], [76, 34], [88, 52], [44, 58], [70, 62]].map(([x, y], i) => s('circle', { class: 'ob-mapa-estrela', cx: x, cy: y, r: i % 3 ? 1.6 : 2.4 })),
    s('path', { class: 'ob-mapa-linha', d: 'M34 36L48 30L60 44L76 34L88 52' }),
    s('rect', { class: 'ob-rolo', x: 12, y: 18, width: 12, height: 60, rx: 6 }),
    s('rect', { class: 'ob-rolo', x: 96, y: 18, width: 12, height: 60, rx: 6 }),
    s('circle', { class: 'ob-ponta', cx: 18, cy: 16, r: 3.5 }), s('circle', { class: 'ob-ponta', cx: 102, cy: 16, r: 3.5 })],
  // bússola de latão
  diagnostico: () => [
    s('ellipse', { class: 'ob-sombra-e', cx: 60, cy: 80, rx: 34, ry: 5 }),
    s('circle', { class: 'ob-latao', cx: 60, cy: 46, r: 32 }),
    s('circle', { class: 'ob-mostrador', cx: 60, cy: 46, r: 25 }),
    s('path', { class: 'ob-rosa', d: 'M60 24L64 46L60 68L56 46ZM38 46L60 42L82 46L60 50Z' }),
    s('path', { class: 'ob-agulha', d: 'M60 26L65 46H55Z' }),
    s('circle', { class: 'ob-pino', cx: 60, cy: 46, r: 3 }),
    s('circle', { class: 'ob-latao', cx: 60, cy: 11, r: 5 })],
  // diário encadernado em couro, com fita e estrela na capa
  caderno: () => [
    s('path', { class: 'ob-sombra', d: 'M22 80h80' }),
    s('path', { class: 'ob-paginas', d: 'M30 16h64l6 6v54H36l-6-6z' }),
    s('path', { class: 'ob-couro', d: 'M24 12h64a4 4 0 0 1 4 4v56a4 4 0 0 1-4 4H24z' }),
    s('rect', { class: 'ob-lombada', x: 24, y: 12, width: 10, height: 64 }),
    s('rect', { class: 'ob-moldura', x: 42, y: 22, width: 40, height: 44, rx: 2 }),
    s('path', { class: 'ob-estrela-capa', d: 'M62 30l3 8 8 1-6 5 2 8-7-4-7 4 2-8-6-5 8-1z' }),
    s('path', { class: 'ob-fita', d: 'M76 76v12l4-4 4 4V76' })],
  // gaveta de espécimes entreaberta, com estrelas guardadas
  colecao: () => [
    s('path', { class: 'ob-sombra', d: 'M10 82h100' }),
    s('path', { class: 'ob-gaveta-dentro', d: 'M18 20h84l-6 18H24z' }),
    [[34, 30], [50, 29], [66, 29], [82, 30]].map(([x, y]) => s('circle', { class: 'ob-especime', cx: x, cy: y, r: 3.2 })),
    s('rect', { class: 'ob-gaveta', x: 12, y: 36, width: 96, height: 42, rx: 4 }),
    s('rect', { class: 'ob-etiqueta', x: 44, y: 44, width: 32, height: 14, rx: 2 }),
    s('path', { class: 'ob-puxador', d: 'M50 66q10 8 20 0' })],
  // pergaminho enrolado com fita e selo de cera
  certificado: () => [
    s('path', { class: 'ob-sombra', d: 'M14 80h92' }),
    s('rect', { class: 'ob-perg', x: 16, y: 30, width: 88, height: 30, rx: 15 }),
    s('ellipse', { class: 'ob-perg-ponta', cx: 98, cy: 45, rx: 6, ry: 15 }),
    s('path', { class: 'ob-perg-fita', d: 'M54 30v30M62 30v30' }),
    s('path', { class: 'ob-perg-fita', d: 'M58 60l-8 20M58 60l8 20' }),
    s('circle', { class: 'ob-selo', cx: 58, cy: 60, r: 10 }),
    s('path', { class: 'ob-selo-marca', d: 'M58 54l2 4 4 .5-3 3 .8 4-3.8-2-3.8 2 .8-4-3-3 4-.5z' })],
};
export const objetoSVG = k => s('svg', { class: `obj-svg obj-${k}`, viewBox: '0 0 120 92', 'aria-hidden': 'true' }, OBJ[k]());

export function objetosDaMesa(itens) {
  return h('ul', { class: 'objetos' }, itens.map(({ k, href, rot, extra }) =>
    h('li', {}, h('a', { class: `objeto objeto-${k}`, href }, objetoSVG(k), h('span', { class: 'objeto-placa' }, rot), extra || null))));
}

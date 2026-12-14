// Owl.bi: entrada do jogo, no formato do Coral.py e do Silk.web.
// O endereço raiz abre o jogo: o Observatório Mercúrio à noite. A cúpula aberta mostra o céu com os 12 mundos como
// constelações (os que ainda não chegaram aparecem apagados, "em breve"), a Owl pousada no telescópio que aponta para o
// mundo escolhido, e ao lado o cartão "Começar a jornada" com nível, XP e sequência.
// Telas: #/ (início e mapa), #/licao/<id>, #/revisao, #/caderno, #/colecao, #/diagnostico, #/certificado.
import { t, tx, L, setLang, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico, owlViva, reagir } from './ui.js';
import * as E from './estado.js';
import { abrirLicao, nomeNivel } from './licao.js';
import { nivelPorXP, calibracao } from './logica.js';
import { cartaoRevisao, telaRevisao, itensDevidos } from './revisao.js';
import { secaoConquistas, calcularConquistas } from './conquistas.js';
import { iniciarConta, botaoConta } from './conta.js';
import { iniciarMetricas } from './metricas.js';
import { telaCertificado, cursoCompleto } from './certificado.js';
import { som, ligarSom, somLigado } from './audio.js';

const raiz = document.getElementById('app');
const CHAVE_IDIOMA = 'code-fauna-idioma'; // a mesma da ementa e do hub: o idioma acompanha a pessoa
let C = null, encerrarTela = null;

async function carregarConteudo() {
  const base = new URL('../../conteudo/', import.meta.url);
  const pega = async u => { const r = await fetch(new URL(u, base)); if (!r.ok) throw new Error(u); return r.json(); };
  const j = await pega('mundos.json');
  const jogaveis = j.mundos.filter(m => m.jogavel);
  const ordem = jogaveis.flatMap(m => [...m.licoes, m.desafio]);
  const licoes = Object.fromEntries(await Promise.all(ordem.map(async id => [id, await pega(`licoes/${id}.json`)])));
  return { mundos: j.mundos, licoes, ordem };
}

function aplicarAjustes() {
  const a = E.estado().ajustes;
  const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('alto-contraste', !!a.contraste);
  document.documentElement.classList.toggle('sem-movimento', a.animacoes === false || (a.animacoes == null && reduz));
  ligarSom(a.sons !== false);
}

function idiomaInicial() {
  const url = new URLSearchParams(location.search).get('lang');
  if (url === 'pt' || url === 'en') return url;
  const a = E.estado().ajustes.idioma;
  if (a) return a;
  try { const v = localStorage.getItem(CHAVE_IDIOMA); if (v === 'pt' || v === 'en') return v; } catch { /* sem armazenamento */ }
  return /^pt/i.test(navigator.language || '') ? 'pt' : 'en';
}

function trocarIdioma(l) {
  setLang(l);
  E.ajustar('idioma', l);
  try { localStorage.setItem(CHAVE_IDIOMA, l); } catch { /* sem armazenamento */ }
  montarTopo();
  rota();
}

// ---------- estado derivado ----------
const feita = id => E.concluida(id);
const totalFeitas = () => C.ordem.filter(feita).length;
// Uma lição abre quando a anterior foi concluída (a primeira está sempre aberta)
const liberada = id => { const i = C.ordem.indexOf(id); return i <= 0 || feita(C.ordem[i - 1]); };
const proxima = () => C.ordem.find(id => !feita(id)) || null;
const mundoDe = id => C.mundos.find(m => m.jogavel && (m.licoes.includes(id) || m.desafio === id));
const rotuloMundo = m => `${t('mundo', { n: m.numero })} · ${tx(m.titulo)}`;

// ---------- topo ----------
const ICONE_SOM = on => s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true', class: 'ic' },
  s('path', { d: 'M4 9h4l5-4v14l-5-4H4z', fill: 'currentColor' }),
  on ? s('path', { d: 'M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12', fill: 'none', stroke: 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round' })
    : s('path', { d: 'M16 9l5 6M21 9l-5 6', fill: 'none', stroke: 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round' }));
function montarTopo() {
  const topo = document.getElementById('topo');
  const st = E.estado();
  const btnSom = h('button', { class: 'botao-icone som-btn', type: 'button', 'aria-pressed': String(somLigado()), 'aria-label': t('sons'), title: t('sons'), onclick: () => {
    const v = !somLigado(); ligarSom(v); E.ajustar('sons', v); btnSom.setAttribute('aria-pressed', String(v)); limpar(btnSom).append(ICONE_SOM(v)); if (v) som('ligar');
  } }, ICONE_SOM(somLigado()));
  limpar(topo).append(h('div', { class: 'envelope topo-linha' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '<'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/', 'aria-label': 'Owl.bi' }, s('svg', { viewBox: '0 0 64 64', class: 'marca-icone', 'aria-hidden': 'true' }, s('use', { href: '#icone-app' })), h('span', { class: 'marca-txt', 'aria-hidden': 'true' }, 'Owl', h('b', {}, '.bi'))),
    h('div', { class: 'controles' },
      h('span', { class: 'pilula xp-pil', title: 'XP' }, h('b', {}, String(st.xp || 0)), ' XP'),
      h('span', { class: 'pilula seq-pil', title: L('Dias seguidos', 'Day streak') }, s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true', class: 'ic' }, s('path', { d: 'M12 2l2.4 6.3L21 9l-5 4.4L17.5 21 12 17.3 6.5 21 8 13.4 3 9l6.6-.7z', fill: 'currentColor' })),
        h('b', {}, String(E.sequencia())), h('span', { class: 'visualmente-oculto' }, L(' dias seguidos', ' day streak'))),
      btnSom,
      h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('ajustes'), title: t('ajustes'), onclick: abrirAjustes },
        s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true', class: 'ic' }, s('path', { d: 'M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zM19.4 13a7.5 7.5 0 0 0 0-2l2-1.6-2-3.4-2.4 1a7.6 7.6 0 0 0-1.7-1L15 3.5h-4L10.7 6a7.6 7.6 0 0 0-1.7 1l-2.4-1-2 3.4L6.6 11a7.5 7.5 0 0 0 0 2l-2 1.6 2 3.4 2.4-1c.5.4 1.1.7 1.7 1l.3 2.5h4l.3-2.5c.6-.3 1.2-.6 1.7-1l2.4 1 2-3.4z', fill: 'none', stroke: 'currentColor', 'stroke-width': 1.8, 'stroke-linejoin': 'round' }))),
      botaoConta(),
      h('div', { class: 'idioma', role: 'group', 'aria-label': 'Idioma / Language' },
        ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => trocarIdioma(l) }, l.toUpperCase()))))));
}

function abrirAjustes() {
  const a = E.estado().ajustes;
  const voltar = document.activeElement;
  const caixa = (rotulo, valor, aoMudar) => h('label', { class: 'ajuste' },
    h('input', { type: 'checkbox', checked: valor, onchange: e => { aoMudar(e.target.checked); aplicarAjustes(); montarTopo(); } }), h('span', {}, rotulo));
  let confirmar = false;
  const apagar = h('button', { class: 'btn perigo mini', type: 'button', onclick: () => {
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(); anunciar(t('apagado')); fechar(); montarTopo(); rota();
  } }, t('apagarProgresso'));
  const fechar = () => { dlg.close(); dlg.remove(); if (voltar?.isConnected) voltar.focus?.(); };
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('fechar'), onclick: () => fechar() }, '✕')),
    caixa(t('sons'), a.sons !== false, v => E.ajustar('sons', v)),
    caixa(t('textoMaior'), !!a.textoMaior, v => E.ajustar('textoMaior', v)),
    caixa(t('contraste'), !!a.contraste, v => E.ajustar('contraste', v)),
    caixa(t('animacoes'), !document.documentElement.classList.contains('sem-movimento'), v => E.ajustar('animacoes', v)),
    caixa(L('Métricas anônimas', 'Anonymous metrics'), a.metricas !== false, v => E.ajustar('metricas', v)),
    h('p', { class: 'small aj-nota' }, L('Contam, sem nome nem conta, em que passo as pessoas param e que erro mais confunde, para melhorar as lições. Nada do que você digita é enviado. Com “Não rastrear” ligado no navegador, nada sai.', 'They count, with no name or account, where people stop and which mistake confuses most, to improve the lessons. Nothing you type is sent. With “Do Not Track” on in your browser, nothing is sent.')),
    h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

// ---------- início: o Observatório Mercúrio ----------
// O céu da cúpula é o mapa: 12 constelações num caminho em zigue-zague (um ato por fileira). A constelação de cada mundo
// tem um desenho próprio; as concluídas brilham em ouro, a atual pulsa, as do MVP esperam acesas e as futuras ficam apagadas.
// O telescópio aponta para o mundo escolhido e a Owl, pousada nele, vira a cabeça para lá.
let mundoSel = null;
const feitasDe = m => (m.jogavel ? [...m.licoes, m.desafio] : []).filter(feita).length;
const totalDe = m => (m.jogavel ? m.licoes.length + 1 : 0);
const estadoMundo = (m, prox) => !m.jogavel ? 'breve' : feitasDe(m) === totalDe(m) ? 'feito' : prox && mundoDe(prox) === m ? 'atual' : liberada(m.licoes[0]) ? 'aberto' : 'fechado';

// desenho de cada constelação: estrelas (x, y relativos ao centro, raio 0..1) e as linhas entre elas
const CONST = {
  '01': { e: [[0, -26], [-22, 4], [22, 4], [0, 24]], l: [[0, 1], [0, 2], [1, 3], [2, 3]] },
  '02': { e: [[-26, -16], [-2, -20], [24, -12], [-14, 14], [16, 18]], l: [[0, 1], [1, 2], [0, 3], [3, 4], [2, 4]] },
  '03': { e: [[0, 0, 1], [0, -28], [27, -8], [17, 23], [-17, 23], [-27, -8]], l: [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5]] },
  '04': { e: [[22, -24], [-20, -24], [4, 0], [-20, 24], [22, 24]], l: [[0, 1], [1, 2], [2, 3], [3, 4]] },
  '05': { e: [[-24, -20], [24, -20], [24, 22], [-24, 22], [0, 0]], l: [[0, 1], [1, 2], [2, 3], [3, 0]] },
  '06': { e: [[-24, 22], [-24, -6], [-4, -20], [16, 0], [26, -24]], l: [[0, 1], [1, 2], [2, 3], [3, 4]] },
  '07': { e: [[-28, 10], [-12, -18], [4, 12], [20, -16], [30, 4]], l: [[0, 1], [1, 2], [2, 3], [3, 4]] },
  '08': { e: [[-24, 24], [-24, -2], [0, 24], [0, -26], [24, 24], [24, 6]], l: [[0, 1], [2, 3], [4, 5]] },
  '09': { e: [[-28, 18], [-10, 4], [6, 10], [28, -20], [22, -4]], l: [[0, 1], [1, 2], [2, 3], [2, 4]] },
  '10': { e: [[-26, -18], [24, -18], [24, 8], [-6, 8], [-20, 24]], l: [[0, 1], [1, 2], [2, 3], [3, 4], [3, 0]] },
  '11': { e: [[0, -28], [24, -14], [20, 14], [0, 28], [-20, 14], [-24, -14]], l: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0]] },
  '12': { e: [[0, -28], [8, -8], [28, -6], [12, 8], [18, 28], [0, 16], [-18, 28], [-12, 8], [-28, -6], [-8, -8]], l: [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7], [7, 8], [8, 9], [9, 0]] },
};
// posições no céu: computador (1000 x 560, o observatório à esquerda) e celular (400 x 640, o observatório embaixo)
const LAYOUT = {
  largo: { w: 1000, h: 560, nos: [[400, 92], [600, 92], [800, 92], [880, 210], [680, 210], [480, 210], [400, 328], [600, 328], [800, 328], [880, 446], [680, 446], [480, 446]], obs: { x: 30, y: 288, esc: 1 }, balao: { x: 40, y: 120 } },
  estreito: { w: 400, h: 640, nos: [[72, 70], [200, 70], [328, 70], [328, 180], [200, 180], [72, 180], [72, 290], [200, 290], [328, 290], [328, 400], [200, 400], [72, 400]], obs: { x: 6, y: 452, esc: .74 }, balao: { x: 196, y: 476 } },
};
const layoutAtual = () => (matchMedia('(max-width: 640px)').matches ? LAYOUT.estreito : LAYOUT.largo);

function poeiraDeEstrelas(w, hh, n, semente) {
  let a = semente;
  const r = () => { a = (a * 9301 + 49297) % 233280; return a / 233280; };
  return Array.from({ length: n }, (_, i) => s('circle', { class: `poeira p${i % 4}`, cx: (r() * w).toFixed(1), cy: (r() * hh * 0.92).toFixed(1), r: (0.5 + r() * 1.3).toFixed(2) }));
}

// o observatório: prédio com a cúpula aberta e o telescópio (a Owl fica pousada no tubo, num <foreignObject>-livre: HTML por cima)
function observatorio(o) {
  return s('g', { class: 'obs', transform: `translate(${o.x} ${o.y}) scale(${o.esc})` },
    s('path', { class: 'obs-colina', d: 'M-60 260C40 200 160 196 300 228C380 246 440 250 520 262V320H-60Z' }),
    s('rect', { class: 'obs-predio', x: 40, y: 150, width: 210, height: 110, rx: 6 }),
    s('rect', { class: 'obs-faixa', x: 40, y: 150, width: 210, height: 14 }),
    s('path', { class: 'obs-cupula', d: 'M30 152C30 70 260 70 260 152Z' }),
    s('path', { class: 'obs-fenda', d: 'M128 79C136 76 154 76 162 79L158 152H132Z' }),
    s('g', { class: 'obs-janelas' }, [70, 110, 180, 220].map(x => s('rect', { x, y: 190, width: 18, height: 30, rx: 9 }))),
    s('rect', { class: 'obs-porta', x: 130, y: 206, width: 30, height: 54, rx: 15 }),
    s('text', { class: 'obs-placa', x: 145, y: 176, 'text-anchor': 'middle' }, 'MERCÚRIO'),
    s('g', { class: 'obs-telescopio', transform: 'translate(145 118)' },
      s('g', { class: 'tubo' },
        s('rect', { class: 'tubo-corpo', x: -12, y: -14, width: 150, height: 28, rx: 8 }),
        s('rect', { class: 'tubo-anel', x: 106, y: -18, width: 18, height: 36, rx: 4 }),
        s('rect', { class: 'tubo-anel', x: 18, y: -16, width: 10, height: 32, rx: 3 }),
        s('circle', { class: 'tubo-lente', cx: 138, cy: 0, r: 13 })),
      s('circle', { class: 'tubo-eixo', cx: 0, cy: 0, r: 11 })));
}

function ceuObservatorio(prox, aoEscolher) {
  const L0 = layoutAtual();
  const caminho = L0.nos.map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' ');
  const feitosAte = C.mundos.findIndex(m => estadoMundo(m, prox) !== 'feito');
  const acesoAte = feitosAte < 0 ? L0.nos.length - 1 : feitosAte;
  const caminhoAceso = L0.nos.slice(0, acesoAte + 1).map((p, i) => `${i ? 'L' : 'M'}${p[0]} ${p[1]}`).join(' ');
  const svg = s('svg', { class: 'ceu-svg', viewBox: `0 0 ${L0.w} ${L0.h}`, 'aria-hidden': 'true', preserveAspectRatio: 'xMidYMid meet' },
    s('defs', {},
      s('radialGradient', { id: 'halo' }, s('stop', { offset: 0, 'stop-color': '#F0C76A', 'stop-opacity': '.55' }), s('stop', { offset: 1, 'stop-color': '#F0C76A', 'stop-opacity': '0' })),
      s('linearGradient', { id: 'via', x1: 0, y1: 0, x2: 1, y2: 1 }, s('stop', { offset: 0, 'stop-color': '#6CC3D5', 'stop-opacity': '.10' }), s('stop', { offset: .5, 'stop-color': '#9C8BD0', 'stop-opacity': '.12' }), s('stop', { offset: 1, 'stop-color': '#E6B347', 'stop-opacity': '.06' }))),
    s('path', { class: 'via-lactea', d: L0 === LAYOUT.largo ? 'M280 0C460 120 720 160 1000 120V250C760 300 500 260 280 110Z' : 'M0 120C140 180 260 160 400 90V200C260 260 120 260 0 230Z', fill: 'url(#via)' }),
    ...poeiraDeEstrelas(L0.w, L0.h, L0 === LAYOUT.largo ? 120 : 70, 7),
    L0 === LAYOUT.largo ? s('g', { class: 'lua' }, s('circle', { cx: L0.w - 70, cy: 60, r: 26, class: 'lua-disco' }), s('circle', { cx: L0.w - 58, cy: 52, r: 24, class: 'lua-sombra' })) : null,
    s('path', { class: 'cadente', d: L0 === LAYOUT.largo ? 'M560 30l-90 34' : 'M300 20l-70 26' }),
    s('path', { class: 'rota', d: caminho }),
    s('path', { class: 'rota acesa', d: caminhoAceso }),
    ...C.mundos.map((m, i) => {
      const [cx, cy] = L0.nos[i];
      const est = estadoMundo(m, prox);
      const k = CONST[m.numero] || CONST['01'];
      const esc = L0 === LAYOUT.largo ? 1 : 0.82;
      return s('g', { class: `constelacao c-${est} ${mundoSel === m.numero ? 'sel' : ''}`, transform: `translate(${cx} ${cy}) scale(${esc})`, 'data-mundo': m.numero },
        s('circle', { class: 'c-halo', r: 52, fill: 'url(#halo)' }),
        s('circle', { class: 'c-anel', r: 40 }),
        ...k.l.map(([a, b]) => s('line', { class: 'c-linha', x1: k.e[a][0], y1: k.e[a][1], x2: k.e[b][0], y2: k.e[b][1], pathLength: 100 })),
        ...k.e.map(([x, y, grande], j) => s('circle', { class: `c-estrela ${grande ? 'grande' : ''}`, cx: x, cy: y, r: grande ? 5.5 : 3.6, style: `animation-delay:${(j * 0.37 + i * 0.21) % 3}s` })),
        s('text', { class: 'c-num', y: 58, 'text-anchor': 'middle' }, m.numero),
        s('text', { class: 'c-nome', y: 74, 'text-anchor': 'middle' }, tx(m.titulo)));
    }),
    observatorio(L0.obs));
  // botões por cima das constelações (o desenho é só enfeite; o botão diz tudo)
  const botoes = C.mundos.map((m, i) => {
    const [cx, cy] = L0.nos[i];
    const est = estadoMundo(m, prox);
    const rot = { feito: L('concluído', 'complete'), atual: L('você está aqui', 'you are here'), aberto: L('liberado', 'unlocked'), fechado: L('abre em ordem', 'opens in order'), breve: t('emBreve') }[est];
    return h('button', { type: 'button', class: `c-botao c-${est}`, style: `left:${(cx / L0.w) * 100}%;top:${((cy + 8) / L0.h) * 100}%`, 'aria-pressed': String(mundoSel === m.numero),
      'aria-label': `${rotuloMundo(m)}: ${rot}${m.jogavel ? L(`, ${feitasDe(m)} de ${totalDe(m)}`, `, ${feitasDe(m)} of ${totalDe(m)}`) : ''}`,
      onclick: () => aoEscolher(m, true) });
  });
  // a Owl, pousada no telescópio
  const owl = owlViva('owl-ceu');
  const pos = L0.obs;
  const owlPos = h('div', { class: 'owl-pouso', style: `left:${((pos.x + 112 * pos.esc) / L0.w) * 100}%;top:${((pos.y + 104 * pos.esc) / L0.h) * 100}%;width:${(150 * pos.esc / L0.w) * 100}%` }, owl);
  const balao = h('div', { class: 'balao-owl', style: `left:${(L0.balao.x / L0.w) * 100}%;top:${(L0.balao.y / L0.h) * 100}%` }, h('p', { class: 'balao-quem' }, 'Owl'), h('p', { class: 'balao-txt', 'aria-live': 'polite' }));
  const cena = h('div', { class: 'ceu', role: 'group', 'aria-label': L('Mapa do céu: os 12 mundos', 'Sky map: the 12 worlds') }, svg, ...botoes, owlPos, balao);
  cena.apontar = numero => {
    const i = C.mundos.findIndex(m => m.numero === numero);
    if (i < 0) return;
    const [nx, ny] = L0.nos[i];
    const ox = pos.x + 145 * pos.esc, oy = pos.y + 118 * pos.esc;
    const ang = Math.atan2(ny - oy, nx - ox) * 180 / Math.PI;
    svg.querySelector('.tubo')?.style.setProperty('transform', `rotate(${Math.max(-80, Math.min(-8, ang)).toFixed(1)}deg)`);
    svg.querySelectorAll('.constelacao').forEach(g => g.classList.toggle('sel', g.dataset.mundo === numero));
    botoes.forEach((b, k) => b.setAttribute('aria-pressed', String(C.mundos[k].numero === numero)));
  };
  cena.falar = texto => {
    const el = balao.querySelector('.balao-txt');
    el.textContent = texto;
    balao.classList.remove('entra'); void balao.offsetWidth; balao.classList.add('entra');
  };
  cena.owl = owl;
  return cena;
}

function cartaoJornada(prox) {
  const st = E.estado();
  const def = prox ? C.licoes[prox] : null;
  const m = prox ? mundoDe(prox) : null;
  const nv = nivelPorXP(st.xp || 0);
  const feitas = totalFeitas();
  const comecou = feitas > 0 || Object.values(st.licoes).some(l => l.passo > 0);
  const devidas = itensDevidos(C).length;
  const atalho = (href, ic, rot, extra) => h('li', {}, h('a', { class: 'atalho', href }, h('span', { class: 'atalho-rot' }, icone(ic), rot), extra || null));
  return h('section', { class: 'cartao-jornada', 'aria-labelledby': 'jr-t' },
    def ? h('p', { class: 'kicker' }, `${rotuloMundo(m)} · ${def.tipo === 'desafio' ? L('Desafio', 'Challenge') : L(`uns ${def.minutos} min`, `about ${def.minutos} min`)}`)
      : h('p', { class: 'kicker' }, L('Mundos 01 a 04 concluídos', 'Worlds 01 to 04 complete')),
    h('h2', { id: 'jr-t' }, def ? tx(def.titulo) : L('Você chegou ao fim do que já está no ar!', 'You reached the end of what is live!')),
    def ? rico(def.diario, 'p', { class: 'jr-diario' }) : null,
    def ? h('a', { class: 'btn primario grande', href: `#/licao/${prox}` }, comecou ? L('Continuar a jornada', 'Continue the journey') : L('Começar a jornada', 'Start the journey'))
      : h('a', { class: 'btn primario grande', href: '#/certificado' }, L('Ver o certificado', 'See the certificate')),
    h('div', { class: 'nivel-linha' },
      h('p', {}, h('b', {}, L(`Nível ${nv.nivel}`, `Level ${nv.nivel}`)), ' · ', nomeNivel(nv.nivel)),
      h('div', { class: 'barra-xp', role: 'progressbar', 'aria-label': L('XP até o próximo nível', 'XP to next level'), 'aria-valuemin': '0', 'aria-valuemax': String(nv.faixa), 'aria-valuenow': String(nv.dentro) }, h('i', { style: `width:${Math.round((nv.dentro / nv.faixa) * 100)}%` })),
      h('p', { class: 'small' }, L(`${nv.dentro}/${nv.faixa} XP · ${feitas}/${C.ordem.length} lições · ${E.sequencia()} ${E.sequencia() === 1 ? 'dia seguido' : 'dias seguidos'}`, `${nv.dentro}/${nv.faixa} XP · ${feitas}/${C.ordem.length} lessons · ${E.sequencia()} day streak`))),
    h('ul', { class: 'atalhos' },
      atalho('#/revisao', 'revisao', L('Revisão do dia', 'Daily review'), devidas ? h('span', { class: 'contagem' }, String(Math.min(devidas, 5)), h('span', { class: 'visualmente-oculto' }, L(' para hoje', ' due today'))) : null),
      atalho('#/diagnostico', 'diagnostico', L('Já sei um pouco', 'I know a bit')),
      atalho('#/caderno', 'caderno', L('Caderno', 'Notebook')),
      atalho('#/colecao', 'colecao', L('Coleção', 'Collection')),
      atalho('#/certificado', 'certificado', L('Certificado', 'Certificate'))),
    seletorMeta());
}

function seletorMeta() {
  const st = E.estado();
  const atual = st.meta?.porSemana || 0;
  const feitos = E.diasNaSemana();
  const nota = h('p', { class: 'small', id: 'meta-nota' });
  const escrever = m => { nota.textContent = m ? L(`${Math.min(feitos, m)} de ${m} dias nesta semana`, `${Math.min(feitos, m)} of ${m} days this week`) : L('Opcional: ninguém cobra.', 'Optional: nobody is counting.'); };
  const sel = h('select', { id: 'meta-semana', 'aria-describedby': 'meta-nota' },
    [0, 1, 2, 3, 5].map(n => h('option', { value: n, selected: n === atual }, n ? L(`${n} ${n === 1 ? 'dia' : 'dias'} por semana`, `${n} ${n === 1 ? 'day' : 'days'} a week`) : L('Sem meta', 'No goal'))));
  sel.addEventListener('change', () => { const m = Number(sel.value); E.definirMeta(m); escrever(m); anunciar(nota.textContent); });
  escrever(atual);
  return h('div', { class: 'meta-semana' }, h('label', { for: 'meta-semana' }, L('Meta semanal', 'Weekly goal')), sel, nota);
}

const ICONES = {
  revisao: 'M4 12a8 8 0 0 1 13.7-5.6L20 4v6h-6l2.3-2.3A6 6 0 1 0 18 12h2a8 8 0 0 1-16 0z',
  diagnostico: 'M5 4h14v2H5zM5 9h9v2H5zM5 14h14v2H5zM5 19h6v2H5zM17 8l2 2 3-4',
  caderno: 'M5 3h11l3 3v15H5zM8 8h8M8 12h8M8 16h5',
  colecao: 'M12 2l3 6 6 .9-4.5 4.3 1 6.3L12 16.6 6.5 19.5l1-6.3L3 8.9 9 8z', certificado: 'M4 4h16v12H4zM8 20l4-3 4 3M8 9h8M8 12h5',
};
const icone = k => s('svg', { viewBox: '0 0 24 24', class: 'ic', 'aria-hidden': 'true' }, s('path', { d: ICONES[k], fill: 'none', stroke: 'currentColor', 'stroke-width': 1.8, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }));
const glifo = m => s('svg', { class: 'mundo-glifo', viewBox: '0 0 32 32', 'aria-hidden': 'true' }, s('use', { href: `#g${m.numero}` }));

// o diário do mundo escolhido: as lições em trilha (ou as aulas previstas, se ainda não chegou)
function diarioMundo(m, prox) {
  const est = estadoMundo(m, prox);
  const cab = h('div', { class: 'diario-cab' }, glifo(m),
    h('div', {}, h('p', { class: 'kicker' }, `${t('mundo', { n: m.numero })} · ${L(`Ato ${m.ato}`, `Act ${m.ato}`)}`), h('h2', { id: 'diario-t' }, tx(m.titulo), h('span', { class: 'diario-nome', lang: 'en' }, ` · ${m.nome}`))),
    m.jogavel ? h('p', { class: 'diario-prog' }, L(`${feitasDe(m)} de ${totalDe(m)}`, `${feitasDe(m)} of ${totalDe(m)}`)) : h('span', { class: 'selo-breve' }, t('emBreve')));
  if (!m.jogavel) {
    return h('section', { class: 'diario diario-breve', 'aria-labelledby': 'diario-t', style: `--cor-mundo:${m.cor}` }, cab,
      h('p', { class: 'mundo-abertura' }, tx(m.competencia)),
      h('p', { class: 'small' }, L('Este mundo ainda não chegou ao céu do observatório. O que ele vai ensinar:', 'This world hasn\'t reached the observatory sky yet. What it will teach:')),
      h('ul', { class: 'aulas-futuras' }, (m.aulas || []).map(a => h('li', {}, tx(a)))));
  }
  const ids = [...m.licoes, m.desafio];
  return h('section', { class: `diario diario-${est}`, 'aria-labelledby': 'diario-t', style: `--cor-mundo:${m.cor}` }, cab,
    h('p', { class: 'mundo-abertura' }, tx(m.abertura)),
    h('ol', { class: 'trilha' }, ids.map((id, k) => {
      const d = C.licoes[id];
      const f = feita(id), atual = id === prox, aberta = liberada(id), desafio = d.tipo === 'desafio';
      const ic = f ? '✓' : desafio ? '★' : String(k + 1);
      const corpo = [h('span', { class: 'trilha-ic', 'aria-hidden': 'true' }, ic),
        h('span', { class: 'trilha-txt' }, desafio ? h('span', { class: 'trilha-tag' }, L('Desafio', 'Challenge')) : null, h('b', {}, tx(d.titulo)),
          h('span', { class: 'trilha-estado' }, f ? L('Concluída', 'Done') : atual ? L(`Próxima · uns ${d.minutos} min`, `Up next · about ${d.minutos} min`) : aberta ? L(`Liberada · uns ${d.minutos} min`, `Unlocked · about ${d.minutos} min`) : L('Abre quando você concluir a anterior', 'Opens once you finish the previous one')))];
      return h('li', { class: `trilha-item ${f ? 'feita' : ''} ${atual ? 'atual' : ''} ${desafio ? 'desafio' : ''}` },
        aberta ? h('a', { href: `#/licao/${id}` }, ...corpo) : h('span', { class: 'trilha-trancada' }, ...corpo));
    })));
}

function telaInicio() {
  const prox = proxima();
  const st = E.estado();
  const primeiraVisita = totalFeitas() === 0 && !Object.values(st.licoes).some(l => l.passo > 0);
  if (!mundoSel) mundoSel = prox ? mundoDe(prox).numero : '01';
  const diarioEl = h('div', { class: 'diario-area', 'aria-live': 'polite' });
  let cena;
  const escolher = (m, pelaPessoa = false) => {
    mundoSel = m.numero;
    cena.apontar(m.numero);
    limpar(diarioEl).append(diarioMundo(m, prox));
    if (pelaPessoa) {
      som('tique');
      const est = estadoMundo(m, prox);
      cena.falar(est === 'breve' ? L(`${tx(m.titulo)} ainda está chegando. Por enquanto, olhe o que ele vai ensinar.`, `${tx(m.titulo)} is still on its way. For now, see what it will teach.`)
        : est === 'feito' ? L(`${tx(m.titulo)}: constelação completa! Dá para rever qualquer lição.`, `${tx(m.titulo)}: constellation complete! You can revisit any lesson.`)
          : tx(m.abertura));
      reagir(cena.owl, est === 'breve' ? 'pensa' : 'feliz');
      if (matchMedia('(max-width: 900px)').matches) diarioEl.scrollIntoView({ behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth', block: 'start' });
    }
  };
  cena = ceuObservatorio(prox, escolher);
  limpar(raiz).append(
    h('h1', { class: 'visualmente-oculto', tabindex: '-1' }, L('Owl.bi: curso de Business Intelligence grátis', 'Owl.bi: free Business Intelligence course')),
    h('div', { class: 'envelope inicio' }, h('div', { class: 'cena' }, cena),
      cursoCompleto(C) ? h('a', { class: 'faixa-cert', href: '#/certificado' }, L('Você concluiu os quatro mundos! Ver e emitir o certificado', 'You completed all four worlds! View and issue the certificate')) : null,
      h('div', { class: 'inicio-baixo' }, cartaoJornada(prox), diarioEl)),
    rodape());
  escolher(C.mundos.find(m => m.numero === mundoSel) || C.mundos[0]);
  // falas da Owl: na primeira visita, três frases curtas; depois, a próxima parada
  const falas = primeiraVisita
    ? [L('Bem-vinda ao Observatório Mercúrio! Eu sou a Owl.', 'Welcome to the Mercury Observatory! I\'m Owl.'),
      L('Aqui ninguém confia em número bonito: a gente pergunta primeiro.', 'Here nobody trusts a pretty number: we ask first.'),
      L('Comece pela primeira constelação. Leva dois minutinhos.', 'Start with the first constellation. It takes two minutes.')]
    : [prox ? L(`Próxima parada: ${tx(C.licoes[prox].titulo)}.`, `Next stop: ${tx(C.licoes[prox].titulo)}.`) : L('Céu completo! Você terminou os quatro mundos.', 'Sky complete! You finished all four worlds.')];
  let k = 0;
  cena.falar(falas[0]);
  if (falas.length > 1) {
    const timer = setInterval(() => { if (!cena.isConnected || ++k >= falas.length) { clearInterval(timer); return; } cena.falar(falas[k]); }, 3600);
  }
  cena.owl.addEventListener('pointerenter', () => reagir(cena.owl, 'feliz'));
}

function rodape() {
  return h('footer', { class: 'rodape-jogo envelope' },
    h('p', {}, L('Owl.bi faz parte da Code Fauna: jogos gratuitos e open source para aprender tecnologia.', 'Owl.bi is part of Code Fauna: free, open-source games to learn technology.')),
    h('p', { class: 'rodape-links' },
      h('a', { href: 'ementa/' }, L('Ementa completa', 'Full syllabus')), ' · ',
      h('a', { href: '/code-fauna/privacidade/' + L('', '#en') }, L('Privacidade', 'Privacy')), ' · ',
      h('a', { href: '/code-fauna/termos/' + L('', '#en') }, L('Termos de uso', 'Terms of use')), ' · ',
      h('a', { href: 'https://github.com/YUCAVALCANTE/owl-bi' }, 'GitHub'), ' · ',
      h('button', { type: 'button', class: 'link-btn', onclick: abrirAjustes }, t('apagarProgresso'))));
}

// ---------- caderno de conceitos ----------
function telaCaderno() {
  const st = E.estado();
  const cal = calibracao(st.previsoes || []);
  const nomes = [t('certeza1'), t('certeza2'), t('certeza3')];
  const blocos = C.mundos.filter(m => m.jogavel).map(m => {
    const ids = [...m.licoes, m.desafio];
    const termos = ids.filter(feita).flatMap(id => (C.licoes[id].cartoes || []).filter(c => c.termo).map(c => c.termo));
    const regras = ids.filter(feita).map(id => C.licoes[id].diario).filter(Boolean);
    return h('section', { class: 'caderno-mundo', style: `--cor-mundo:${m.cor}` },
      h('h2', {}, glifo(m), rotuloMundo(m)),
      termos.length ? h('dl', { class: 'termos' }, termos.flatMap(tm => [h('dt', {}, tx(tm.termo)), h('dd', {}, tx(tm.def))]))
        : h('p', { class: 'vazio-txt' }, L('Página em branco: conclua uma lição deste mundo para as palavras aparecerem aqui.', 'Blank page: complete a lesson in this world for its words to show up here.')),
      regras.length ? h('ul', { class: 'regras' }, regras.map(r => rico(r, 'li'))) : null);
  });
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
    h('h1', { tabindex: '-1' }, L('Caderno de conceitos', 'Concept notebook')),
    h('p', { class: 'lead' }, L('As palavras e as regras de cada lição concluída, para consultar quando quiser.', 'The words and rules from each completed lesson, to look up whenever you like.')),
    ...blocos,
    h('section', { class: 'cartao calibracao', 'aria-labelledby': 'cal-t' },
      h('h2', { id: 'cal-t' }, L('Suas previsões', 'Your predictions')),
      cal.total ? h('table', { class: 'tab-dados tab-mini' },
        h('caption', {}, L('Acertos por grau de certeza', 'Hits by level of confidence')),
        h('thead', {}, h('tr', {}, [L('Certeza', 'Confidence'), L('Previsões', 'Predictions'), L('Certas', 'Right')].map(c => h('th', { scope: 'col' }, c)))),
        h('tbody', {}, cal.niveis.map((n, k) => h('tr', {}, h('th', { scope: 'row' }, nomes[k]), h('td', { class: 'num' }, n.total), h('td', { class: 'num' }, n.certas)))))
        : h('p', { class: 'vazio-txt' }, L('Antes de cada bancada você faz uma previsão. Aqui aparece o quanto a sua certeza combina com os acertos.', 'Before each bench you make a prediction. This is where you see how well your confidence matches your hits.')),
      cal.surpresas ? h('p', { class: 'small' }, L(`Surpresas que ensinaram (tinha certeza e não era): ${cal.surpresas}.`, `Surprises that taught you (sure, but it wasn't so): ${cal.surpresas}.`)) : null)));
}

function telaColecao() {
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
    h('h1', { tabindex: '-1' }, L('Coleção', 'Collection')),
    secaoConquistas(C, E.estado())));
}

// ---------- diagnóstico "Já sei um pouco" ----------
// Escolha até onde pular: duas perguntas de cada mundo anterior. Acertando 3 de cada 4, os mundos anteriores ficam concluídos.
function telaDiagnostico(alvo) {
  const jog = C.mundos.filter(m => m.jogavel);
  const k = jog.findIndex(m => m.numero === alvo);
  if (k <= 0) {
    limpar(raiz).append(h('article', { class: 'pagina envelope' },
      h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
      h('h1', { tabindex: '-1' }, L('Já sei um pouco', 'I know a bit')),
      h('p', { class: 'lead' }, L('Se você já trabalha com indicadores e modelos, pode pular mundos. Responda duas perguntas de cada mundo anterior; acertando 3 de cada 4, eles ficam concluídos e você começa direto no mundo escolhido.', 'If you already work with indicators and models, you can skip worlds. Answer two questions from each earlier world; get 3 out of every 4 right and they are marked complete, so you start straight in the chosen world.')),
      h('ul', { class: 'diag-lista' }, jog.slice(1).map(m => h('li', {}, h('a', { class: 'diag-op', href: `#/diagnostico/${m.numero}` }, glifo(m),
        h('span', {}, h('b', {}, L(`Começar no ${rotuloMundo(m)}`, `Start at ${rotuloMundo(m)}`)), h('span', { class: 'small' }, L(`${(jog.indexOf(m)) * 2} perguntas`, `${jog.indexOf(m) * 2} questions`))))))),
      h('p', { class: 'small' }, L('Errou? Sem problema: nada se perde, e você começa do Mundo 01 com tudo liberado em ordem.', 'Missed some? No problem: nothing is lost, and you start from World 01 in order.'))));
    return null;
  }
  const exs = jog.slice(0, k).flatMap(m => m.licoes.slice(0, 2).map(id => {
    const d = C.licoes[id];
    const ex = (d.exercicios || []).find(e => ['escolha', 'numero'].includes(e.tipo));
    return ex ? { ...ex, _origem: d.titulo, quem: ex.quem || d.quem, pistas: [] } : null;
  })).filter(Boolean);
  let certas = 0;
  return abrirLicao({ id: 'diagnostico', tipo: 'revisao', titulo: { pt: 'Diagnóstico', en: 'Placement test' }, exercicios: exs }, raiz, {
    C, mundo: L('Diagnóstico', 'Placement test'), aoSair: () => { location.hash = '#/'; },
    revisao: {
      aoResponder: (ex, ok) => { if (ok) certas++; },
      aoFim: ({ palco, botao }) => {
        const passou = certas >= Math.ceil(exs.length * 0.75);
        if (passou) {
          const ids = jog.slice(0, k).flatMap(m => [...m.licoes, m.desafio]);
          E.liberarPorDiagnostico(ids, alvo);
          E.ganharXP(10);
        }
        limpar(palco).append(h('section', { class: 'fim-licao' },
          h('p', { class: 'kicker' }, L('Diagnóstico', 'Placement test')),
          h('h2', { tabindex: '-1' }, L(`Você acertou ${certas} de ${exs.length}`, `You got ${certas} of ${exs.length}`)),
          h('p', {}, passou ? L(`Mundos anteriores concluídos. Você começa no Mundo ${alvo}. Se quiser, as lições puladas continuam abertas para rever.`, `Earlier worlds marked complete. You start at World ${alvo}. The skipped lessons stay open if you want to revisit them.`)
            : L('Ainda não deu para pular, e tudo bem: começar do Mundo 01 vai ser rápido para você. As primeiras lições levam poucos minutos.', 'Not enough to skip yet, and that is fine: starting from World 01 will be quick for you. The first lessons take just a few minutes.'))));
        palco.querySelector('h2').focus();
        som(passou ? 'fim' : 'passo');
        botao(passou ? L('Ir para o mapa', 'Go to the map') : L('Começar do Mundo 01', 'Start from World 01'), () => { location.hash = passou ? '#/' : `#/licao/${C.ordem[0]}`; });
      },
    },
  });
}

// ---------- rotas ----------
function rota() {
  encerrarTela?.(); encerrarTela = null;
  document.body.classList.remove('em-foco');
  montarTopo();
  const [, tela, id] = (location.hash || '').match(/^#\/([\w-]+)(?:\/([\w-]+))?/) || [];
  document.title = t('titulo');
  const voltar = () => { location.hash = '#/'; };
  if (tela === 'licao' && C.licoes[id]) {
    if (!liberada(id)) { location.replace('#/'); return; }
    const def = C.licoes[id], m = mundoDe(id);
    const i = C.ordem.indexOf(id), prox = C.ordem[i + 1];
    document.title = `${tx(def.titulo)} · Owl.bi`;
    encerrarTela = abrirLicao(def, raiz, { C, mundo: tx(m.titulo), aoSair: () => { montarTopo(); voltar(); }, proxima: prox ? () => { montarTopo(); location.hash = `#/licao/${prox}`; } : null });
  } else if (tela === 'revisao') {
    document.title = `${L('Revisão', 'Review')} · Owl.bi`;
    encerrarTela = telaRevisao(C, raiz, { aoSair: () => { montarTopo(); voltar(); } });
  } else if (tela === 'diagnostico') {
    document.title = `${L('Diagnóstico', 'Placement test')} · Owl.bi`;
    encerrarTela = telaDiagnostico(id);
  } else if (tela === 'caderno') {
    document.title = `${L('Caderno de conceitos', 'Concept notebook')} · Owl.bi`;
    telaCaderno();
  } else if (tela === 'colecao') {
    document.title = `${L('Coleção', 'Collection')} · Owl.bi`;
    telaColecao();
  } else if (tela === 'certificado') {
    document.title = `${L('Certificado', 'Certificate')} · Owl.bi`;
    telaCertificado(C, raiz);
  } else telaInicio();
  const foco = raiz.querySelector('h1');
  if (foco) foco.focus({ preventScroll: true });
  scrollTo(0, 0);
}

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial());
  aplicarAjustes();
  montarTopo();
  try { C = await carregarConteudo(); }
  catch { limpar(raiz).append(h('div', { class: 'envelope vazio' }, h('p', {}, t('erroCarregar')), h('button', { class: 'btn primario', type: 'button', onclick: () => location.reload() }, L('Tentar de novo', 'Try again')))); return; }
  addEventListener('hashchange', rota);
  // o céu tem dois desenhos (computador e celular): ao cruzar a largura, redesenha o início
  matchMedia('(max-width: 640px)').addEventListener('change', () => { if (!/^#\/(licao|revisao|diagnostico)/.test(location.hash)) rota(); });
  rota();
  iniciarMetricas();
  iniciarConta(() => {
    montarTopo();
    const tela = (location.hash.match(/^#\/([\w-]+)/) || [])[1];
    if (!['licao', 'revisao', 'diagnostico'].includes(tela)) rota();
  });
}
iniciar();

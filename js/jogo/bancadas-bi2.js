// Owl.bi: as bancadas dos mundos 05 a 12 (as dos mundos 01 a 04 ficam em bancadas-bi.js). Cada uma devolve { el, pronta() }.
// - grafico:   desenha um gráfico (barras, linha, cascata, pizza, cartão) para olhar; com def.escolher, a pessoa escolhe o tipo certo;
// - periodo:   marcar meses num calendário para montar períodos (YTD, mês contra mês, ano contra ano, períodos equivalentes);
// - painel:    montar um painel encaixando visuais nas áreas certas (resumo em cima, tendência, detalhe embaixo);
// - dax:       laboratório de medidas: escolher a fórmula que dá o resultado pedido em todas as linhas da matriz;
// - ponte:     a ponte de variação (cascata): preencher os efeitos volume, preço e mix até a ponte fechar;
// - previsao:  escolher a linha de base e ver o erro contra o que aconteceu de verdade;
// - segmentar: abrir a variação por uma dimensão até achar onde ela mora.
// Todo gráfico tem texto equivalente (uma tabela escondida para leitor de tela) e cor nunca é o único sinal.
import { tx, L, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico } from './ui.js';
import { som } from './audio.js';
import { lerNumero } from './logica.js';
import * as B from './bi.js';

let serial = 0;
const sem = () => document.documentElement.classList.contains('sem-movimento');
const espera = ms => new Promise(r => setTimeout(r, sem() ? 0 : ms));
const fmt = (v, tipo = 'num', casas) => B.formatar(v, tipo, getLang(), casas);
const sinal = (v, tipo) => (v == null ? fmt(v) : (v > 0 ? '+' : v < 0 ? '−' : '') + fmt(Math.abs(v), tipo));
const limpo = x => String(tx(x) ?? '').replace(/\*\*/g, '');

// ---------- gráficos em SVG ----------
// def: { tipo: 'barras' | 'linha' | 'cascata' | 'pizza' | 'cartao' | 'tabela', titulo, formato, pontos: [{ rot, v, destaque? }],
//        eixoZero (barras; padrão true), prev: [{ rot, v }] e banda: [[lo, hi]] (linha), passos: [{ rot, v, total? }] (cascata) }
const W = 560, H = 260, M = { e: 54, d: 14, t: 18, b: 42 };
function escala(min, max, a, b) { return v => a + ((v - min) / (max - min || 1)) * (b - a); }
function marcasY(min, max) {
  const passo = (() => { const r = (max - min) / 4; const p = 10 ** Math.floor(Math.log10(r || 1)); return [1, 2, 2.5, 5, 10].map(k => k * p).find(k => k >= r) || r; })();
  const out = []; for (let v = Math.ceil(min / passo) * passo; v <= max + 1e-9; v += passo) out.push(+v.toFixed(6));
  return out;
}
function eixos(y, ticks, formato) {
  return s('g', { class: 'gr-eixo' }, ticks.map(v => s('g', {},
    s('line', { x1: M.e, x2: W - M.d, y1: y(v), y2: y(v), class: v === 0 ? 'gr-zero' : 'gr-grade' }),
    s('text', { x: M.e - 6, y: y(v) + 4, 'text-anchor': 'end', class: 'gr-rot-y' }, fmt(v, formato === 'moeda' ? 'num' : formato, 0)))));
}
function rotX(x, texto, yBase) { return s('text', { x, y: yBase, 'text-anchor': 'middle', class: 'gr-rot-x' }, texto); }

export function desenharGrafico(def) {
  const tipo = def.tipo === 'grafico' ? def.forma || 'barras' : def.forma || def.tipo;
  const formato = def.formato || 'num';
  const pts = (def.pontos || []).map(p => ({ ...p, rot: limpo(p.rot) }));
  const titulo = limpo(def.titulo) || L('Gráfico', 'Chart');
  let corpo = [];
  let resumo = '';
  if (tipo === 'cartao') {
    const p = pts[0] || {};
    return h('figure', { class: 'gr gr-cartao' }, h('figcaption', {}, titulo), h('p', { class: 'gr-kpi' }, fmt(p.v, formato)),
      p.rot ? h('p', { class: 'gr-kpi-rot' }, p.rot) : null);
  }
  if (tipo === 'tabela') {
    return h('figure', { class: 'gr gr-tabela' }, h('figcaption', {}, titulo),
      h('table', { class: 'tab-dados tab-bi tab-mini' }, h('tbody', {}, pts.map(p => h('tr', {}, h('th', { scope: 'row' }, p.rot), h('td', { class: 'num' }, fmt(p.v, formato)))))));
  }
  if (tipo === 'barras') {
    const vals = pts.map(p => p.v);
    const zero = def.eixoZero !== false;
    const max = Math.max(...vals), minDados = Math.min(...vals);
    const min = zero ? Math.min(0, minDados) : minDados - (max - minDados) * 0.15;
    const y = escala(min, max * 1.08, H - M.b, M.t);
    const ticks = zero ? marcasY(min, max * 1.08) : [min, (min + max) / 2, max].map(v => Math.round(v));
    const bw = (W - M.e - M.d) / pts.length;
    corpo = [eixos(y, ticks, formato), ...pts.map((p, i) => {
      const x = M.e + i * bw + bw * 0.18, yv = y(p.v), y0 = y(Math.max(min, 0));
      return s('g', { class: `gr-barra ${p.destaque ? 'destaque' : ''}` },
        s('rect', { x, y: Math.min(yv, y0), width: bw * 0.64, height: Math.max(1, Math.abs(y0 - yv)), rx: 3 }),
        s('text', { x: x + bw * 0.32, y: Math.min(yv, y0) - 5, 'text-anchor': 'middle', class: 'gr-val' }, fmt(p.v, formato, 0)),
        rotX(x + bw * 0.32, p.rot, H - M.b + 16));
    })];
    if (!zero) corpo.push(s('text', { x: M.e + 4, y: H - M.b - 6, class: 'gr-aviso' }, L('eixo não começa no zero', 'axis does not start at zero')));
  } else if (tipo === 'linha') {
    const prev = (def.prev || []).map(p => ({ ...p, rot: limpo(p.rot) }));
    const banda = def.banda || [];
    const todos = [...pts.map(p => p.v), ...prev.map(p => p.v), ...banda.flat(), ...(def.sobre?.vals || [])].filter(v => v != null);
    const max = Math.max(...todos), min = def.eixoZero === false ? Math.min(...todos) * 0.9 : Math.min(0, ...todos);
    const n = pts.length + prev.length;
    const x = i => M.e + 12 + (i / Math.max(1, n - 1)) * (W - M.e - M.d - 24);
    const y = escala(min, max * 1.08, H - M.b, M.t);
    const caminho = lista => lista.map(([i, v], k) => `${k ? 'L' : 'M'}${x(i).toFixed(1)} ${y(v).toFixed(1)}`).join(' ');
    const passoRot = Math.ceil(n / 12);
    corpo = [eixos(y, marcasY(min, max * 1.08), formato),
      banda.length ? s('path', { class: 'gr-banda', d: `${banda.map(([, hi], k) => `${k ? 'L' : 'M'}${x(pts.length + k).toFixed(1)} ${y(hi).toFixed(1)}`).join(' ')} ${banda.map(([lo], k) => `L${x(pts.length + banda.length - 1 - k).toFixed(1)} ${y(banda[banda.length - 1 - k][0]).toFixed(1)}`).join(' ')}Z` }) : null,
      s('path', { class: 'gr-linha', d: caminho(pts.map((p, i) => [i, p.v]).filter(([, v]) => v != null)) }),
      prev.length ? s('path', { class: 'gr-linha gr-prev', d: caminho([[pts.length - 1, pts[pts.length - 1].v], ...prev.map((p, k) => [pts.length + k, p.v])]) }) : null,
      def.sobre ? s('path', { class: 'gr-linha gr-prev', d: caminho(def.sobre.vals.map((v, k) => [def.sobre.inicio + k, v])) }) : null,
      ...(def.sobre ? def.sobre.vals.map((v, k) => s('rect', { class: 'gr-ponto-prev', x: x(def.sobre.inicio + k) - 3.5, y: y(v) - 3.5, width: 7, height: 7, transform: `rotate(45 ${x(def.sobre.inicio + k)} ${y(v)})` })) : []),
      ...pts.map((p, i) => p.v == null ? null : s('circle', { class: `gr-ponto ${p.destaque ? 'destaque' : ''}`, cx: x(i), cy: y(p.v), r: p.destaque ? 5 : 3.2 })),
      ...[...pts, ...prev].map((p, i) => (i % passoRot === 0 || i === n - 1 ? rotX(x(i), p.rot, H - M.b + 16) : null))];
  } else if (tipo === 'cascata') {
    const passos = (def.passos || []).map(p => ({ ...p, rot: limpo(p.rot) }));
    let acc = 0;
    const barras = passos.map(p => {
      if (p.total) { acc = p.v; return { ...p, de: 0, ate: p.v }; }
      const de = acc; acc += p.v ?? 0; return { ...p, de, ate: acc };
    });
    const vals = barras.flatMap(b => [b.de, b.ate]);
    const max = Math.max(...vals), minD = Math.min(...vals);
    const totais = barras.filter(b => b.total).map(b => b.ate);
    const min = def.eixoZero === false ? Math.max(0, minD - (max - minD) * 0.6) : Math.min(0, minD);
    const y = escala(min, max * 1.04, H - M.b, M.t);
    const bw = (W - M.e - M.d) / barras.length;
    corpo = [eixos(y, marcasY(min, max * 1.04), formato), ...barras.map((b, i) => {
      const x0 = M.e + i * bw + bw * 0.16, lo = Math.min(b.de, b.ate), hi = Math.max(b.de, b.ate);
      const cls = b.total ? 'total' : (b.v ?? 0) >= 0 ? 'sobe' : 'desce';
      const yTop = b.total ? y(b.ate) : y(hi), yBot = b.total ? y(Math.max(min, 0)) : y(lo);
      return s('g', { class: `gr-cascata ${cls} ${b.v == null ? 'gr-falta' : ''}` },
        s('rect', { x: x0, y: yTop, width: bw * 0.68, height: Math.max(2, yBot - yTop), rx: 3 }),
        i < barras.length - 1 && b.v != null ? s('line', { class: 'gr-ligacao', x1: x0 + bw * 0.68, x2: x0 + bw, y1: y(b.ate), y2: y(b.ate) }) : null,
        s('text', { x: x0 + bw * 0.34, y: yTop - 5, 'text-anchor': 'middle', class: 'gr-val' }, b.v == null ? '?' : b.total ? fmt(b.v, formato, 0) : sinal(b.v, formato === 'moeda' ? 'num' : formato)),
        rotX(x0 + bw * 0.34, b.rot, H - M.b + 16));
    })];
    void totais;
  } else if (tipo === 'pizza') {
    const total = pts.reduce((a, p) => a + p.v, 0) || 1;
    let ang = -Math.PI / 2;
    const cx = W / 2, cy = (H - 10) / 2, r = 100;
    corpo = pts.map((p, i) => {
      const a0 = ang, a1 = ang + (p.v / total) * Math.PI * 2; ang = a1;
      const grande = a1 - a0 > Math.PI ? 1 : 0;
      const pt = a => [cx + Math.cos(a) * r, cy + Math.sin(a) * r];
      const [x0, y0] = pt(a0), [x1, y1] = pt(a1), [xm, ym] = [cx + Math.cos((a0 + a1) / 2) * (r + 18), cy + Math.sin((a0 + a1) / 2) * (r + 18)];
      return s('g', { class: `gr-fatia f${i % 6}` }, s('path', { d: `M${cx} ${cy}L${x0.toFixed(1)} ${y0.toFixed(1)}A${r} ${r} 0 ${grande} 1 ${x1.toFixed(1)} ${y1.toFixed(1)}Z` }),
        s('text', { x: xm, y: ym + 4, 'text-anchor': xm < cx - 5 ? 'end' : xm > cx + 5 ? 'start' : 'middle', class: 'gr-rot-x' }, p.rot));
    });
  }
  resumo = pts.map(p => `${p.rot}: ${fmt(p.v, formato)}`).join('; ');
  const tab = h('table', { class: 'visualmente-oculto' }, h('caption', {}, titulo),
    h('tbody', {}, [...pts, ...(def.prev || []).map(p => ({ ...p, rot: `${limpo(p.rot)} (${L('previsão', 'forecast')})` })), ...(def.passos || []).map(p => ({ rot: limpo(p.rot), v: p.v }))]
      .map(p => h('tr', {}, h('th', { scope: 'row' }, p.rot), h('td', {}, fmt(p.v, formato))))));
  return h('figure', { class: `gr gr-${tipo}` }, h('figcaption', {}, titulo),
    s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'gr-svg', role: 'img', 'aria-label': `${titulo}. ${resumo}` }, corpo), tab);
}

// 1. Gráfico: só de olhar, ou (def.escolher) a pessoa escolhe o tipo de gráfico que responde à pergunta
const NOMES_GRAFICO = {
  barras: ['Barras', 'Bar chart'], linha: ['Linha', 'Line chart'], pizza: ['Pizza', 'Pie chart'], cartao: ['Cartão (um número)', 'Card (one number)'],
  tabela: ['Tabela', 'Table'], cascata: ['Cascata', 'Waterfall'],
};
export function grafico(def, ctx) {
  if (!def.escolher) return { el: h('div', { class: 'bancada-grafico' }, desenharGrafico(def)), pronta: () => true };
  let escolha = null, feita = false;
  const area = h('div', { class: 'gr-area' });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const grupo = h('div', { class: 'gr-tipos', role: 'radiogroup', 'aria-label': L('Tipos de gráfico', 'Chart types') });
  const botoes = def.escolher.map(tp => h('button', { type: 'button', role: 'radio', 'aria-checked': 'false', class: 'chip gr-tipo', 'data-tipo': tp, onclick: () => escolher(tp) },
    s('svg', { viewBox: '0 0 24 24', class: 'ic', 'aria-hidden': 'true' }, s('use', { href: `#vis-${tp}` })), L(...NOMES_GRAFICO[tp])));
  grupo.append(...botoes);
  function escolher(tp) {
    if (feita) return;
    escolha = tp; som('clique');
    botoes.forEach(b => b.setAttribute('aria-checked', String(b.dataset.tipo === tp)));
    limpar(area).append(desenharGrafico({ ...def, forma: tp, tipo: tp }));
    limpar(ret);
    conferir.disabled = false;
  }
  const conferir = h('button', { class: 'btn alt', type: 'button', disabled: true, onclick: async () => {
    if (!escolha || feita) return;
    const fb = def.fb?.[escolha];
    if (escolha === def.certo) {
      feita = true; som('ok'); conferir.disabled = true;
      botoes.forEach(b => { b.disabled = true; });
      limpar(ret).append(h('p', { class: 'ok' }, limpo(fb) || L('Esse gráfico responde à pergunta.', 'That chart answers the question.')));
      await espera(300); ctx.aoMeta();
    } else {
      som('erro');
      limpar(ret).append(h('p', {}, fb ? rico(fb, 'span') : L('Esse gráfico não ajuda a responder essa pergunta.', 'That chart doesn\'t help answer this question.')));
      ctx.aoErro?.(`grafico:${escolha}`);
    }
  } }, L('Usar este gráfico', 'Use this chart'));
  limpar(area).append(h('p', { class: 'gr-vazio' }, L('Escolha um tipo de gráfico para ver como os dados ficam.', 'Choose a chart type to see how the data looks.')));
  return { el: h('div', { class: 'bancada-grafico' }, grupo, area, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 2. Período: um calendário de meses com o valor de cada um.
//    def.serie { '2025-01': v, ... }, def.parciais ['2026-07'] (mês incompleto), def.periodos [{ id, rot, alvo: [meses] }] (1 ou 2),
//    def.formato, def.fbParcial (texto quando a pessoa inclui um mês incompleto). Toque nos meses para pôr no período ativo.
// =====================================================================
const MESES = { pt: ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'], en: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'] };
const nomeMes = k => `${MESES[getLang()][Number(k.slice(5)) - 1]} ${k.slice(0, 4)}`;
export function periodo(def, ctx) {
  const id = `pe${++serial}`;
  const chaves = Object.keys(def.serie).sort();
  const anos = [...new Set(chaves.map(k => k.slice(0, 4)))];
  const max = Math.max(...Object.values(def.serie).filter(v => v != null));
  const formato = def.formato || 'num';
  const per = def.periodos.map(p => ({ ...p, meses: new Set(p.inicial || []) }));
  let ativo = 0, feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const resumo = h('div', { class: 'pe-resumo', 'aria-live': 'polite' });
  const seletor = per.length > 1 ? h('div', { class: 'pe-ativo', role: 'radiogroup', 'aria-label': L('Qual período você está marcando', 'Which period you are marking') }) : null;
  const botoes = {};
  const grade = h('div', { class: 'pe-grade' }, anos.map(a => h('div', { class: 'pe-ano', role: 'group', 'aria-label': a },
    h('p', { class: 'pe-ano-rot' }, a),
    h('div', { class: 'pe-meses' }, chaves.filter(k => k.startsWith(a)).map(k => {
      const v = def.serie[k];
      const b = h('button', { type: 'button', class: `pe-mes ${def.parciais?.includes(k) ? 'parcial' : ''}`, 'data-mes': k, 'aria-pressed': 'false', onclick: () => tocar(k) },
        h('span', { class: 'pe-barra', 'aria-hidden': 'true' }, h('i', { style: `height:${v == null ? 0 : Math.max(4, (v / max) * 100)}%` })),
        h('span', { class: 'pe-nome' }, MESES[getLang()][Number(k.slice(5)) - 1]),
        h('span', { class: 'pe-v' }, v == null ? '—' : fmt(v, formato === 'moeda' ? 'num' : formato, 0)),
        def.parciais?.includes(k) ? h('span', { class: 'pe-tag' }, L('parcial', 'partial')) : null,
        h('span', { class: 'pe-marca', 'aria-hidden': 'true' }),
        h('span', { class: 'visualmente-oculto pe-estado' }));
      botoes[k] = b; return b;
    })))));
  function pintar() {
    if (seletor) limpar(seletor).append(per.map((p, i) => h('button', { type: 'button', role: 'radio', class: `chip pe-qual p${i}`, 'aria-checked': String(i === ativo), disabled: feita ? true : null, onclick: () => { ativo = i; som('tique'); pintar(); } },
      h('span', { class: `pe-cor p${i}`, 'aria-hidden': 'true' }), L('Marcando: ', 'Marking: '), limpo(p.rot))));
    for (const k of chaves) {
      const i = per.findIndex(p => p.meses.has(k));
      const b = botoes[k];
      b.classList.toggle('p0', i === 0); b.classList.toggle('p1', i === 1);
      b.setAttribute('aria-pressed', String(i >= 0));
      b.querySelector('.pe-marca').textContent = i < 0 ? '' : String.fromCharCode(65 + i);
      b.querySelector('.pe-estado').textContent = `, ${nomeMes(k)}${i >= 0 ? L(`, no período ${limpo(per[i].rot)}`, `, in period ${limpo(per[i].rot)}`) : ''}${def.parciais?.includes(k) ? L(', mês incompleto', ', incomplete month') : ''}`;
      b.disabled = feita;
    }
    const somas = per.map(p => B.somaMeses(def.serie, [...p.meses].sort()));
    limpar(resumo).append(per.map((p, i) => h('p', { class: `pe-soma p${i}` }, h('span', {}, `${String.fromCharCode(65 + i)} · ${limpo(p.rot)}`), h('b', {}, p.meses.size ? fmt(somas[i], formato) : '—'),
      h('small', {}, p.meses.size ? L(`${p.meses.size} ${p.meses.size === 1 ? 'mês' : 'meses'}`, `${p.meses.size} month${p.meses.size === 1 ? '' : 's'}`) : L('nenhum mês', 'no months')))),
      per.length > 1 && per[0].meses.size && per[1].meses.size ? h('p', { class: 'pe-var' }, L('Variação A contra B: ', 'Change A vs B: '), h('b', {}, fmt(B.variacao(somas[0], somas[1]), 'pct'))) : null);
  }
  function tocar(k) {
    if (feita) return;
    const p = per[ativo];
    if (p.meses.has(k)) p.meses.delete(k);
    else { per.forEach(x => x.meses.delete(k)); p.meses.add(k); }
    som('clique'); limpar(ret); pintar();
  }
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: async () => {
    if (feita) return;
    for (const p of per) {
      const alvo = new Set(p.alvo);
      const faltam = p.alvo.filter(k => !p.meses.has(k)), sobram = [...p.meses].filter(k => !alvo.has(k));
      if (faltam.length || sobram.length) {
        som('erro');
        const parcial = sobram.find(k => def.parciais?.includes(k));
        limpar(ret).append(h('p', {}, L(`O período ${limpo(p.rot)} ainda não está certo: `, `Period ${limpo(p.rot)} isn't right yet: `),
          faltam.length ? L(`faltam ${faltam.length} ${faltam.length === 1 ? 'mês' : 'meses'}`, `${faltam.length} month${faltam.length === 1 ? '' : 's'} missing`) : '',
          faltam.length && sobram.length ? L(' e ', ' and ') : '',
          sobram.length ? L(`${sobram.length} ${sobram.length === 1 ? 'mês sobra' : 'meses sobram'}`, `${sobram.length} extra month${sobram.length === 1 ? '' : 's'}`) : '', '.'),
          parcial && def.fbParcial ? rico(def.fbParcial, 'p', { class: 'small' }) : p.fb ? rico(p.fb, 'p', { class: 'small' }) : null);
        ctx.aoErro?.(`periodo:${p.id}`);
        return;
      }
    }
    feita = true; pintar(); som('ok');
    limpar(ret).append(h('p', { class: 'ok' }, limpo(def.ok) || L('Os períodos batem.', 'The periods match.')));
    await espera(300); ctx.aoMeta();
  } }, L('Conferir os períodos', 'Check the periods'));
  pintar();
  return { el: h('div', { class: 'bancada-periodo', id },
    h('p', { class: 'dica-teclado small' }, per.length > 1 ? L('Escolha qual período está marcando e toque nos meses.', 'Choose which period you are marking, then tap the months.') : L('Toque nos meses que entram no período.', 'Tap the months that belong in the period.')),
    seletor, grade, resumo, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 3. Painel: encaixar visuais nas áreas de um painel. def.vagas [{ id, rot, area: 'kpi' | 'principal' | 'lado' | 'detalhe' }],
//    def.opcoes [{ id, texto, icone, fb? }], def.solucao { vaga: opcao } (uma vaga pode aceitar uma lista de opções).
// =====================================================================
const aceita = (sol, v, o) => (Array.isArray(sol[v]) ? sol[v].includes(o) : sol[v] === o);
export function painel(def, ctx) {
  const preench = {};
  let vagaSel = null, feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const nomeOp = id => limpo(def.opcoes.find(o => o.id === id)?.texto);
  const icone = (k, cls = 'ic') => s('svg', { viewBox: '0 0 24 24', class: cls, 'aria-hidden': 'true' }, s('use', { href: `#vis-${k}` }));
  const vagas = def.vagas.map(v => ({ ...v, el: h('button', { type: 'button', class: `pn-vaga pn-${v.area}`, 'data-vaga': v.id, onclick: () => tocarVaga(v.id) }) }));
  const tela = h('div', { class: 'pn-tela' }, h('div', { class: 'pn-barra', 'aria-hidden': 'true' }, h('i'), h('i'), h('i'), h('span', {}, limpo(def.titulo) || L('Painel', 'Dashboard'))),
    h('div', { class: 'pn-grade' }, vagas.map(v => v.el)));
  const chips = h('div', { class: 'arv-chips pn-chips', role: 'group', 'aria-label': L('Visuais para encaixar', 'Visuals to place') });
  function pintar() {
    vagas.forEach(v => {
      const o = preench[v.id];
      v.el.classList.toggle('cheia', !!o); v.el.classList.toggle('sel', vagaSel === v.id);
      v.el.setAttribute('aria-pressed', String(vagaSel === v.id));
      const op = def.opcoes.find(x => x.id === o);
      limpar(v.el).append(h('span', { class: 'pn-vaga-rot' }, limpo(v.rot)),
        op ? h('span', { class: 'pn-vis' }, icone(op.icone, 'pn-ic'), h('span', {}, nomeOp(o))) : h('span', { class: 'pn-vazia' }, L('toque para escolher', 'tap to choose')),
        h('span', { class: 'visualmente-oculto' }, o ? L(' (área preenchida; toque para trocar)', ' (filled area; tap to change)') : L(' (área vazia)', ' (empty area)')));
    });
    limpar(chips).append(def.opcoes.map(o => {
      const usada = Object.values(preench).includes(o.id);
      return h('button', { type: 'button', class: `chip arv-chip pn-chip ${usada ? 'usada' : ''}`, 'aria-pressed': String(usada), disabled: feita ? true : null, onclick: () => tocarOpcao(o.id) },
        icone(o.icone), h('span', {}, nomeOp(o.id)));
    }));
  }
  function tocarVaga(id) {
    if (feita) return;
    vagaSel = vagaSel === id ? null : id; som('clique');
    vagas.forEach(v => v.el.classList.remove('certo', 'errado'));
    pintar();
    if (vagaSel) { anunciar(L('Área escolhida. Agora toque num visual.', 'Area chosen. Now tap a visual.')); chips.querySelector('button')?.focus(); }
  }
  function tocarOpcao(id) {
    if (feita) return;
    const alvo = vagaSel || vagas.find(v => !preench[v.id])?.id;
    if (!alvo) { anunciar(L('Todas as áreas estão cheias: toque numa área para trocar.', 'All areas are full: tap an area to change it.')); return; }
    for (const k of Object.keys(preench)) if (preench[k] === id) delete preench[k];
    preench[alvo] = id; vagaSel = null; som('mover');
    vagas.forEach(v => v.el.classList.remove('certo', 'errado'));
    pintar();
    anunciar(L(`${nomeOp(id)} encaixado.`, `${nomeOp(id)} placed.`));
    const prox = vagas.find(v => !preench[v.id]);
    (prox ? prox.el : conferir).focus();
  }
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: async () => {
    const vazias = vagas.filter(v => !preench[v.id]).length;
    if (vazias) { limpar(ret).append(h('p', {}, L(`Faltam ${vazias} áreas.`, `${vazias} areas left.`))); return; }
    const erradas = vagas.filter(v => !aceita(def.solucao, v.id, preench[v.id]));
    vagas.forEach(v => { const ok = aceita(def.solucao, v.id, preench[v.id]); v.el.classList.toggle('certo', ok); v.el.classList.toggle('errado', !ok); });
    if (!erradas.length) {
      feita = true; pintar(); vagas.forEach(v => v.el.classList.add('certo')); tela.classList.add('aceso');
      limpar(ret).append(h('p', { class: 'ok' }, limpo(def.ok) || L('O painel conta a história de cima para baixo.', 'The dashboard tells the story from top to bottom.')));
      som('ok'); await espera(400); ctx.aoMeta();
    } else {
      som('erro');
      const o = def.opcoes.find(x => x.id === preench[erradas[0].id]);
      limpar(ret).append(h('p', {}, L(`${vagas.length - erradas.length} de ${vagas.length} no lugar. Confira: ${limpo(erradas[0].rot)}.`, `${vagas.length - erradas.length} of ${vagas.length} in place. Check: ${limpo(erradas[0].rot)}.`)), o?.fb ? rico(o.fb, 'p', { class: 'small' }) : null);
      ctx.aoErro?.(`painel:${erradas.length}`);
    }
  } }, L('Conferir o painel', 'Check the dashboard'));
  pintar();
  return { el: h('div', { class: 'bancada-painel' },
    h('p', { class: 'dica-teclado small' }, L('Toque numa área do painel e depois no visual que mora ali.', 'Tap a dashboard area, then the visual that belongs there.')),
    tela, chips, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 4. DAX: laboratório de medidas. Uma matriz com uma linha por valor de def.por (mais o Total) e as medidas def.fixas;
//    a coluna "sua medida" muda conforme a fórmula escolhida em def.candidatas [{ texto, m, fb }]. def.alvo é a medida certa
//    (fórmulas equivalentes também passam). Com def.modo 'coluna', as candidatas são expressões de LINHA (coluna calculada)
//    e a tabela mostra a coluna nova em cada linha.
// =====================================================================
export function dax(def, ctx) {
  const t = def;
  const nome = `dx${++serial}`;
  const coluna = def.modo === 'coluna';
  let sel = null, feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const area = h('div', { class: 'dx-area' });
  const formatoDe = m => def.formato || (coluna ? 'moeda' : B.tipoDe(m, t));
  const ctxs = coluna ? [] : [...B.distintos(t, def.por).map(v => ({ c: def.por, v: typeof v === 'object' ? v.pt : v, rot: v })), null];
  function matriz() {
    const m = sel != null ? def.candidatas[sel].m : null;
    if (coluna) {
      const col = { id: '_nova', pt: limpo(def.nome) || 'Nova', en: limpo(def.nome) || 'New', tipo: 'moeda' };
      return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': limpo(def.legenda || t.tabela) },
        h('table', { class: 'tab-dados tab-bi dx-tab' }, h('caption', {}, limpo(def.legenda || t.tabela)),
          h('thead', {}, h('tr', {}, t.colunas.map(c => h('th', { scope: 'col', class: c.tipo !== 'texto' ? 'num' : null }, tx(c))), h('th', { scope: 'col', class: 'num dx-sua' }, tx(col)))),
          h('tbody', {}, t.linhas.map(l => h('tr', {}, l.map((v, j) => h('td', { class: t.colunas[j].tipo !== 'texto' ? 'num' : null }, B.formatar(v, t.colunas[j].tipo, getLang()))),
            h('td', { class: 'num dx-sua' }, m ? fmt(B.avaliarLinha(m, t, l), def.formato || 'moeda') : '…'))))));
    }
    return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Matriz', 'Matrix') },
      h('table', { class: 'tab-dados tab-bi dx-tab' }, h('caption', {}, limpo(def.legenda) || L('Matriz do painel', 'Dashboard matrix')),
        h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, tx(t.colunas[B.idx(t, def.por)])), (def.fixas || []).map(f => h('th', { scope: 'col', class: 'num' }, limpo(f.nome))),
          h('th', { scope: 'col', class: 'num dx-sua' }, limpo(def.nome)), def.verAlvo ? h('th', { scope: 'col', class: 'num dx-alvo' }, L('Pedido', 'Requested')) : null)),
        h('tbody', {}, ctxs.map(f => h('tr', { class: f ? null : 'dx-total' },
          h('th', { scope: 'row' }, f ? B.formatar(f.rot, 'texto', getLang()) : 'Total'),
          (def.fixas || []).map(x => h('td', { class: 'num' }, fmt(B.avaliar(x.m, t, f), x.formato || B.tipoDe(x.m, t)))),
          h('td', { class: 'num dx-sua' }, m ? fmt(B.avaliar(m, t, f), formatoDe(m)) : '…'),
          def.verAlvo ? h('td', { class: 'num dx-alvo' }, fmt(B.avaliar(def.alvo, t, f), formatoDe(def.alvo))) : null)))));
  }
  const lista = h('div', { class: 'dx-formulas', role: 'radiogroup', 'aria-label': L('Fórmulas', 'Formulas') },
    def.candidatas.map((c, i) => h('label', { class: 'dx-formula' }, h('input', { type: 'radio', name: nome, value: i, onchange: () => { sel = i; som('clique'); limpar(ret); limpar(area).append(matriz()); conferir.disabled = false; } }),
      h('code', {}, `${limpo(def.nome)} = ${limpo(c.texto)}`))));
  const conferir = h('button', { class: 'btn alt', type: 'button', disabled: true, onclick: async () => {
    if (sel == null || feita) return;
    const c = def.candidatas[sel];
    let ok;
    if (coluna) ok = t.linhas.every(l => B.mesmoValor(B.avaliarLinha(c.m, t, l), B.avaliarLinha(def.alvo, t, l)));
    else ok = B.conferirMedida(c.m, def.alvo, t, def.por).ok;
    if (ok) {
      feita = true; som('ok'); conferir.disabled = true;
      lista.querySelectorAll('input').forEach(x => { x.disabled = true; });
      limpar(ret).append(h('p', { class: 'ok' }, limpo(c.fb) || limpo(def.ok) || L('A fórmula dá o pedido em todas as linhas.', 'The formula gives what was asked in every row.')));
      await espera(300); ctx.aoMeta();
    } else {
      som('erro');
      limpar(ret).append(h('p', {}, c.fb ? rico(c.fb, 'span') : L('Compare a sua coluna com o pedido, linha por linha.', 'Compare your column with what was asked, row by row.')));
      ctx.aoErro?.(`dax:${sel}`);
    }
  } }, L('Conferir a fórmula', 'Check the formula'));
  limpar(area).append(matriz());
  return { el: h('div', { class: 'bancada-dax' }, h('fieldset', { class: 'dx-escolha' }, h('legend', {}, L('Escolha a fórmula', 'Choose the formula')), lista), area, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 5. Ponte de variação: def.inicio { rot, v }, def.fim { rot, v }, def.efeitos [{ id, rot, v, fb? }] que a pessoa preenche;
//    a cascata se desenha enquanto ela digita. def.tol (padrão 0,5), def.formato.
// =====================================================================
export function ponte(def, ctx) {
  const id = `pt${++serial}`;
  const tol = def.tol ?? 0.5;
  const vals = Object.fromEntries(def.efeitos.map(e => [e.id, e.dado ? e.v : null]));
  let feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const area = h('div', { class: 'pt-grafico' });
  const desenhar = () => limpar(area).append(desenharGrafico({ tipo: 'cascata', titulo: def.titulo, formato: def.formato, eixoZero: false,
    passos: [{ rot: def.inicio.rot, v: def.inicio.v, total: true }, ...def.efeitos.map(e => ({ rot: e.rot, v: vals[e.id] })), { rot: def.fim.rot, v: def.fim.v, total: true }] }));
  const soma = () => def.inicio.v + def.efeitos.reduce((a, e) => a + (vals[e.id] ?? 0), 0);
  const fecha = h('p', { class: 'pt-fecha', 'aria-live': 'polite' });
  const pintarFecha = () => {
    const falta = def.fim.v - soma();
    fecha.classList.toggle('ok', Math.abs(falta) <= tol);
    limpar(fecha).append(Math.abs(falta) <= tol ? L('A ponte fecha: início + efeitos = fim.', 'The bridge closes: start + effects = end.') : L(`Falta explicar ${sinal(falta, 'num')} até o fim.`, `${sinal(falta, 'num')} still unexplained.`));
  };
  const campos = def.efeitos.map(e => {
    const cid = `${id}-${e.id}`;
    const inp = h('input', { id: cid, type: 'text', inputmode: 'decimal', autocomplete: 'off', class: 'campo-num pt-campo', value: e.dado ? String(e.v).replace('.', L(',', '.')) : '', readonly: e.dado ? true : null });
    inp.addEventListener('input', () => { const x = lerNumero(inp.value.replace(/^\+/, '').replace(/^−/, '-')); vals[e.id] = x; inp.removeAttribute('aria-invalid'); desenhar(); pintarFecha(); limpar(ret); });
    return h('p', { class: 'campo pt-linha' }, h('label', { for: cid }, limpo(e.rot), e.dado ? h('small', {}, L(' (dado)', ' (given)')) : null), inp, e.unidade ? h('span', { class: 'unidade' }, tx(e.unidade)) : null);
  });
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: async () => {
    if (feita) return;
    const vazios = def.efeitos.filter(e => vals[e.id] == null);
    if (vazios.length) { limpar(ret).append(h('p', {}, L(`Preencha ${limpo(vazios[0].rot)}.`, `Fill in ${limpo(vazios[0].rot)}.`))); return; }
    const errado = def.efeitos.find(e => Math.abs(vals[e.id] - e.v) > tol);
    if (!errado) {
      feita = true; som('ok');
      area.querySelector('figure')?.classList.add('aceso');
      campos.forEach(c => { c.querySelector('input').readOnly = true; });
      limpar(ret).append(h('p', { class: 'ok' }, limpo(def.ok) || L('Cada efeito no lugar, e a ponte fecha.', 'Every effect in place, and the bridge closes.')));
      await espera(300); ctx.aoMeta();
    } else {
      som('erro');
      campos[def.efeitos.indexOf(errado)].querySelector('input').setAttribute('aria-invalid', 'true');
      limpar(ret).append(h('p', {}, L(`Confira o ${limpo(errado.rot)}.`, `Check the ${limpo(errado.rot)}.`)), errado.fb ? rico(errado.fb, 'p', { class: 'small' }) : null);
      ctx.aoErro?.(`ponte:${errado.id}`);
    }
  } }, L('Conferir a ponte', 'Check the bridge'));
  desenhar(); pintarFecha();
  return { el: h('div', { class: 'bancada-ponte' }, area, h('div', { class: 'pt-campos' }, campos), fecha, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 6. Previsão: def.hist [{ rot, v }] (o passado), def.real [{ rot, v }] (o que aconteceu depois), def.metodos ['ultimo', 'media3', 'sazonal'],
//    def.certo (o de menor erro), def.fb { metodo: texto }. A pessoa escolhe a linha de base e vê o erro (MAPE) contra o real.
// =====================================================================
const NOMES_METODO = { ultimo: ['Repetir o último mês', 'Repeat the last month'], media3: ['Média dos 3 últimos meses', 'Average of the last 3 months'], sazonal: ['Mesmo mês do ano passado', 'Same month last year'] };
export function previsao(def, ctx) {
  const nome = `pv${++serial}`;
  let sel = null, feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const area = h('div', { class: 'pv-grafico' });
  const erroEl = h('p', { class: 'pv-erro', 'aria-live': 'polite' });
  const hist = def.hist.map(p => p.v), real = def.real.map(p => p.v);
  function desenhar() {
    const prev = sel ? B.linhaDeBase(hist, sel, real.length) : null;
    limpar(area).append(desenharGrafico({ tipo: 'linha', titulo: def.titulo, formato: def.formato, eixoZero: false,
      pontos: [...def.hist, ...def.real.map(p => ({ ...p, destaque: true }))],
      sobre: prev ? { inicio: hist.length, vals: prev } : null }),
      h('p', { class: 'small pv-legenda' }, L('Linha cheia: o que aconteceu (pontos maiores: os meses a prever). Losangos tracejados: a previsão.', 'Solid line: what happened (bigger dots: the months to forecast). Dashed diamonds: the forecast.')), prev ? h('table', { class: 'tab-dados tab-bi tab-mini pv-tab' }, h('caption', {}, L('Previsão contra o real', 'Forecast vs actual')),
      h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, L('Mês', 'Month')), h('th', { scope: 'col', class: 'num' }, L('Previsão', 'Forecast')), h('th', { scope: 'col', class: 'num' }, L('Real', 'Actual')), h('th', { scope: 'col', class: 'num' }, L('Erro', 'Error')))),
      h('tbody', {}, def.real.map((p, i) => h('tr', {}, h('th', { scope: 'row' }, limpo(p.rot)), h('td', { class: 'num' }, fmt(prev[i], 'num', 0)), h('td', { class: 'num' }, fmt(p.v, 'num', 0)),
        h('td', { class: 'num' }, fmt(Math.abs(prev[i] - p.v) / p.v, 'pct')))))) : null);
    limpar(erroEl).append(prev ? [L('Erro médio (MAPE): ', 'Average error (MAPE): '), h('b', {}, fmt(B.mape(prev, real), 'pct'))] : L('Escolha um método para comparar com o que aconteceu.', 'Choose a method to compare with what happened.'));
  }
  const lista = h('div', { class: 'dx-formulas', role: 'radiogroup', 'aria-label': L('Linhas de base', 'Baselines') },
    def.metodos.map(mt => h('label', { class: 'dx-formula pv-metodo' }, h('input', { type: 'radio', name: nome, value: mt, onchange: () => { sel = mt; som('clique'); limpar(ret); desenhar(); conferir.disabled = false; } }), h('span', {}, L(...NOMES_METODO[mt])))));
  const conferir = h('button', { class: 'btn alt', type: 'button', disabled: true, onclick: async () => {
    if (!sel || feita) return;
    if (sel === def.certo) {
      feita = true; som('ok'); conferir.disabled = true; lista.querySelectorAll('input').forEach(x => { x.disabled = true; });
      limpar(ret).append(h('p', { class: 'ok' }, limpo(def.fb?.[sel]) || L('Essa linha de base erra menos.', 'That baseline errs the least.')));
      await espera(300); ctx.aoMeta();
    } else {
      som('erro');
      limpar(ret).append(h('p', {}, def.fb?.[sel] ? rico(def.fb[sel], 'span') : L('Tem uma linha de base que erra menos. Compare os erros.', 'There is a baseline that errs less. Compare the errors.')));
      ctx.aoErro?.(`previsao:${sel}`);
    }
  } }, L('Ficar com esta linha de base', 'Keep this baseline'));
  desenhar();
  return { el: h('div', { class: 'bancada-previsao' }, h('fieldset', { class: 'dx-escolha' }, h('legend', {}, L('Linha de base', 'Baseline')), lista), area, erroEl, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 7. Segmentar: def.total { rot, antes, depois }, def.dims [{ id, nome, partes: [{ nome, antes, depois }], fb }], def.certa.
//    Escolher por qual dimensão abrir a variação; as barras mostram quanto cada parte subiu ou caiu.
// =====================================================================
export function segmentar(def, ctx) {
  let sel = null, feita = false;
  const formato = def.formato || 'num';
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const area = h('div', { class: 'sg-area' });
  const delta = def.total.depois - def.total.antes;
  const cab = h('div', { class: 'sg-total' }, h('span', {}, limpo(def.total.rot)), h('b', {}, `${fmt(def.total.antes, formato)} → ${fmt(def.total.depois, formato)}`),
    h('span', { class: delta < 0 ? 'sg-cai' : 'sg-sobe' }, `${sinal(delta, formato === 'moeda' ? 'num' : formato)} (${fmt(B.variacao(def.total.depois, def.total.antes), 'pct')})`));
  const grupo = h('div', { class: 'gr-tipos', role: 'radiogroup', 'aria-label': L('Abrir por', 'Break down by') });
  const botoes = def.dims.map(d => h('button', { type: 'button', role: 'radio', class: 'chip', 'aria-checked': 'false', 'data-dim': d.id, onclick: () => escolher(d.id) }, L('Abrir por ', 'By '), limpo(d.nome)));
  grupo.append(...botoes);
  function barras(d) {
    const max = Math.max(...d.partes.map(p => Math.abs(p.depois - p.antes)), 1);
    return h('table', { class: 'sg-tab' }, h('caption', { class: 'visualmente-oculto' }, L(`Variação por ${limpo(d.nome)}`, `Change by ${limpo(d.nome)}`)),
      h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, limpo(d.nome)), h('th', { scope: 'col', class: 'num' }, L('Antes', 'Before')), h('th', { scope: 'col', class: 'num' }, L('Depois', 'After')), h('th', { scope: 'col' }, L('Variação', 'Change')))),
      h('tbody', {}, d.partes.map(p => {
        const dv = p.depois - p.antes;
        return h('tr', {}, h('th', { scope: 'row' }, limpo(p.nome)), h('td', { class: 'num' }, fmt(p.antes, formato)), h('td', { class: 'num' }, fmt(p.depois, formato)),
          h('td', { class: 'sg-cel' }, h('span', { class: 'sg-trilho', 'aria-hidden': 'true' }, h('i', { class: dv < 0 ? 'cai' : 'sobe', style: `width:${(Math.abs(dv) / max) * 50}%` })),
            h('span', { class: `sg-num ${dv < 0 ? 'sg-cai' : 'sg-sobe'}` }, sinal(dv, formato === 'moeda' ? 'num' : formato))));
      })));
  }
  function escolher(idd) {
    if (feita) return;
    sel = idd; som('clique');
    botoes.forEach(b => b.setAttribute('aria-checked', String(b.dataset.dim === idd)));
    limpar(area).append(barras(def.dims.find(d => d.id === idd)));
    limpar(ret); conferir.disabled = false;
  }
  const conferir = h('button', { class: 'btn alt', type: 'button', disabled: true, onclick: async () => {
    if (!sel || feita) return;
    const d = def.dims.find(x => x.id === sel);
    if (sel === def.certa) {
      feita = true; som('ok'); conferir.disabled = true; botoes.forEach(b => { b.disabled = true; });
      limpar(ret).append(h('p', { class: 'ok' }, limpo(d.fb) || L('A variação está concentrada aqui.', 'The change is concentrated here.')));
      await espera(300); ctx.aoMeta();
    } else {
      som('erro');
      limpar(ret).append(h('p', {}, d.fb ? rico(d.fb, 'span') : L('Por essa dimensão a queda se espalha igual. Tente outra.', 'By this dimension the drop spreads evenly. Try another.')));
      ctx.aoErro?.(`segmentar:${sel}`);
    }
  } }, L('A causa está aqui', 'The cause is here'));
  limpar(area).append(h('p', { class: 'gr-vazio' }, L('Escolha uma dimensão para abrir a variação.', 'Choose a dimension to break the change down.')));
  return { el: h('div', { class: 'bancada-segmentar' }, cab, grupo, area, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

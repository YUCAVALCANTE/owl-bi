// Owl.bi: as bancadas de Business Intelligence (as genéricas ficam em bancadas.js). Cada uma devolve { el, pronta() }.
// - arvore: completar a árvore de métricas, do objetivo às métricas que o movem;
// - linhas: achar a coluna que identifica cada linha (chave) ou marcar as linhas duplicadas, vendo o total mudar;
// - estrela: montar o esquema estrela como uma constelação: a tabela fato no centro e cada dimensão ligada pela chave;
// - medida: montar uma medida e ver o resultado em cada filtro do segmentador (o contexto de filtro).
// Tudo funciona com teclado e leitor de tela: cada desenho tem um texto equivalente e cor nunca é o único sinal.
import { tx, L, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico } from './ui.js';
import { som } from './audio.js';
import * as B from './bi.js';

let serial = 0;
const sem = () => document.documentElement.classList.contains('sem-movimento');
const espera = ms => new Promise(r => setTimeout(r, sem() ? 0 : ms));
const nomeCol = c => tx(c);

// tabela de dados com as células formatadas; marcas: { linhas: Set, classe } para destacar
function tabelaBI(t, { legenda, marcar = null, extra = null, cab = null } = {}) {
  const lang = getLang();
  return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(legenda || t.tabela) || L('Tabela', 'Table') },
    h('table', { class: 'tab-dados tab-bi' },
      h('caption', {}, tx(legenda || t.tabela)),
      h('thead', {}, h('tr', {}, extra ? h('th', { scope: 'col', class: 'col-acao' }, extra.titulo) : null,
        t.colunas.map((c, j) => cab ? cab(c, j) : h('th', { scope: 'col', class: c.tipo !== 'texto' ? 'num' : null }, nomeCol(c))))),
      h('tbody', {}, t.linhas.map((l, i) => h('tr', { class: marcar?.(i) || null, 'data-i': i },
        extra ? h('td', { class: 'col-acao' }, extra.celula(i)) : null,
        l.map((v, j) => h('td', { class: t.colunas[j].tipo !== 'texto' ? 'num' : null }, B.formatar(v, t.colunas[j].tipo, lang))))))));
}

// 0. Dados: uma tabela só de olhar, com números e moeda formatados no idioma de quem joga
export function dados(def) {
  return { el: h('div', { class: 'bancada-tabela' }, tabelaBI(def, { legenda: def.legenda })), pronta: () => true };
}

// =====================================================================
// 1. Árvore de métricas: o objetivo no topo e as métricas que o compõem embaixo.
//    def.raiz: nó { texto } com filhos; um nó { vaga: 'v1' } é um espaço a preencher.
//    def.opcoes: [{ id, texto, fb? }]; def.solucao: { v1: 'id', ... }; def.op: '×' | '+' entre os filhos (por nó: no.op).
//    Toque numa vaga e depois numa métrica (ou o contrário). Conferir marca cada vaga.
// =====================================================================
export function arvore(def, ctx) {
  const preench = {};
  let vagaSel = null, feita = false;
  const vagas = [];
  const opcoes = def.opcoes.map(o => ({ ...o }));
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const nomeOp = id => tx(opcoes.find(o => o.id === id)?.texto);

  function no(n, prof = 0) {
    let caixa;
    if (n.vaga) {
      const b = h('button', { type: 'button', class: 'arv-vaga', 'data-vaga': n.vaga, onclick: () => tocarVaga(n.vaga) });
      vagas.push({ id: n.vaga, el: b });
      caixa = b;
    } else caixa = h('div', { class: `arv-caixa ${prof === 0 ? 'arv-raiz' : ''}` }, rico(n.texto, 'span'));
    const filhos = n.filhos?.length ? h('ul', { class: 'arv-filhos', 'data-op': n.op || def.op || '×' },
      n.filhos.map((f, k) => h('li', {}, k > 0 ? h('span', { class: 'arv-op', 'aria-hidden': 'true' }, n.op || def.op || '×') : null, no(f, prof + 1)))) : null;
    return h('div', { class: 'arv-no' }, caixa, filhos);
  }
  const desenho = h('div', { class: 'arv' }, no(def.raiz));
  const chips = h('div', { class: 'arv-chips', role: 'group', 'aria-label': L('Métricas para encaixar', 'Metrics to place') });

  function pintar() {
    vagas.forEach(v => {
      const id = preench[v.id];
      v.el.classList.toggle('cheia', !!id);
      v.el.classList.toggle('sel', vagaSel === v.id);
      v.el.setAttribute('aria-pressed', String(vagaSel === v.id));
      // o nome acessível começa pelo texto visível (WCAG 2.5.3) e o resto fica só para leitor de tela
      limpar(v.el).append(id ? rico(nomeOp(id), 'span') : h('span', { class: 'arv-vazia' }, L('toque para escolher', 'tap to choose')),
        h('span', { class: 'visualmente-oculto' }, id ? L(' (vaga preenchida; toque para trocar)', ' (filled slot; tap to change)') : L(' (vaga vazia)', ' (empty slot)')));
    });
    limpar(chips).append(opcoes.map(o => {
      const usada = Object.values(preench).includes(o.id);
      return h('button', { type: 'button', class: `chip arv-chip ${usada ? 'usada' : ''}`, 'aria-pressed': String(usada), disabled: feita ? true : null, onclick: () => tocarOpcao(o.id) }, rico(o.texto, 'span'));
    }));
  }
  function tocarVaga(id) {
    if (feita) return;
    vagaSel = vagaSel === id ? null : id; som('clique');
    vagas.forEach(v => v.el.classList.remove('certo', 'errado'));
    pintar();
    if (vagaSel) { anunciar(L('Vaga escolhida. Agora toque numa métrica.', 'Slot chosen. Now tap a metric.')); chips.querySelector('button')?.focus(); }
  }
  function tocarOpcao(id) {
    if (feita) return;
    const alvo = vagaSel || vagas.find(v => !preench[v.id])?.id;
    if (!alvo) { anunciar(L('Todas as vagas estão cheias: toque numa vaga para trocar.', 'All slots are full: tap a slot to change it.')); return; }
    for (const k of Object.keys(preench)) if (preench[k] === id) delete preench[k];
    preench[alvo] = id; vagaSel = null; som('mover');
    vagas.forEach(v => v.el.classList.remove('certo', 'errado'));
    pintar();
    const prox = vagas.find(v => !preench[v.id]);
    anunciar(L(`${nomeOp(id).replace(/\*\*/g, '')} encaixada.`, `${nomeOp(id).replace(/\*\*/g, '')} placed.`));
    (prox ? prox.el : conferir).focus();
  }
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: async () => {
    const vazias = vagas.filter(v => !preench[v.id]).length;
    if (vazias) { limpar(ret).append(h('p', {}, L(`Faltam ${vazias} vagas.`, `${vazias} slots left.`))); return; }
    const erradas = vagas.filter(v => preench[v.id] !== def.solucao[v.id]);
    vagas.forEach(v => { v.el.classList.toggle('certo', preench[v.id] === def.solucao[v.id]); v.el.classList.toggle('errado', preench[v.id] !== def.solucao[v.id]); });
    if (!erradas.length) {
      feita = true; pintar();
      vagas.forEach(v => v.el.classList.add('certo'));
      desenho.classList.add('acesa');
      limpar(ret).append(h('p', { class: 'ok' }, tx(def.ok) || L('A árvore fecha: cada métrica de baixo move a de cima.', 'The tree adds up: each metric below moves the one above.')));
      som('ok'); await espera(500); ctx.aoMeta();
    } else {
      som('erro');
      const o = opcoes.find(x => x.id === preench[erradas[0].id]);
      limpar(ret).append(h('p', {}, L(`${vagas.length - erradas.length} de ${vagas.length} no lugar.`, `${vagas.length - erradas.length} of ${vagas.length} in place.`)), o?.fb ? rico(o.fb, 'p', { class: 'small' }) : null);
      ctx.aoErro?.(`arvore:${erradas.length}`);
    }
  } }, L('Conferir a árvore', 'Check the tree'));
  pintar();
  return { el: h('div', { class: 'bancada-arvore' },
    h('p', { class: 'dica-teclado small' }, L('Toque numa vaga e depois na métrica que encaixa ali.', 'Tap a slot, then the metric that fits there.')),
    desenho, chips, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 2. Linhas: o grão da tabela.
//    modo 'chave': def.chave = id da coluna que identifica cada linha sozinha. Tocar numa coluna mostra as linhas que repetem
//      um valor dela (se houver); a certa não repete nada.
//    modo 'marcar': def.alvo = índices das linhas a marcar (as duplicadas). def.total = { c, rotulo } mostra a soma antes e depois.
// =====================================================================
export function linhas(def, ctx) {
  const t = def;
  const lang = getLang();
  let feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const area = h('div', { class: 'lin-area' });

  if (def.modo === 'chave') {
    let rep = [];
    const desenhar = () => limpar(area).append(tabelaBI(t, {
      legenda: def.legenda,
      marcar: i => rep.includes(i) ? 'repete' : null,
      cab: c => h('th', { scope: 'col', class: c.tipo !== 'texto' ? 'num' : null },
        h('button', { type: 'button', class: `lin-col ${feita && c.id === def.chave ? 'chave' : ''}`, disabled: feita ? true : null, onclick: () => escolher(c) }, h('span', { 'aria-hidden': 'true' }, '🔑 '), nomeCol(c))),
    }));
    function escolher(c) {
      rep = B.repetidas(t, c.id);
      if (c.id === def.chave) {
        feita = true; rep = []; desenhar(); som('ok');
        limpar(ret).append(h('p', { class: 'ok' }, L(`${nomeCol(c)}: nenhum valor se repete. Cada linha tem a sua.`, `${nomeCol(c)}: no value repeats. Each row has its own.`)), def.ok ? rico(def.ok, 'p', { class: 'small' }) : null);
        ctx.aoMeta();
      } else {
        desenhar(); som('erro');
        const msg = rep.length
          ? L(`${nomeCol(c)} se repete em ${rep.length} linhas (marcadas com ⚠). Ela não identifica cada linha sozinha.`, `${nomeCol(c)} repeats in ${rep.length} rows (marked with ⚠). It doesn't identify each row on its own.`)
          : L(`${nomeCol(c)} não se repete aqui, mas não é um identificador: amanhã dois valores iguais podem chegar.`, `${nomeCol(c)} doesn't repeat here, but it isn't an identifier: tomorrow two equal values may arrive.`);
        limpar(ret).append(h('p', {}, msg), def.fb?.[c.id] ? rico(def.fb[c.id], 'p', { class: 'small' }) : null);
        anunciar(msg);
        ctx.aoErro?.(`chave:${c.id}`);
      }
    }
    desenhar();
    return { el: h('div', { class: 'bancada-linhas' }, h('p', { class: 'dica-teclado small' }, L('Toque no título da coluna que você acha que identifica cada linha.', 'Tap the header of the column you think identifies each row.')), area, ret), pronta: () => feita };
  }

  // modo marcar
  const marcadas = new Set();
  const alvo = new Set(def.alvo);
  const totalEl = h('p', { class: 'lin-total', 'aria-live': 'polite' });
  const somaSem = () => def.total ? t.linhas.reduce((a, l, i) => a + (marcadas.has(i) ? 0 : Number(B.valor(t, l, def.total.c))), 0) : 0;
  const colTotal = def.total ? t.colunas[B.idx(t, def.total.c)] : null;
  const somaTudo = def.total ? t.linhas.reduce((a, l) => a + Number(B.valor(t, l, def.total.c)), 0) : 0;
  function escreverTotal() {
    if (!def.total) return;
    limpar(totalEl).append(h('span', {}, tx(def.total.rotulo) || L(`Soma de ${nomeCol(colTotal)}`, `Sum of ${nomeCol(colTotal)}`), ': '),
      marcadas.size ? h('s', { class: 'lin-antes' }, B.formatar(somaTudo, colTotal.tipo, lang)) : null, ' ',
      h('b', {}, B.formatar(somaSem(), colTotal.tipo, lang)));
  }
  const desenhar = () => {
    limpar(area).append(tabelaBI(t, {
      legenda: def.legenda,
      marcar: i => marcadas.has(i) ? 'riscada' : null,
      extra: { titulo: h('span', { class: 'visualmente-oculto' }, L('Marcar', 'Mark')), celula: i => h('button', { type: 'button', class: 'lin-marca', 'aria-pressed': String(marcadas.has(i)), disabled: feita ? true : null,
        'aria-label': L(`Marcar a linha ${i + 1} como ${tx(def.rotuloMarca) || 'duplicada'}`, `Mark row ${i + 1} as ${tx(def.rotuloMarca) || 'duplicate'}`),
        onclick: () => { if (marcadas.has(i)) marcadas.delete(i); else marcadas.add(i); som('clique'); desenhar(); escreverTotal(); area.querySelector(`tr[data-i="${i}"] .lin-marca`)?.focus(); } }, marcadas.has(i) ? '✕' : '') },
    }));
  };
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: () => {
    const certas = [...marcadas].filter(i => alvo.has(i)).length;
    const sobra = marcadas.size - certas, faltam = alvo.size - certas;
    area.querySelectorAll('tbody tr').forEach(tr => { const i = Number(tr.dataset.i); tr.classList.toggle('certo', marcadas.has(i) && alvo.has(i)); tr.classList.toggle('errado', marcadas.has(i) !== alvo.has(i) && marcadas.has(i)); });
    if (!sobra && !faltam) {
      feita = true; desenhar(); escreverTotal(); som('ok');
      limpar(ret).append(h('p', { class: 'ok' }, tx(def.ok) || L('Achou todas. Agora a soma conta cada venda uma vez só.', 'Found them all. Now the sum counts each sale only once.')));
      ctx.aoMeta();
    } else {
      som('erro');
      const partes = [];
      if (faltam) partes.push(L(`falta${faltam > 1 ? 'm' : ''} ${faltam}`, `${faltam} missing`));
      if (sobra) partes.push(L(`${sobra} marcada${sobra > 1 ? 's' : ''} sem ser ${tx(def.rotuloMarca) || 'duplicada'}`, `${sobra} marked that ${sobra > 1 ? 'are not' : 'is not a'} ${tx(def.rotuloMarca) || 'duplicate'}`));
      limpar(ret).append(h('p', {}, L(`Ainda não: ${partes.join(' e ')}.`, `Not yet: ${partes.join(' and ')}.`)), def.fb ? rico(def.fb, 'p', { class: 'small' }) : null);
      ctx.aoErro?.(`marcar:${faltam}/${sobra}`);
    }
  } }, L('Conferir', 'Check'));
  desenhar(); escreverTotal();
  return { el: h('div', { class: 'bancada-linhas' },
    h('p', { class: 'dica-teclado small' }, tx(def.instrucao) || L('Marque as linhas duplicadas no botão da esquerda.', 'Mark the duplicate rows with the button on the left.')),
    area, totalEl, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 3. Estrela: o esquema estrela como uma constelação do céu do observatório.
//    def.fato: { id, nome, colunas } (a tabela fato, no centro); def.dims: [{ id, nome, chave, colunas, liga: colunaDoFato }]
//    def.intrusas: tabelas que não são dimensão deste fato (com fb). def.escolherFato: antes, escolher qual tabela vai no centro.
//    Para cada dimensão: escolher a coluna do fato que liga as duas. Ligada, a estrela vai para a órbita e a linha 1 → * acende.
// =====================================================================
export function estrela(def, ctx) {
  let feita = false, fatoNoCentro = !def.escolherFato, aberta = null;
  const ligadas = new Set();
  const todas = [...def.dims, ...(def.intrusas || [])];
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const n = def.dims.length;
  // posições das dimensões em volta do centro (em % do céu), começando no alto
  const pos = def.dims.map((d, k) => { const a = -Math.PI / 2 + (k * 2 * Math.PI) / n + (n === 4 ? Math.PI / 4 : 0); return { x: 50 + Math.cos(a) * 34, y: 50 + Math.sin(a) * 34 }; });
  const ceu = s('svg', { class: 'est-ceu', viewBox: '0 0 100 100', preserveAspectRatio: 'none', 'aria-hidden': 'true' });
  const camadaRot = h('div', { class: 'est-rotulos', 'aria-hidden': 'true' });
  const painel = h('div', { class: 'est-painel' }, ceu, camadaRot);
  const bandeja = h('div', { class: 'est-bandeja' });
  const resumo = h('p', { class: 'visualmente-oculto', 'aria-live': 'polite' });

  // poeira de estrelas reproduzível
  const poeira = Array.from({ length: 34 }, (_, i) => ({ x: (i * 37.7) % 100, y: (i * 61.3 + 13) % 100, r: 0.18 + ((i * 7) % 5) * 0.06, d: (i % 6) * 0.6 }));

  function desenharCeu() {
    limpar(ceu).append(
      ...poeira.map(p => s('circle', { class: 'est-poeira', cx: p.x, cy: p.y, r: p.r, style: `animation-delay:${p.d}s` })),
      ...def.dims.map((d, k) => {
        const ok = ligadas.has(d.id);
        return s('line', { class: `est-linha ${ok ? 'acesa' : ''}`, x1: 50, y1: 50, x2: pos[k].x, y2: pos[k].y, 'vector-effect': 'non-scaling-stroke', pathLength: 100 });
      }));
    limpar(camadaRot).append(
      fatoNoCentro ? h('div', { class: `est-estrela est-fato ${feita ? 'brilha' : ''}`, style: 'left:50%;top:50%' },
        h('span', { class: 'est-astro' }), h('span', { class: 'est-nome' }, tx(def.fato.nome)), h('span', { class: 'est-tipo' }, L('fato', 'fact')))
        : h('div', { class: 'est-estrela est-vazio', style: 'left:50%;top:50%' }, h('span', { class: 'est-astro' }), h('span', { class: 'est-nome' }, L('centro vazio', 'empty centre'))),
      ...def.dims.map((d, k) => ligadas.has(d.id)
        ? h('div', { class: 'est-estrela est-dim chegou', style: `left:${pos[k].x}%;top:${pos[k].y}%` }, h('span', { class: 'est-astro' }), h('span', { class: 'est-nome' }, tx(d.nome)))
        : h('div', { class: 'est-estrela est-vaga', style: `left:${pos[k].x}%;top:${pos[k].y}%` }, h('span', { class: 'est-astro' }))),
      ...def.dims.map((d, k) => ligadas.has(d.id) ? h('span', { class: 'est-card', style: `left:${(50 + pos[k].x) / 2}%;top:${(50 + pos[k].y) / 2}%` }, h('b', {}, '1'), '→', h('b', {}, '*')) : null).filter(Boolean));
    resumo.textContent = fatoNoCentro
      ? L(`Constelação: ${tx(def.fato.nome)} no centro, ${ligadas.size} de ${n} dimensões ligadas.`, `Constellation: ${tx(def.fato.nome)} in the centre, ${ligadas.size} of ${n} dimensions connected.`)
      : L('O centro da constelação está vazio.', 'The centre of the constellation is empty.');
  }

  const ehChave = (tab, c) => tab.chave && tx(c) === tx(tab.chave);
  const fichaCols = tab => h('ul', { class: 'est-cols' }, tab.colunas.map(c => h('li', { class: ehChave(tab, c) ? 'pk' : /Id$/.test(tx(c)) ? 'fk' : null }, ehChave(tab, c) ? h('span', { class: 'visualmente-oculto' }, L('chave: ', 'key: ')) : null, ehChave(tab, c) ? h('span', { 'aria-hidden': 'true' }, '🔑 ') : null, tx(c))));

  function desenharBandeja() {
    if (!fatoNoCentro) {
      const cand = [def.fato, ...todas];
      const ordem = def.ordemFato || cand.map((_, i) => i);
      limpar(bandeja).append(h('p', { class: 'est-pergunta' }, tx(def.perguntaFato) || L('Qual tabela vai no centro da constelação?', 'Which table goes in the centre of the constellation?')),
        h('div', { class: 'est-fichas' }, ordem.map(i => cand[i]).map(tab => h('div', { class: 'est-ficha' },
          h('p', { class: 'est-ficha-nome' }, tx(tab.nome)), fichaCols(tab),
          h('button', { type: 'button', class: 'btn alt mini', onclick: () => escolherFato(tab) }, L('Pôr no centro', 'Put in the centre'))))));
      return;
    }
    const pend = todas.filter(d => !ligadas.has(d.id));
    limpar(bandeja).append(
      h('div', { class: 'est-ficha est-ficha-fato' }, h('p', { class: 'est-ficha-nome' }, h('span', { class: 'est-sel' }, L('Fato', 'Fact')), ' ', tx(def.fato.nome)), fichaCols(def.fato)),
      pend.length ? h('p', { class: 'est-pergunta' }, L('Ligue cada dimensão ao fato pela coluna em comum.', 'Connect each dimension to the fact through the shared column.')) : null,
      h('div', { class: 'est-fichas' }, pend.map(d => {
        const abertaAqui = aberta === d.id;
        return h('div', { class: `est-ficha ${abertaAqui ? 'aberta' : ''}`, 'data-tab': d.id },
          h('p', { class: 'est-ficha-nome' }, tx(d.nome)), fichaCols(d),
          abertaAqui
            ? h('div', { class: 'est-escolha', role: 'group', 'aria-label': L(`Coluna do fato que liga com ${tx(d.nome)}`, `Fact column that connects to ${tx(d.nome)}`) },
              h('p', { class: 'small' }, L(`Qual coluna de ${tx(def.fato.nome)} aponta para ${tx(d.nome)}?`, `Which ${tx(def.fato.nome)} column points to ${tx(d.nome)}?`)),
              ...(def.fato.ligaveis || def.fato.colunas).map(c => h('button', { type: 'button', class: 'chip', onclick: () => ligar(d, c) }, tx(c))),
              h('button', { type: 'button', class: 'chip chip-fantasma', onclick: () => ligar(d, null) }, L('Nenhuma: não liga', 'None: doesn\'t connect')))
            : h('button', { type: 'button', class: 'btn alt mini', onclick: () => { aberta = d.id; som('clique'); desenharBandeja(); bandeja.querySelector(`[data-tab="${d.id}"] .chip`)?.focus(); } }, L('Ligar ao fato', 'Connect to the fact')));
      })));
  }
  function escolherFato(tab) {
    if (tab === def.fato) {
      fatoNoCentro = true; som('ok');
      limpar(ret).append(h('p', { class: 'ok' }, tx(def.okFato) || L('Isso: a tabela dos acontecimentos, cheia de números e chaves, fica no centro.', 'Right: the table of events, full of numbers and keys, goes in the centre.')));
      desenharCeu(); desenharBandeja(); bandeja.querySelector('button')?.focus();
    } else {
      som('erro');
      limpar(ret).append(h('p', {}, tx(tab.fbCentro) || L(`${tx(tab.nome)} descreve coisas (quem, o quê, onde). No centro fica a tabela dos acontecimentos, com os números.`, `${tx(tab.nome)} describes things (who, what, where). The centre holds the table of events, with the numbers.`)));
      ctx.aoErro?.(`centro:${tab.id}`);
    }
  }
  async function ligar(d, col) {
    const intrusa = !def.dims.includes(d);
    if (intrusa) {
      if (col == null) {
        som('clique');
        todas.splice(todas.indexOf(d), 1); aberta = null;
        limpar(ret).append(h('p', { class: 'ok' }, rico(d.fb || L('Isso: essa tabela não pertence a esta estrela.', 'Right: this table doesn\'t belong to this star.'), 'span')));
        desenharBandeja(); verificarFim(); return;
      }
      som('erro');
      limpar(ret).append(h('p', {}, rico(d.fb || L('Essa tabela não tem chave em comum com o fato.', 'This table shares no key with the fact.'), 'span')));
      ctx.aoErro?.(`intrusa:${d.id}`); return;
    }
    if (col != null && tx(col) === tx(d.liga)) {
      ligadas.add(d.id); aberta = null;
      som('ok');
      limpar(ret).append(h('p', { class: 'ok' }, L(`${tx(d.nome)} ligada por ${tx(col)}: um para muitos (1 → *).`, `${tx(d.nome)} connected by ${tx(col)}: one to many (1 → *).`)));
      anunciar(L(`${tx(d.nome)} entrou na constelação.`, `${tx(d.nome)} joined the constellation.`));
      desenharCeu(); desenharBandeja();
      bandeja.querySelector('.est-fichas button')?.focus();
      verificarFim();
    } else {
      som('erro');
      const msg = col == null
        ? L(`${tx(d.nome)} é uma dimensão deste fato: procure no fato a coluna com o nome da chave dela (${tx(d.chave)}).`, `${tx(d.nome)} is a dimension of this fact: look in the fact for the column named after its key (${tx(d.chave)}).`)
        : L(`${tx(col)} não aponta para ${tx(d.nome)}. A chave de ${tx(d.nome)} é ${tx(d.chave)}: procure no fato a coluna com esse nome.`, `${tx(col)} doesn't point to ${tx(d.nome)}. ${tx(d.nome)}'s key is ${tx(d.chave)}: look in the fact for the column with that name.`);
      limpar(ret).append(h('p', {}, msg));
      ctx.aoErro?.(`ligar:${d.id}`);
    }
  }
  async function verificarFim() {
    if (ligadas.size < n || todas.some(d => !def.dims.includes(d))) return;
    feita = true;
    desenharCeu();
    painel.classList.add('completa');
    limpar(ret).append(h('p', { class: 'ok' }, tx(def.ok) || L('Constelação completa: o fato no centro, as dimensões em volta, e o filtro desce de cada uma para o fato.', 'Constellation complete: the fact in the centre, the dimensions around it, and filters flow from each one to the fact.')));
    await espera(700); som('fim'); ctx.aoMeta();
  }
  desenharCeu(); desenharBandeja();
  return { el: h('div', { class: 'bancada-estrela' }, painel, resumo, bandeja, ret), pronta: () => feita };
}

// =====================================================================
// 4. Medida: montar uma medida e ver o resultado em cada filtro (o segmentador).
//    def: tabela (colunas, linhas) + def.filtro (coluna do segmentador) + def.alvo (a medida certa) + def.funcoes permitidas
//    + def.razao (deixa dividir uma medida por outra) + def.nome ({pt, en}, nome da medida) + def.inicial (medida inicial, opcional).
//    Conferir compara com o alvo em TODOS os filtros: uma média que só bate no total é pega no filtro em que erra.
// =====================================================================
export function medida(def, ctx) {
  const t = def;
  const id = `md${++serial}`;
  const funcs = def.funcoes || ['SOMA', 'MEDIA', 'CONTLINHAS', 'CONTDISTINTA'];
  const colsOk = () => true;
  let feita = false, filtro = null;
  const ini = structuredClone(def.inicial || { f: funcs[0], c: t.colunas.find(c => c.tipo !== 'texto')?.id });
  const estado = { num: ini.div ? ini.div[0] : ini, den: ini.div ? ini.div[1] : null };
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const cartaoValor = h('p', { class: 'md-valor', 'aria-live': 'polite' });
  const textoMedida = h('code', { class: 'md-texto' });
  const tabelaEl = h('div', { class: 'md-tabela' });

  // def.formato (ex.: 'pct') vale para razões; uma medida simples mostra o tipo da própria coluna
  const fmt = m => (m.div && def.formato ? def.formato : B.tipoDe(m, t));
  const medidaAtual = () => estado.den ? { div: [estado.num, estado.den] } : estado.num;
  function parte(qual, rotulo) {
    const m = estado[qual];
    const selF = h('select', { id: `${id}-${qual}-f`, onchange: e => { m.f = e.target.value; if (!B.FUNCOES[m.f].coluna) delete m.c; else if (!m.c) m.c = t.colunas.find(c => c.tipo !== 'texto')?.id; som('clique'); atualizar(true); } },
      funcs.map(f => h('option', { value: f, selected: m.f === f }, B.FUNCOES[f][getLang()])));
    const precisaCol = B.FUNCOES[m.f].coluna;
    const selC = precisaCol ? h('select', { id: `${id}-${qual}-c`, onchange: e => { m.c = e.target.value; som('clique'); atualizar(true); } },
      t.colunas.filter(colsOk).map(c => h('option', { value: c.id, selected: m.c === c.id }, tx(c)))) : null;
    return h('div', { class: 'md-parte' },
      h('span', { class: 'md-rot' }, rotulo),
      h('label', { class: 'visualmente-oculto', for: `${id}-${qual}-f` }, L(`Função (${rotulo})`, `Function (${rotulo})`)), selF,
      selC ? h('span', { class: 'md-par', 'aria-hidden': 'true' }, '(') : null,
      selC ? h('label', { class: 'visualmente-oculto', for: `${id}-${qual}-c` }, L(`Coluna (${rotulo})`, `Column (${rotulo})`)) : null, selC,
      selC ? h('span', { class: 'md-par', 'aria-hidden': 'true' }, ')') : null);
  }
  const montador = h('div', { class: 'md-montador' });
  function desenharMontador() {
    limpar(montador).append(
      parte('num', estado.den ? L('Numerador', 'Numerator') : L('Medida', 'Measure')),
      estado.den ? h('div', { class: 'md-div', 'aria-hidden': 'true' }, '÷') : null,
      estado.den ? parte('den', L('Denominador', 'Denominator')) : null,
      def.razao ? h('button', { type: 'button', class: 'btn alt mini md-razao', disabled: feita ? true : null, onclick: () => {
        estado.den = estado.den ? null : { f: 'SOMA', c: t.colunas.filter(c => c.tipo !== 'texto').slice(-1)[0]?.id };
        som('clique'); atualizar(true); montador.querySelector('.md-razao')?.focus();
      } }, estado.den ? L('Tirar a divisão', 'Remove the division') : L('Dividir por outra medida', 'Divide by another measure')) : null);
    if (feita) montador.querySelectorAll('select').forEach(x => { x.disabled = true; });
  }
  // segmentador: Todas + cada valor da coluna de filtro
  const seg = def.filtro ? h('div', { class: 'md-seg', role: 'radiogroup', 'aria-label': L(`Segmentador: ${tx(t.colunas[B.idx(t, def.filtro)])}`, `Slicer: ${tx(t.colunas[B.idx(t, def.filtro)])}`) }) : null;
  function desenharSeg() {
    if (!seg) return;
    const ops = B.contextos(t, def.filtro);
    limpar(seg).append(h('span', { class: 'md-seg-rot', 'aria-hidden': 'true' }, tx(t.colunas[B.idx(t, def.filtro)]), ':'), ops.map(f => {
      const sel = (f == null && filtro == null) || !!(f && filtro && f.v === filtro.v);
      const valorOriginal = f ? t.linhas.map(l => l[B.idx(t, def.filtro)]).find(v => (typeof v === 'object' ? v.pt : v) === f.v) : null;
      return h('button', { type: 'button', role: 'radio', class: 'chip md-chip', 'aria-checked': String(sel), onclick: () => { filtro = f; som('tique'); atualizar(false); } }, f ? B.formatar(valorOriginal, 'texto', getLang()) : L('Todas', 'All'));
    }));
  }
  function atualizar(mudouMedida) {
    if (mudouMedida) { desenharMontador(); limpar(ret); }
    desenharSeg();
    const m = medidaAtual();
    const v = B.avaliar(m, t, filtro);
    textoMedida.textContent = `${tx(def.nome) || L('Medida', 'Measure')} = ${B.escrever(m, t, getLang())}`;
    limpar(cartaoValor).append(h('span', { class: 'md-valor-rot' }, tx(def.nome) || L('Resultado', 'Result'), filtro ? ` · ${filtro.v}` : ` · ${L('todas', 'all')}`), h('b', {}, B.formatar(v, fmt(m), getLang())));
    cartaoValor.classList.remove('pulsa'); void cartaoValor.offsetWidth; cartaoValor.classList.add('pulsa');
    const ids = new Set(B.filtrar(t, filtro).map(l => t.linhas.indexOf(l)));
    limpar(tabelaEl).append(tabelaBI(t, { legenda: def.legenda, marcar: i => ids.has(i) ? 'no-filtro' : 'fora-filtro' }));
  }
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: () => {
    if (feita) return;
    const r = B.conferirMedida(medidaAtual(), def.alvo, t, def.filtro);
    if (r.ok) {
      feita = true; desenharMontador(); som('ok');
      limpar(ret).append(h('p', { class: 'ok' }, tx(def.ok) || L('A medida bate em todos os filtros.', 'The measure matches in every filter.')));
      ctx.aoMeta();
    } else {
      som('erro');
      const tipo = fmt(def.alvo);
      const onde = r.contexto ? L(`Com o filtro “${r.contexto.v}”`, `With the filter “${r.contexto.v}”`) : L('No total (sem filtro)', 'In the total (no filter)');
      limpar(ret).append(h('p', {}, L(`${onde}, sua medida dá ${B.formatar(r.obtido, fmt(medidaAtual()), 'pt')}, mas a pergunta pede ${B.formatar(r.esperado, tipo, 'pt')}.`, `${onde}, your measure gives ${B.formatar(r.obtido, fmt(medidaAtual()), 'en')}, but the question needs ${B.formatar(r.esperado, tipo, 'en')}.`)),
        def.fb ? rico(def.fb, 'p', { class: 'small' }) : null);
      if (r.contexto && seg) { filtro = r.contexto; atualizar(false); }
      ctx.aoErro?.(`medida:${r.contexto ? 'filtro' : 'total'}`);
    }
  } }, L('Conferir a medida', 'Check the measure'));
  desenharMontador(); atualizar(false);
  return { el: h('div', { class: 'bancada-medida' },
    h('div', { class: 'md-topo' }, montador, h('div', { class: 'md-cartao' }, cartaoValor, textoMedida)),
    seg, tabelaEl, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

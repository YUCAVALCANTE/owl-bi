// Owl.bi: o motor de BI das bancadas, sem tela (testado no Node em testes/bi.test.mjs).
// Tabelas pequenas em memória, medidas no estilo de uma ferramenta de BI (SUM, AVERAGE, COUNTROWS, DISTINCTCOUNT e DIVIDE)
// avaliadas em cada contexto de filtro, e as conferências de grão: chave única e linhas duplicadas.
//
// Tabela: { tabela: {pt, en}, colunas: [{ id, pt, en, tipo: 'texto' | 'num' | 'moeda' | 'data' }], linhas: [[...]] }
// As chaves internas (SOMA, CONTLINHAS...) ficam em português; o que aparece na tela é o nome real da função no Power BI, em inglês nos dois idiomas.
// Medida: { f: 'SOMA' | 'MEDIA' | 'CONTLINHAS' | 'CONTDISTINTA' | 'MAX' | 'MIN', c: idDaColuna }  ou  { div: [medida, medida] }

export const FUNCOES = {
  SOMA: { pt: 'SUM', en: 'SUM', coluna: true },
  MEDIA: { pt: 'AVERAGE', en: 'AVERAGE', coluna: true },
  CONTLINHAS: { pt: 'COUNTROWS', en: 'COUNTROWS', coluna: false },
  CONTDISTINTA: { pt: 'DISTINCTCOUNT', en: 'DISTINCTCOUNT', coluna: true },
  MAX: { pt: 'MAX', en: 'MAX', coluna: true },
  MIN: { pt: 'MIN', en: 'MIN', coluna: true },
};
export const VAZIO = null; // o "em branco" das ferramentas de BI (DIVIDE por zero, média sem linhas)

const txt = (v, lang) => v == null ? v : typeof v === 'object' ? (v[lang] ?? v.pt) : v;
export const idx = (t, c) => { const i = t.colunas.findIndex(x => x.id === c); if (i < 0) throw new Error(`coluna desconhecida: ${c}`); return i; };
// valor comparável de uma célula (textos bilíngues comparam pelo português)
export const valor = (t, linha, c) => txt(linha[idx(t, c)], 'pt');

// ---------- filtros ----------
// filtro: null (todas as linhas), { c, v } (só as linhas em que a coluna c vale v) ou uma lista deles (todos valem juntos)
export const listaFiltros = f => (!f ? [] : Array.isArray(f) ? f : [f]);
export function filtrar(t, filtro) {
  const fs = listaFiltros(filtro);
  if (!fs.length) return t.linhas;
  return t.linhas.filter(l => fs.every(x => valor(t, l, x.c) === x.v));
}
// os valores distintos de uma coluna, na ordem em que aparecem (vira o segmentador da bancada)
export function distintos(t, c) {
  const vistos = [], out = [];
  for (const l of t.linhas) { const v = valor(t, l, c); if (!vistos.includes(v)) { vistos.push(v); out.push(l[idx(t, c)]); } }
  return out;
}
// todos os contextos de filtro de uma coluna: o total e cada valor
export const contextos = (t, c) => [null, ...distintos(t, c).map(v => ({ c, v: txt(v, 'pt') }))];

// ---------- medidas ----------
// Expressões de linha (contexto de linha: colunas calculadas e iteradores SOMAX/MEDIAX):
//   { col: id } | { num: k } | { mul: [r, r] } | { sub: [r, r] } | { soma: [r, r] } | { dividir: [r, r] }
export function avaliarLinha(r, t, linha) {
  if (r.col) { const v = valor(t, linha, r.col); return v == null || v === '' ? null : Number(v); }
  if (r.num != null) return r.num;
  const op = r.mul ? 'mul' : r.sub ? 'sub' : r.soma ? 'soma' : r.dividir ? 'dividir' : null;
  if (!op) throw new Error('expressão de linha desconhecida');
  const [a, b] = r[op].map(x => avaliarLinha(x, t, linha));
  if (a == null || b == null) return null;
  if (op === 'mul') return a * b;
  if (op === 'sub') return a - b;
  if (op === 'soma') return a + b;
  return b === 0 ? null : a / b;
}
// Medidas além de f/c e div:
//   { sub: [m, m] } | { mul: [m, m] }                 aritmética entre medidas (em branco se uma delas for em branco)
//   { calc: m, fixa: [{c, v}] }                      CALCULATE: troca o filtro dessas colunas pelo valor fixo
//   { calc: m, todas: true | [colunas] }             CALCULATE(m, ALL(...)): tira os filtros (de tudo ou dessas colunas)
//   { f: 'SOMAX' | 'MEDIAX', x: expressãoDeLinha }   iteradores: calculam linha a linha e depois somam ou tiram a média
export function avaliar(m, t, filtro = null) {
  if (m.calc) {
    let fs = listaFiltros(filtro);
    if (m.todas === true) fs = [];
    else if (Array.isArray(m.todas)) fs = fs.filter(x => !m.todas.includes(x.c));
    if (m.fixa) { const cols = m.fixa.map(x => x.c); fs = [...fs.filter(x => !cols.includes(x.c)), ...m.fixa]; }
    return avaliar(m.calc, t, fs);
  }
  if (m.sub || m.mul) {
    const [a, b] = (m.sub || m.mul).map(x => avaliar(x, t, filtro));
    if (a == null || b == null) return VAZIO;
    return m.sub ? a - b : a * b;
  }
  if (m.f === 'SOMAX' || m.f === 'MEDIAX') {
    const vs = filtrar(t, filtro).map(l => avaliarLinha(m.x, t, l)).filter(v => v != null);
    if (m.f === 'SOMAX') return vs.reduce((a, v) => a + v, 0);
    return vs.length ? vs.reduce((a, v) => a + v, 0) / vs.length : VAZIO;
  }
  if (m.div) {
    const a = avaliar(m.div[0], t, filtro), b = avaliar(m.div[1], t, filtro);
    if (a == null || b == null || b === 0) return VAZIO; // DIVIDE devolve em branco no lugar do erro
    return a / b;
  }
  const ls = filtrar(t, filtro);
  if (m.f === 'CONTLINHAS') return ls.length;
  const vs = ls.map(l => valor(t, l, m.c)).filter(v => v != null && v !== '');
  switch (m.f) {
    case 'SOMA': return vs.reduce((a, v) => a + Number(v), 0);
    case 'MEDIA': return vs.length ? vs.reduce((a, v) => a + Number(v), 0) / vs.length : VAZIO;
    case 'CONTDISTINTA': return new Set(vs).size;
    case 'MAX': return vs.length ? Math.max(...vs.map(Number)) : VAZIO;
    case 'MIN': return vs.length ? Math.min(...vs.map(Number)) : VAZIO;
    default: throw new Error(`função desconhecida: ${m.f}`);
  }
}
const iguais = (a, b) => (a == null && b == null) || (a != null && b != null && Math.abs(a - b) < 1e-6);
export const mesmoValor = iguais;
// Confere a medida da pessoa com a medida-alvo em TODOS os contextos de filtro (o total e cada valor do segmentador).
// Devolve { ok, contexto, obtido, esperado } com o primeiro contexto em que elas diferem.
export function conferirMedida(m, alvo, t, colFiltro) {
  const cts = colFiltro ? contextos(t, colFiltro) : [null];
  for (const f of cts) {
    const a = avaliar(m, t, f), b = avaliar(alvo, t, f);
    if (!iguais(a, b)) return { ok: false, contexto: f, obtido: a, esperado: b };
  }
  return { ok: true };
}
// Texto da medida como numa ferramenta de BI: DIVIDE(SUM(Vendas[Receita]), SUM(Vendas[Unidades]))
export function escrever(m, t, lang = 'pt') {
  const nomeT = txt(t.tabela, lang) || 'T';
  if (m.div) return `DIVIDE(${escrever(m.div[0], t, lang)}, ${escrever(m.div[1], t, lang)})`;
  const f = FUNCOES[m.f];
  if (!f.coluna) return `${f[lang]}(${nomeT})`;
  const col = t.colunas[idx(t, m.c)];
  return `${f[lang]}(${nomeT}[${col[lang] ?? col.pt}])`;
}

// ---------- grão e chaves ----------
// A coluna identifica cada linha sozinha? Devolve os índices das linhas que repetem um valor dela.
export function repetidas(t, c) {
  const visto = new Map(), rep = new Set();
  t.linhas.forEach((l, i) => {
    const v = valor(t, l, c);
    if (visto.has(v)) { rep.add(i); rep.add(visto.get(v)); } else visto.set(v, i);
  });
  return [...rep].sort((a, b) => a - b);
}
export const chaveUnica = (t, c) => repetidas(t, c).length === 0;
// Linhas inteiras repetidas (todas as colunas iguais a uma linha anterior): as cópias, sem a primeira ocorrência
export function copias(t, cols = t.colunas.map(c => c.id)) {
  const vistas = new Set(), out = [];
  t.linhas.forEach((l, i) => {
    const k = JSON.stringify(cols.map(c => valor(t, l, c)));
    if (vistas.has(k)) out.push(i); else vistas.add(k);
  });
  return out;
}

// ---------- formatação ----------
export function formatar(v, tipo, lang = 'pt', casas = 2) {
  if (v == null || v === '') return lang === 'en' ? '(blank)' : '(em branco)';
  if (tipo === 'texto' || typeof v === 'string' || typeof v === 'object') return String(txt(v, lang));
  const loc = lang === 'en' ? 'en-US' : 'pt-BR';
  if (tipo === 'ano') return String(v);
  if (tipo === 'moeda') return (lang === 'en' ? '$' : 'R$ ') + Number(v).toLocaleString(loc, { minimumFractionDigits: casas, maximumFractionDigits: casas });
  if (tipo === 'pct') return Number(v * 100).toLocaleString(loc, { maximumFractionDigits: 1 }) + '%';
  const inteiro = Number.isInteger(v);
  return Number(v).toLocaleString(loc, { maximumFractionDigits: inteiro ? 0 : casas, minimumFractionDigits: inteiro ? 0 : casas });
}
// tipo de exibição de uma medida: razão de moeda por número continua moeda; contagens são números
export function tipoDe(m, t) {
  if (m.calc) return tipoDe(m.calc, t);
  if (m.sub || m.mul) return tipoDe((m.sub || m.mul)[0], t);
  if (m.f === 'SOMAX' || m.f === 'MEDIAX') return 'moeda';
  if (m.div) { const a = tipoDe(m.div[0], t), b = tipoDe(m.div[1], t); return a === 'moeda' && b !== 'moeda' ? 'moeda' : a === b ? 'num' : a; }
  if (m.f === 'CONTLINHAS' || m.f === 'CONTDISTINTA') return 'num';
  return t.colunas[idx(t, m.c)].tipo === 'moeda' ? 'moeda' : 'num';
}

// ---------- tempo ----------
// Meses como "2026-03". Soma de uma lista de meses numa série { '2026-01': 120, ... } (null quando falta algum mês).
export function somaMeses(serie, meses) {
  let s = 0;
  for (const k of meses) { if (serie[k] == null) return null; s += serie[k]; }
  return s;
}
// Variação percentual de b para a (a ÷ b − 1); em branco se b for zero ou faltar
export const variacao = (a, b) => (a == null || b == null || b === 0 ? VAZIO : a / b - 1);
// Erro percentual absoluto médio (MAPE) entre previsão e real, em fração (0,1 = 10%)
export function mape(prev, real) {
  const ps = real.map((r, i) => (r ? Math.abs((prev[i] - r) / r) : null)).filter(v => v != null);
  return ps.length ? ps.reduce((a, v) => a + v, 0) / ps.length : VAZIO;
}
// Linhas de base ingênuas para os n meses seguintes de uma série (lista de números):
//   ultimo: repete o último valor; media3: média dos 3 últimos; sazonal: o mesmo mês do ano anterior (12 atrás)
export function linhaDeBase(hist, metodo, n) {
  const out = [];
  for (let i = 0; i < n; i++) {
    const k = hist.length + i;
    if (metodo === 'ultimo') out.push(hist[hist.length - 1]);
    else if (metodo === 'media3') out.push(hist.slice(-3).reduce((a, v) => a + v, 0) / 3);
    else if (metodo === 'sazonal') out.push(k - 12 >= 0 ? (k - 12 < hist.length ? hist[k - 12] : out[k - 12 - hist.length]) : null);
    else throw new Error(`método desconhecido: ${metodo}`);
  }
  return out;
}

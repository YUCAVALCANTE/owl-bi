// Owl.bi: o motor de BI das bancadas, sem tela (testado no Node em testes/bi.test.mjs).
// Tabelas pequenas em memória, medidas no estilo de uma ferramenta de BI (SOMA, MÉDIA, CONT.LINHAS, CONT.DISTINTA e DIVIDIR)
// avaliadas em cada contexto de filtro, e as conferências de grão: chave única e linhas duplicadas.
//
// Tabela: { tabela: {pt, en}, colunas: [{ id, pt, en, tipo: 'texto' | 'num' | 'moeda' | 'data' }], linhas: [[...]] }
// Medida: { f: 'SOMA' | 'MEDIA' | 'CONTLINHAS' | 'CONTDISTINTA' | 'MAX' | 'MIN', c: idDaColuna }  ou  { div: [medida, medida] }

export const FUNCOES = {
  SOMA: { pt: 'SOMA', en: 'SUM', coluna: true },
  MEDIA: { pt: 'MÉDIA', en: 'AVERAGE', coluna: true },
  CONTLINHAS: { pt: 'CONT.LINHAS', en: 'COUNTROWS', coluna: false },
  CONTDISTINTA: { pt: 'CONT.DISTINTA', en: 'DISTINCTCOUNT', coluna: true },
  MAX: { pt: 'MÁXIMO', en: 'MAX', coluna: true },
  MIN: { pt: 'MÍNIMO', en: 'MIN', coluna: true },
};
export const VAZIO = null; // o "em branco" das ferramentas de BI (DIVIDIR por zero, média sem linhas)

const txt = (v, lang) => v == null ? v : typeof v === 'object' ? (v[lang] ?? v.pt) : v;
export const idx = (t, c) => { const i = t.colunas.findIndex(x => x.id === c); if (i < 0) throw new Error(`coluna desconhecida: ${c}`); return i; };
// valor comparável de uma célula (textos bilíngues comparam pelo português)
export const valor = (t, linha, c) => txt(linha[idx(t, c)], 'pt');

// ---------- filtros ----------
// filtro: null (todas as linhas) ou { c, v } (só as linhas em que a coluna c vale v)
export function filtrar(t, filtro) {
  if (!filtro) return t.linhas;
  return t.linhas.filter(l => valor(t, l, filtro.c) === filtro.v);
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
export function avaliar(m, t, filtro = null) {
  if (m.div) {
    const a = avaliar(m.div[0], t, filtro), b = avaliar(m.div[1], t, filtro);
    if (a == null || b == null || b === 0) return VAZIO; // DIVIDIR devolve em branco no lugar do erro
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
// Texto da medida como numa ferramenta de BI: DIVIDIR(SOMA(Vendas[Receita]); SOMA(Vendas[Unidades]))
export function escrever(m, t, lang = 'pt') {
  const nomeT = txt(t.tabela, lang) || 'T';
  if (m.div) return `${lang === 'en' ? 'DIVIDE' : 'DIVIDIR'}(${escrever(m.div[0], t, lang)}${lang === 'en' ? ', ' : '; '}${escrever(m.div[1], t, lang)})`;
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
  if (m.div) { const a = tipoDe(m.div[0], t), b = tipoDe(m.div[1], t); return a === 'moeda' && b !== 'moeda' ? 'moeda' : a === b ? 'num' : a; }
  if (m.f === 'CONTLINHAS' || m.f === 'CONTDISTINTA') return 'num';
  return t.colunas[idx(t, m.c)].tipo === 'moeda' ? 'moeda' : 'num';
}

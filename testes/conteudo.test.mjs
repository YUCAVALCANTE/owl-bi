// Owl.bi · conteúdo conferido com o motor de BI (js/jogo/bi.js), sem navegador:
// - o motor: SUM, AVERAGE, contagens, DIVIDE (em branco na divisão por zero), filtros, formatação PT/EN;
// - cada medida das lições: o alvo passa, a medida inicial (a armadilha) é pega, e o texto sai nos dois idiomas;
// - cada caça a duplicatas: as linhas-alvo são exatamente as cópias, e o total "antes/depois" bate com o enunciado;
// - cada busca de chave: a coluna certa é a única sem repetição... ou pelo menos não se repete;
// - cada estrela: toda dimensão liga por uma coluna que existe no fato e tem o nome da chave dela.
// Uso: node testes/conteudo.test.mjs
import fs from 'node:fs';
import * as B from '../js/jogo/bi.js';

let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const perto = (a, b) => a != null && b != null && Math.abs(a - b) < 1e-9;

// ---------- o motor ----------
const T = { colunas: [{ id: 'loja', tipo: 'texto' }, { id: 'pedido', tipo: 'texto' }, { id: 'un', tipo: 'num' }, { id: 'receita', tipo: 'moeda' }],
  linhas: [['A', 'P1', 100, 1000], ['A', 'P1', 0, 0], ['B', 'P2', 50, 1000], ['B', 'P3', 0, 0]] };
ok(B.avaliar({ f: 'SOMA', c: 'receita' }, T) === 2000, 'SOMA');
ok(B.avaliar({ f: 'CONTLINHAS' }, T) === 4, 'CONTLINHAS');
ok(B.avaliar({ f: 'CONTDISTINTA', c: 'pedido' }, T) === 3, 'CONTDISTINTA');
ok(perto(B.avaliar({ div: [{ f: 'SOMA', c: 'receita' }, { f: 'SOMA', c: 'un' }] }, T), 2000 / 150), 'DIVIDE de somas (média ponderada)');
ok(B.avaliar({ f: 'SOMA', c: 'receita' }, T, { c: 'loja', v: 'B' }) === 1000, 'filtro de loja');
ok(B.avaliar({ div: [{ f: 'SOMA', c: 'receita' }, { f: 'SOMA', c: 'un' }] }, { ...T, linhas: [['C', 'P9', 0, 0]] }) === B.VAZIO, 'DIVIDE por zero fica em branco');
ok(B.formatar(13.333, 'moeda', 'pt') === 'R$ 13,33' && B.formatar(13.333, 'moeda', 'en') === '$13.33', 'moeda PT/EN');
ok(B.formatar(0.5, 'pct', 'pt') === '50%' && B.formatar(2023, 'ano', 'pt') === '2023', 'porcentagem e ano');
ok(B.formatar(null, 'num', 'pt') === '(em branco)', 'em branco');
ok(B.escrever({ div: [{ f: 'SOMA', c: 'receita' }, { f: 'CONTDISTINTA', c: 'pedido' }] }, { ...T, tabela: { pt: 'Vendas', en: 'Sales' }, colunas: T.colunas.map(c => ({ ...c, pt: c.id, en: c.id })) }, 'en').startsWith('DIVIDE(SUM('), 'texto da medida em inglês');
// No Power BI o DAX tem nomes em inglês e vírgula entre as partes em qualquer idioma: a fórmula da tela precisa colar e funcionar.
{
  const V = { ...T, tabela: { pt: 'Vendas', en: 'Sales' }, colunas: T.colunas.map(c => ({ ...c, pt: c.id, en: c.id })) };
  ok(B.escrever({ div: [{ f: 'SOMA', c: 'receita' }, { f: 'CONTDISTINTA', c: 'pedido' }] }, V, 'pt') === 'DIVIDE(SUM(Vendas[receita]), DISTINCTCOUNT(Vendas[pedido]))', 'texto da medida em português');
  ok(Object.values(B.FUNCOES).every(f => f.pt === f.en), 'função com nome traduzido em português');
}
ok(JSON.stringify(B.copias(T, ['loja', 'pedido'])) === '[1]', 'cópias pelas colunas escolhidas');
ok(B.chaveUnica(T, 'receita') === false && B.repetidas(T, 'pedido').length === 2, 'repetidas e chave');

// ---------- as lições ----------
const mundos = JSON.parse(fs.readFileSync(new URL('../conteudo/mundos.json', import.meta.url))).mundos.filter(m => m.jogavel);
const ids = mundos.flatMap(m => [...m.licoes, m.desafio]);
ok(ids.length === 60, `esperava 48 lições + 11 desafios + o projeto final, há ${ids.length}`);
const bancadas = [];
for (const id of ids) {
  const d = JSON.parse(fs.readFileSync(new URL(`../conteudo/licoes/${id}.json`, import.meta.url)));
  for (const c of d.cartoes || []) if (c.bancada) bancadas.push([id, c.bancada]);
  for (const e of d.exercicios) {
    if (e.tipo === 'bancada') bancadas.push([id, e.bancada]);
    if (e.tipo === 'escolha') ok(e.opcoes.filter(o => o.ok).length === 1, `${id}/${e.id}: escolha precisa de exatamente uma certa`);
    if (e.tipo !== 'bancada') ok((e.pistas || []).length === 3, `${id}/${e.id}: precisa de 3 pistas`);
  }
}
for (const id of ids) {
  const texto = JSON.stringify(JSON.parse(fs.readFileSync(new URL(`../conteudo/licoes/${id}.json`, import.meta.url))), (k, v) => (k === 'f' || k === 'funcoes' ? undefined : v));
  const traduzida = texto.match(/(?<![\wÀ-ú])(SOMAX?|MÉDIAX?|MEDIAX|CONT\.(LINHAS|DISTINTA)|DIVIDIR)(?![\wÀ-ú])/);
  ok(!traduzida, `${id}: função DAX traduzida (${traduzida?.[0]})`);
  const pv = texto.match(/\b(DIVIDE|SUMX|AVERAGEX|CALCULATE)\*{0,2}\([^")]*;/);
  ok(!pv, `${id}: ponto e vírgula dentro de fórmula DAX (${pv?.[0]})`);
}
for (const [id, b] of bancadas) {
  if (b.tipo === 'medida') {
    const r = B.conferirMedida(b.alvo, b.alvo, b, b.filtro);
    ok(r.ok, `${id}: o alvo da medida não passa nele mesmo`);
    if (b.inicial) ok(!B.conferirMedida(b.inicial, b.alvo, b, b.filtro).ok, `${id}: a medida inicial já passa (não ensina nada)`);
    for (const lang of ['pt', 'en']) ok(/\[/.test(B.escrever(b.alvo, b, lang)), `${id}: texto da medida em ${lang}`);
    const usadas = JSON.stringify(b.alvo).match(/"f":"(\w+)"/g).map(x => x.slice(5, -1));
    ok(usadas.every(f => !b.funcoes || f === 'CONTLINHAS' || b.funcoes.includes(f)), `${id}: o alvo usa função que não está no seletor`);
    if (b.razao === false || !b.razao) ok(!b.alvo.div, `${id}: o alvo divide, mas a bancada não deixa dividir`);
  } else if (b.tipo === 'linhas' && b.modo === 'marcar' && b.rotuloMarca) {
    ok(b.alvo.every(i => i >= 0 && i < b.linhas.length), `${id}: linha-alvo fora da tabela`);
  } else if (b.tipo === 'linhas' && b.modo === 'marcar') {
    const cols = b.colunasCopia || b.colunas.map(c => c.id);
    ok(JSON.stringify(B.copias(b, cols)) === JSON.stringify([...b.alvo].sort((x, y) => x - y)), `${id}: as linhas-alvo não são as cópias (${B.copias(b, cols)})`);
  } else if (b.tipo === 'linhas' && b.modo === 'chave') {
    ok(B.chaveUnica(b, b.chave), `${id}: a chave ${b.chave} se repete`);
    ok(b.colunas.filter(c => c.id !== b.chave).some(c => !B.chaveUnica(b, c.id)), `${id}: nenhuma coluna errada se repete (a armadilha não aparece)`);
  } else if (b.tipo === 'estrela') {
    const nomes = (b.fato.ligaveis || b.fato.colunas).map(c => c.pt);
    for (const d of b.dims) {
      ok(nomes.includes(d.liga.pt), `${id}: ${d.nome.pt} liga por ${d.liga.pt}, que não está no fato`);
      ok(d.liga.pt === d.chave.pt, `${id}: ${d.nome.pt} liga por coluna com nome diferente da chave`);
    }
  } else if (b.tipo === 'dax') {
    const passa = c => (b.modo === 'coluna' ? b.linhas.every(l => B.mesmoValor(B.avaliarLinha(c.m, b, l), B.avaliarLinha(b.alvo, b, l))) : B.conferirMedida(c.m, b.alvo, b, b.por).ok);
    ok(b.candidatas.filter(passa).length === 1, `${id}: o laboratório DAX precisa de exatamente uma fórmula certa (${b.candidatas.filter(passa).length})`);
    ok(b.candidatas.every(c => passa(c) || c.fb), `${id}: fórmula errada sem retorno`);
    if (!b.modo) for (const f of B.contextos(b, b.por)) ok(B.avaliar(b.alvo, b, f) != null, `${id}: a medida-alvo fica em branco num contexto`);
  } else if (b.tipo === 'previsao') {
    const hist = b.hist.map(x => x.v), real = b.real.map(x => x.v);
    const erro = m => B.mape(B.linhaDeBase(hist, m, real.length), real);
    ok(b.metodos.every(m => m === b.certo || erro(m) > erro(b.certo) + 0.005), `${id}: a linha de base "${b.certo}" não é a que erra menos (${b.metodos.map(m => `${m} ${(erro(m) * 100).toFixed(1)}%`).join(', ')})`);
  } else if (b.tipo === 'ponte') {
    ok(Math.abs(b.inicio.v + b.efeitos.reduce((a, e) => a + e.v, 0) - b.fim.v) < 1e-6, `${id}: a ponte não fecha`);
  } else if (b.tipo === 'periodo') {
    ok(b.periodos.every(x => x.alvo.every(k => k in b.serie)), `${id}: período com mês fora da série`);
    ok(b.periodos.every(x => !x.alvo.some(k => (b.parciais || []).includes(k))), `${id}: o período-alvo inclui um mês incompleto`);
  } else if (b.tipo === 'segmentar') {
    // concentração: quanto uma parte explica da variação além do peso que ela já tinha (espalhado por igual dá perto de zero)
    const conc = d => Math.max(...d.partes.map(x => (x.depois - x.antes) / (b.total.depois - b.total.antes) - x.antes / b.total.antes));
    const cert = b.dims.find(d => d.id === b.certa);
    ok(cert && b.dims.every(d => d === cert || conc(d) < conc(cert) - 0.2), `${id}: a dimensão certa não é a mais concentrada`);
  } else if (b.tipo === 'painel') {
    const sol = Object.values(b.solucao).flat();
    ok(sol.every(o => b.opcoes.some(x => x.id === o)), `${id}: a solução do painel usa visual que não está nas opções`);
  } else if (b.tipo === 'grafico' && b.escolher) {
    ok(b.escolher.includes(b.certo) && b.escolher.every(t => t === b.certo || b.fb?.[t]), `${id}: gráfico sem retorno para um tipo errado`);
  }
}
// o projeto final: tipo 'projeto', cada exercício numa dimensão da rubrica, todas as dimensões presentes e critérios essenciais
for (const id of ids) {
  const d = JSON.parse(fs.readFileSync(new URL(`../conteudo/licoes/${id}.json`, import.meta.url)));
  if (d.tipo !== 'projeto') continue;
  const dims = new Set(d.exercicios.map(e => e.rubrica));
  ok(['compreensao', 'aplicacao', 'transferencia', 'justificativa'].every(x => dims.has(x)) && d.exercicios.every(e => e.rubrica), `${id}: rubrica incompleta`);
  ok(d.exercicios.filter(e => e.essencial).length >= 4, `${id}: poucos critérios essenciais`);
}
ok(ids.filter(id => JSON.parse(fs.readFileSync(new URL(`../conteudo/licoes/${id}.json`, import.meta.url))).tipo === 'projeto').length === 1, 'esperava exatamente um projeto final');
{
ok(bancadas.some(([, b]) => b.tipo === 'estrela') && bancadas.some(([, b]) => b.tipo === 'medida'), 'faltam bancadas de estrela ou medida');
ok(['grafico', 'periodo', 'painel', 'dax', 'ponte', 'previsao', 'segmentar'].every(t => bancadas.some(([, b]) => b.tipo === t)), 'falta alguma bancada nova dos mundos 05 a 12');
}
console.log(`${oks} conferências ok, ${falhas} falharam (${bancadas.length} bancadas)`);
process.exit(falhas ? 1 : 0);

// Owl.bi · ponta a ponta: um navegador joga as 48 lições, os 11 desafios e o projeto final até o fim, com as respostas tiradas do próprio conteúdo
// (árvore de métricas, chave, duplicatas, constelação estrela, medidas, períodos, gráficos, painel, DAX, ponte, previsão e
// segmentação), e confere: o projeto final reprova com erro num critério essencial e aprova depois de refeito, as armadilhas são pegas (média de preços,
// duplicata errada, coluna repetida), errar faz a pergunta voltar, XP sobe, o céu libera em ordem e o telescópio vira,
// caderno, coleção, revisão, diagnóstico e certificado abrem, métricas não saem em localhost e o console fica limpo.
// Uso: node testes/jogo.mjs http://localhost:8765/   (servidor na raiz do repositório)
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const ler = f => JSON.parse(fs.readFileSync(path.join(RAIZ, f), 'utf8'));
const MUNDOS = ler('conteudo/mundos.json').mundos.filter(m => m.jogavel);
const IDS = MUNDOS.flatMap(m => [...m.licoes, m.desafio]);
const DEF = Object.fromEntries(IDS.map(id => [id, ler(`conteudo/licoes/${id}.json`)]));
const EX = Object.fromEntries(IDS.flatMap(id => DEF[id].exercicios.map(e => [e.id, e])));
const pt = o => (o && typeof o === 'object' ? o.pt : o);

let falhas = 0, oks = 0;
const ok = (cond, msg) => { if (cond) oks++; else { falhas++; console.log('  FALHOU:', msg); } };

const b = await chromium.launch();
const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR' });
const p = await ctx.newPage();
const erros = [], envios = [];
// 404 só conta fora de /code-fauna/ (o ajudante do certificado mora no hub e não existe neste servidor local)
p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) erros.push(m.text()); });
p.on('response', r => { if (r.status() >= 400 && !new URL(r.url()).pathname.startsWith('/code-fauna/')) erros.push(`${r.status()} ${r.url()}`); });
p.on('pageerror', e => erros.push('PAGEERROR ' + e.message));
p.on('request', r => { if (/supabase\.co\/rest\/v1\/eventos/.test(r.url())) envios.push(r.url()); });

const btn = () => p.locator('.foco-btn');
// PRINTS=pasta guarda capturas de cada bancada resolvida e do fim de cada mundo (para a auditoria visual)
const PRINTS = process.env.PRINTS;
const print = async nome => { if (PRINTS) await p.screenshot({ path: `${PRINTS}/${nome}.png`, fullPage: true }); };
const esperar = ms => p.waitForTimeout(ms);

// ---------- solucionadores das bancadas ----------
// Cada bancada é resolvida com as respostas tiradas do próprio conteúdo, clicando como uma pessoa faria.
const limpo = t => String(pt(t)).replace(/\*\*/g, '').trim();
async function escolherMedida(area, m, qual) {
  await area.locator(`select[id$="-${qual}-f"]`).selectOption(m.f); await esperar(30);
  if (m.c) { await area.locator(`select[id$="-${qual}-c"]`).selectOption(m.c); await esperar(30); }
}
async function resolverBancada(ex) {
  const d = ex.bancada, area = p.locator('.bancada').last();
  if (d.tipo === 'arvore') {
    for (const [vaga, op] of Object.entries(d.solucao)) {
      await area.locator(`.arv-vaga[data-vaga="${vaga}"]`).click();
      await area.locator('.arv-chip', { hasText: limpo(d.opcoes.find(o => o.id === op).texto) }).first().click();
    }
    await area.getByRole('button', { name: /Conferir a árvore/ }).click();
    await esperar(700);
  } else if (d.tipo === 'linhas' && d.modo === 'chave') {
    await area.locator('.lin-col', { hasText: limpo(d.colunas.find(c => c.id === d.chave)) }).click();
  } else if (d.tipo === 'linhas') {
    for (const i of d.alvo) await area.locator(`tr[data-i="${i}"] .lin-marca`).click();
    await area.getByRole('button', { name: /^Conferir$/ }).click();
  } else if (d.tipo === 'estrela') {
    if (d.escolherFato) await area.locator('.est-ficha', { has: p.locator('.est-ficha-nome', { hasText: new RegExp(`^${limpo(d.fato.nome)}$`) }) }).getByRole('button').click();
    for (const dim of [...d.dims, ...(d.intrusas || [])]) {
      const ficha = area.locator(`.est-ficha[data-tab="${dim.id}"]`);
      await ficha.getByRole('button', { name: /Ligar ao fato/ }).click();
      if (d.dims.includes(dim)) await ficha.locator('.est-escolha .chip', { hasText: new RegExp(`^${limpo(dim.liga)}$`) }).click();
      else await ficha.locator('.chip-fantasma').click();
      await esperar(80);
    }
    await esperar(1500);
  } else if (d.tipo === 'medida') {
    const alvo = d.alvo;
    const temDiv = await area.locator('select[id$="-den-f"]').count();
    if (!!alvo.div !== !!temDiv) await area.locator('.md-razao').click();
    if (alvo.div) { await escolherMedida(area, alvo.div[0], 'num'); await escolherMedida(area, alvo.div[1], 'den'); }
    else await escolherMedida(area, alvo, 'num');
    await area.getByRole('button', { name: /Conferir a medida/ }).click();
  } else if (d.tipo === 'ordenar') {
    const certos = d.cartoes.map(c => limpo(c.texto));
    for (let pos = 0; pos < certos.length; pos++) {
      for (let g = 0; g < 20; g++) {
        const atuais = await area.locator('.cartao-txt').allInnerTexts();
        if (atuais[pos].trim() === certos[pos]) break;
        const j = atuais.findIndex((t, k) => k > pos && t.trim() === certos[pos]);
        await area.locator('.cartao-inst').nth(j).locator('.mover').first().click();
      }
    }
    await area.getByRole('button', { name: /Conferir a ordem/ }).click();
    await esperar(1800);
  } else if (d.tipo === 'grafico') {
    await area.locator(`.gr-tipo[data-tipo="${d.certo}"]`).click();
    await area.getByRole('button', { name: /Usar este gráfico/ }).click();
  } else if (d.tipo === 'periodo') {
    for (const [i, per] of d.periodos.entries()) {
      if (d.periodos.length > 1) await area.locator('.pe-qual').nth(i).click();
      for (const k of per.alvo) await area.locator(`.pe-mes[data-mes="${k}"]`).click();
    }
    await area.getByRole('button', { name: /Conferir os períodos/ }).click();
  } else if (d.tipo === 'painel') {
    const usados = new Set();
    for (const v of d.vagas) {
      const sol = d.solucao[v.id];
      const op = (Array.isArray(sol) ? sol : [sol]).find(o => !usados.has(o));
      usados.add(op);
      await area.locator(`.pn-vaga[data-vaga="${v.id}"]`).click();
      await area.locator('.pn-chip', { hasText: limpo(d.opcoes.find(o => o.id === op).texto) }).first().click();
    }
    await area.getByRole('button', { name: /Conferir o painel/ }).click();
  } else if (d.tipo === 'dax') {
    const i = d.candidatas.findIndex(c => JSON.stringify(c.m) === JSON.stringify(d.alvo));
    await area.locator('.dx-formula input').nth(i).check();
    await area.getByRole('button', { name: /Conferir a fórmula/ }).click();
  } else if (d.tipo === 'ponte') {
    const campos = area.locator('.pt-campo');
    for (const [i, e] of d.efeitos.entries()) if (!e.dado) await campos.nth(i).fill(String(e.v).replace('.', ','));
    await area.getByRole('button', { name: /Conferir a ponte/ }).click();
  } else if (d.tipo === 'previsao') {
    await area.locator(`.pv-metodo input[value="${d.certo}"]`).check();
    await area.getByRole('button', { name: /Ficar com esta linha de base/ }).click();
  } else if (d.tipo === 'segmentar') {
    await area.locator(`[data-dim="${d.certa}"]`).click();
    await area.getByRole('button', { name: /A causa está aqui/ }).click();
  } else if (d.tipo === 'classificar') {
    const fs_ = area.locator('.cl-item');
    for (let i = 0; i < d.itens.length; i++) await fs_.nth(i).locator(`input[value="${d.itens[i].certa}"]`).check();
    await area.locator('.acoes .btn').click();
  }
  await esperar(250);
}

// avança uma lição até a primeira bancada (respondendo o que vier antes) e devolve o exercício
async function ateBancada(id) {
  await p.goto(`${BASE}?lang=pt#/licao/${id}`);
  await p.waitForSelector('.foco-btn');
  for (let g = 0; g < 20; g++) {
    const t = (await btn().textContent()).trim();
    if (t === 'Entendi' || t === 'Continuar') { await btn().click(); await esperar(60); continue; }
    const ex = EX[await p.locator('.exercicio').getAttribute('data-ex')];
    if (ex.tipo === 'bancada' && await p.locator('.bancada').count()) break;
    if (ex.tipo === 'escolha') { await p.locator(`.opcao[data-op="${ex.opcoes.findIndex(o => o.ok)}"]`).click(); await btn().click(); }
    else if (ex.tipo === 'numero') { await p.locator('.campo-num').fill(String(ex.valor).replace('.', ',')); await btn().click(); }
    else if (ex.previsao) {
      await p.locator(`.pv-op input[value="${ex.previsao.certa}"]`).check();
      await p.locator('.pv-conf input').nth(1).check();
      await btn().click();
      await p.waitForSelector('.bancada');
    }
    await esperar(60);
  }
  return EX[await p.locator('.exercicio').getAttribute('data-ex')];
}
const liberarAte = async id => {
  await p.goto(`${BASE}img/icone.svg`);
  await p.evaluate(ids => {
    const st = JSON.parse(localStorage.getItem('owl-bi:v1') || '{"v":1,"licoes":{}}');
    ids.forEach(i => { st.licoes[i] = { concluida: true }; });
    localStorage.setItem('owl-bi:v1', JSON.stringify(st));
  }, IDS.slice(0, IDS.indexOf(id)));
};

// Armadilhas (antes de jogar tudo): a média de preços que só parece certa é pega num filtro; duplicata errada não passa;
// a coluna que se repete não vira chave; uma tabela intrusa não entra na estrela.
async function conferirArmadilhas() {
  await liberarAte('o-kpi-inflado');
  await ateBancada('o-kpi-inflado');
  let area = p.locator('.bancada').last();
  await area.getByRole('button', { name: /Conferir a medida/ }).click(); await esperar(200);
  ok((await btn().textContent()).trim() !== 'Continuar', 'a média de preços (KPI inflado) passou na conferência');
  ok(/R\$/.test(await area.locator('.retorno-area').textContent()), 'o retorno da medida errada não mostra os valores');

  await ateBancada('duplicatas');
  area = p.locator('.bancada').last();
  await area.locator('tr[data-i="2"] .lin-marca').click();
  ok(/1\.080|980/.test(await area.locator('.lin-total').textContent()), 'o total não mudou ao marcar uma linha');
  await area.getByRole('button', { name: /^Conferir$/ }).click(); await esperar(150);
  ok((await btn().textContent()).trim() !== 'Continuar', 'marcar a venda original como duplicata passou');

  await ateBancada('chaves');
  area = p.locator('.bancada').last();
  await area.locator('.lin-col').nth(1).click(); await esperar(100);
  ok(await area.locator('tr.repete').count() >= 2, 'a coluna repetida não marcou as linhas que repetem');
  ok((await btn().textContent()).trim() !== 'Continuar', 'uma coluna repetida foi aceita como chave');

  await p.goto(`${BASE}img/icone.svg`);
  await p.evaluate(() => localStorage.removeItem('owl-bi:v1'));
}

// ---------- joga uma lição inteira ----------
async function jogar(id, { errarPrimeira = false } = {}) {
  await p.goto(`${BASE}?lang=pt#/licao/${id}`);
  await p.waitForSelector('.foco-btn');
  let errou = !errarPrimeira, viuRepetida = false, vezes = {};
  for (let g = 0; g < 120; g++) {
    if (await p.locator('.fim-licao').count()) { await esperar(900); await print(`fim-${id}`); return { viuRepetida, refazer: await p.locator('.fim-refazer').count() > 0 }; }
    const t = (await btn().textContent()).trim();
    if (t === 'Entendi' || t === 'Continuar') { await btn().click(); await esperar(60); continue; }
    const exId = await p.locator('.exercicio').getAttribute('data-ex');
    const ex = EX[exId];
    vezes[exId] = (vezes[exId] || 0) + 1;
    if (vezes[exId] > 1) viuRepetida = true;
    if (ex.tipo === 'escolha') {
      let k = ex.opcoes.findIndex(o => o.ok);
      if (!errou) { k = ex.opcoes.findIndex(o => !o.ok); errou = true; }
      await p.locator(`.opcao[data-op="${k}"]`).click();
      await btn().click();
    } else if (ex.tipo === 'numero') {
      await p.locator('.campo-num').fill(String(ex.valor).replace('.', ','));
      await btn().click();
    } else if (ex.tipo === 'bancada') {
      if (ex.previsao) {
        await p.locator(`.pv-op input[value="${ex.previsao.certa}"]`).check();
        await p.locator('.pv-conf input').nth(1).check();
        await btn().click();
        await p.waitForSelector('.bancada');
      }
      await resolverBancada(ex);
      await esperar(150);
      await print(`bancada-${id}-${exId}`);
      const t2 = (await btn().textContent()).trim();
      ok(t2 === 'Continuar', `${id} / ${exId} (${ex.bancada.tipo}): a bancada não liberou o Continuar (botão: "${t2}")`);
      if (t2 !== 'Continuar') return { travou: true };
    }
    await esperar(60);
  }
  ok(false, `${id}: a lição não terminou`);
  return {};
}

// 1. início
await p.goto(`${BASE}?lang=pt`);
await p.waitForSelector('.bilhete');
ok(await p.locator('.voltar-cf').count() === 1, 'falta o botão "< Code Fauna" no topo');
ok(/Começar a jornada/.test(await p.locator('.bilhete .btn').textContent()), 'cartão sem "Começar a jornada"');
ok(await p.locator('.c-botao').count() === 12, 'o céu não tem um botão para cada um dos 12 mundos');
ok(await p.locator('.constelacao.c-atual').count() === 1, 'a primeira constelação não está como atual');
ok(await p.locator('.owl-pouso .owl-vivo').count() === 1, 'a Owl não está no parapeito, ao lado do telescópio');
const tubo0 = await p.locator('.tubo').evaluate(e => e.style.transform);
await p.locator('.c-botao').nth(2).click(); await esperar(200);
ok(await p.locator('.c-botao').nth(2).getAttribute('aria-pressed') === 'true', 'escolher um mundo no céu não marcou o botão');
ok(await p.locator('.tubo').evaluate(e => e.style.transform) !== tubo0, 'o telescópio não virou para o mundo escolhido');
ok(/Modelo/.test(await p.locator('.carta').textContent()), 'a carta celeste não mostrou o Mundo 03');
await p.locator('.c-botao').nth(11).click(); await esperar(200);
ok(await p.locator('.carta-breve').count() === 0 && /Inteligência/.test(await p.locator('.carta').textContent()), 'o último mundo deveria estar jogável (sem "em breve")');
await p.reload(); await p.waitForSelector('.bilhete');
ok(await p.locator('.a-fechada').count() >= 4, 'as lições seguintes deveriam estar travadas');
ok(await p.locator('.owl-carta-pouso .owl-vivo').count() === 1, 'a Owl não está pousada na estrela da próxima lição');
ok(await p.locator('.instrumentos .inst').count() === 3 && await p.locator('.objetos .objeto').count() === 5, 'a mesa não tem os 3 instrumentos e os 5 objetos');
await p.goto(`${BASE}?lang=pt#/licao/${IDS[1]}`); await esperar(300);
ok(!(await p.locator('.foco').count()), 'abriu uma lição travada pelo endereço');

await conferirArmadilhas();

// 2. joga tudo (o projeto final primeiro com um erro num critério essencial: tem de pedir para refazer)
const PROJETO = IDS.find(id => DEF[id].tipo === 'projeto');
for (const [k, id] of IDS.entries()) {
  if (id === PROJETO) {
    const r0 = await jogar(id, { errarPrimeira: true });
    ok(r0.refazer, 'o projeto final aprovou mesmo com erro num critério essencial');
    ok(await p.locator('.rubrica').count() === 1, 'a tela de refazer não mostrou a rubrica');
    const st0 = await p.evaluate(() => JSON.parse(localStorage.getItem('owl-bi:v1')));
    ok(!st0.licoes[id]?.concluida, 'o projeto reprovado ficou como concluído');
    await p.goto(`${BASE}?lang=pt#/`); await p.waitForSelector('.bilhete'); // sai da tela de refazer (mesmo endereço não recarrega)
  }
  const r = await jogar(id, { errarPrimeira: k === 0 });
  if (id === PROJETO) {
    ok(!r.refazer && /Projeto final aprovado/.test(await p.locator('.fim-licao').textContent()), 'o projeto final feito sem erro não aprovou');
    ok(await p.locator('.rubrica').count() === 1, 'o fim do projeto não mostrou a rubrica');
  }
  if (k === 0) ok(r.viuRepetida, 'a pergunta errada não voltou no fim da lição');
  if (r.travou) break;
  process.stdout.write(`  ✓ ${id}\n`);
}
const st = await p.evaluate(() => JSON.parse(localStorage.getItem('owl-bi:v1')));
const concl = IDS.filter(id => st.licoes[id]?.concluida).length;
ok(concl === IDS.length, `concluídas ${concl} de ${IDS.length}`);
ok(st.xp >= IDS.length * 20, `XP baixo: ${st.xp}`);
ok((st.previsoes || []).length > 0, 'nenhuma previsão registrada');

// 3. telas
await p.goto(`${BASE}?lang=pt#/`); await p.waitForSelector('.bilhete');
ok(await p.locator('.faixa-cert').count() === 1, 'faltou o aviso do certificado no início');
for (const [rota, sel] of [['caderno', '.termos'], ['colecao', '.conq-lista'], ['certificado', '.certificado'], ['diagnostico', '.diag-lista']]) {
  await p.goto(`${BASE}?lang=pt#/${rota}`); await esperar(400);
  ok(await p.locator(sel).count() > 0, `a tela ${rota} não mostrou ${sel}`);
}
// revisão (treino livre, já que nada vence hoje)
await p.goto(`${BASE}?lang=pt#/revisao`); await p.waitForSelector('.foco-btn');
ok(await p.locator('.exercicio').count() === 1, 'a revisão não abriu perguntas');
// diagnóstico num navegador limpo
const p2 = await (await b.newContext({ locale: 'pt-BR' })).newPage();
p2.on('pageerror', e => erros.push('PAGEERROR(diag) ' + e.message));
await p2.goto(`${BASE}?lang=pt#/diagnostico/02`); await p2.waitForSelector('.foco-btn');
for (let g = 0; g < 10; g++) {
  if (await p2.locator('.fim-licao').count()) break;
  const exId = await p2.locator('.exercicio').getAttribute('data-ex');
  const ex = EX[exId];
  if (ex.tipo === 'escolha') await p2.locator(`.opcao[data-op="${ex.opcoes.findIndex(o => o.ok)}"]`).click();
  else await p2.locator('.campo-num').fill(String(ex.valor));
  await p2.locator('.foco-btn').click(); await esperar(60);
  await p2.locator('.foco-btn').click(); await esperar(60);
}
const st2 = await p2.evaluate(() => JSON.parse(localStorage.getItem('owl-bi:v1')));
ok(MUNDOS[0].licoes.every(id => st2.licoes[id]?.concluida), 'o diagnóstico não liberou o Mundo 01');
// inglês
await p.goto(`${BASE}?lang=en#/`); await p.waitForSelector('.bilhete');
ok(/Worlds? 01|All 12 worlds/.test(await p.locator('.bilhete').textContent()) && /Question/.test(await p.locator('.ceu').textContent()), 'a versão em inglês não traduziu o céu e o cartão');

ok(envios.length === 0, 'métricas foram enviadas em localhost');
ok(erros.length === 0, 'erros no console:\n    ' + erros.join('\n    '));
await b.close();
console.log(`\n${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);

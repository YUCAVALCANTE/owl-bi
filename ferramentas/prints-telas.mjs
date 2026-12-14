// Owl.bi · capturas de todas as telas (computador e celular) para conferir a identidade visual.
// Uso: node ferramentas/prints-telas.mjs http://localhost:8766/ pasta-de-saida
import { createRequire } from 'module';
import fs from 'fs';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BASE = (process.argv[2] || 'http://localhost:8766/').replace(/\/?$/, '/');
const SAIDA = process.argv[3] || '/tmp/prints';
fs.mkdirSync(SAIDA, { recursive: true });
const ordem = JSON.parse(fs.readFileSync(new URL('../conteudo/mundos.json', import.meta.url))).mundos.filter(m => m.jogavel).flatMap(m => [...m.licoes, m.desafio]);
const b = await chromium.launch();
const erros = [];
for (const [nome, vp] of [['pc', { width: 1280, height: 900 }], ['cel', { width: 390, height: 844 }]]) {
  const ctx = await b.newContext({ viewport: vp, locale: 'pt-BR', deviceScaleFactor: 1, reducedMotion: 'reduce' });
  const p = await ctx.newPage();
  p.on('pageerror', e => erros.push(e.message));
  const estado = async n => {
    await p.goto(`${BASE}img/icone.svg`);
    await p.evaluate(([ids, n]) => {
      const st = { v: 1, licoes: {}, xp: n * 12, dias: [], meta: { porSemana: 3 }, revisao: {}, revisoes: [], previsoes: [], ajustes: {} };
      const hoje = Math.floor((Date.now() - new Date().getTimezoneOffset() * 60000) / 86400000);
      if (n) st.dias = [hoje - 2, hoje - 1, hoje];
      ids.slice(0, n).forEach(i => { st.licoes[i] = { concluida: true, concluidaEm: Date.now() }; });
      localStorage.setItem('owl-bi:v1', JSON.stringify(st));
    }, [ordem, n]);
  };
  const tirar = async (arq, hash, full = true) => {
    await p.goto(`${BASE}${hash}`); await p.waitForTimeout(900);
    await p.screenshot({ path: `${SAIDA}/${nome}-${arq}.png`, fullPage: full });
  };
  await estado(0); await tirar('inicio-novo', '');
  await estado(6); await tirar('inicio-meio', '');
  await tirar('caderno', '#/caderno'); await tirar('colecao', '#/colecao');
  await tirar('diagnostico', '#/diagnostico'); await tirar('certificado', '#/certificado');
  await tirar('licao-cartao', `#/licao/${ordem[6]}`, false);
  // avança até o primeiro exercício
  for (let i = 0; i < 6; i++) { const t = (await p.locator('.foco-btn').textContent()).trim(); if (!/Entendi/.test(t)) break; await p.locator('.foco-btn').click(); await p.waitForTimeout(250); }
  await p.waitForTimeout(400); await p.screenshot({ path: `${SAIDA}/${nome}-licao-exercicio.png`, fullPage: true });
  await tirar('revisao', '#/revisao', false);
  await ctx.close();
}
await b.close();
console.log(erros.length ? 'ERROS: ' + erros.join(' | ') : 'capturas ok em ' + SAIDA);

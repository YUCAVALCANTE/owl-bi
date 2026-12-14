// Owl.bi · ementa e páginas estáticas no Chromium: idioma, links para o jogo,
// celular sem rolagem lateral, movimento reduzido, páginas de aula e 404.
// Uso: node testes/e2e.js http://localhost:8765/   (servidor na raiz do repositório)
const { chromium, devices } = require('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };

(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ locale: 'pt-BR' })).newPage();
  const erros = [];
  p.on('pageerror', e => erros.push(e.message));
  p.on('console', m => { if (m.type() === 'error') erros.push(m.text()); });

  await p.goto(BASE + 'ementa/?lang=pt');
  ok(await p.locator('.voltar-cf').count() === 1, 'ementa sem "< Code Fauna"');
  ok(await p.locator('a[href="../"]').count() >= 1, 'a ementa não leva ao jogo (../)');
  ok(await p.locator('.mundo').count() === 12, 'a ementa não lista os 12 mundos');
  ok(await p.locator('.mascote .owl').count() === 1, 'a ementa não mostra a Owl do jogo');
  ok(!/Em desenho|Em breve/.test(await p.textContent('.hero-acoes')), 'a ementa ainda diz que o jogo não existe');
  await p.click('[data-set-lang="en"]');
  ok(/Play now/.test(await p.textContent('.hero-acoes')), 'o botão de idioma não traduziu a ementa');
  ok(await p.evaluate(() => document.documentElement.lang) === 'en', 'lang do documento não mudou');
  // o jogo na raiz: texto para busca antes do JavaScript e as 16 aulas
  const html = await (await p.request.get(BASE)).text();
  ok(/<h1>Owl\.bi: curso de Business Intelligence/.test(html), 'o HTML do jogo não tem o texto para busca');
  ok((html.match(/href="aulas\//g) || []).length === 16, 'o HTML do jogo não lista as 16 aulas');

  // celular
  const m = await (await b.newContext({ ...devices['iPhone 13'] })).newPage();
  for (const u of ['ementa/', '', 'aulas/esquema-estrela-star-schema-power-bi/']) {
    await m.goto(BASE + u); await m.waitForTimeout(500);
    ok(await m.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), `rolagem lateral no celular em /${u}`);
  }
  // movimento reduzido: nada anima
  const r = await (await b.newContext({ reducedMotion: 'reduce' })).newPage();
  await r.goto(BASE + 'ementa/'); await r.waitForTimeout(300);
  await r.goto(BASE); await r.waitForSelector('.cartao-jornada');
  ok(await r.evaluate(() => document.documentElement.classList.contains('sem-movimento')), 'jogo não respeitou movimento reduzido');
  // aulas
  await p.goto(BASE + 'aulas/esquema-estrela-star-schema-power-bi/');
  ok(await p.locator('a[href="../../#/licao/a-constelacao-estrela"]').count() >= 1, 'a aula não leva à lição no jogo');
  ok(await p.locator('script[type="application/ld+json"]').count() === 1, 'a aula não tem JSON-LD');
  ok(!erros.length, 'erros no console: ' + erros.join(' | '));
  // 404 (usa caminhos absolutos /owl-bi/, que só existem no GitHub Pages: por isso fica fora da conferência do console)
  await p.goto(BASE + '404.html');
  ok(await p.locator('a[href="/owl-bi/"]').count() >= 1, 'a 404 não leva ao jogo');
  await b.close();
  console.log(`${oks} conferências ok, ${falhas} falharam`);
  process.exit(falhas ? 1 : 0);
})();

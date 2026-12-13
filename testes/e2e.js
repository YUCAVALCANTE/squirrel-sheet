// Squirrel.sheet · ementa e páginas estáticas no Chromium: idioma, demonstração do reajuste ($), links para o jogo,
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
  ok((await p.textContent('#ementa-tit')).includes('Catorze mundos'), 'título da ementa em português');
  ok(await p.locator('a[href="../"]').count() >= 1, 'a ementa não leva ao jogo (../)');
  ok(await p.locator('.mundo').count() === 14, 'a ementa não lista os 14 mundos');
  ok(await p.locator('a[href^="../aulas/"]').count() === 16, 'a ementa não lista as 16 aulas abertas');
  // demonstração: sem $ o reajuste foge ao copiar; com $B$1 todas as linhas acompanham
  await p.click('#demo-copiar');
  ok(/B5\*\(1\+B2\)/.test(await p.textContent('#demo-msg')), 'a demonstração não mostrou a fórmula quebrada');
  ok(await p.locator('#demo-grade td.quebrada').count() === 3, 'a demonstração não marcou as linhas quebradas');
  await p.check('input[name="demo-f"][value="abs"]');
  await p.click('#demo-copiar');
  ok(await p.locator('#demo-grade td.quebrada').count() === 0, 'com $B$1 ainda há linhas quebradas');
  await p.fill('#demo-reaj', '20');
  ok(/R\$\s?6,00/.test(await p.textContent('#demo-grade')), 'mudar o reajuste não recalculou (5 × 1,2 = 6,00)');
  await p.click('#b-idioma');
  ok((await p.textContent('#ementa-tit')).includes('Fourteen worlds'), 'o botão de idioma não traduziu a ementa');
  ok(await p.evaluate(() => document.documentElement.lang) === 'en', 'lang do documento não mudou');

  // celular
  const m = await (await b.newContext({ ...devices['iPhone 13'] })).newPage();
  for (const u of ['ementa/', '', 'aulas/referencia-absoluta-excel-cifrao/']) {
    await m.goto(BASE + u); await m.waitForTimeout(500);
    ok(await m.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), `rolagem lateral no celular em /${u}`);
  }
  // movimento reduzido: nada anima
  const r = await (await b.newContext({ reducedMotion: 'reduce' })).newPage();
  await r.goto(BASE + 'ementa/'); await r.waitForTimeout(300);
  ok(await r.evaluate(() => document.documentElement.classList.contains('parado')), 'ementa não pausou as animações com movimento reduzido');
  await r.goto(BASE); await r.waitForSelector('.cartao-jornada');
  ok(await r.evaluate(() => document.documentElement.classList.contains('sem-movimento')), 'jogo não respeitou movimento reduzido');
  // aulas
  await p.goto(BASE + 'aulas/referencia-absoluta-excel-cifrao/');
  ok(await p.locator('a[href="../../#/licao/o-cifrao"]').count() >= 1, 'a aula não leva à lição no jogo');
  ok(await p.locator('script[type="application/ld+json"]').count() === 1, 'a aula não tem JSON-LD');
  ok(!erros.length, 'erros no console: ' + erros.join(' | '));
  // 404 (usa caminhos absolutos /squirrel-sheet/, que só existem no GitHub Pages: por isso fica fora da conferência do console)
  await p.goto(BASE + '404.html');
  ok(await p.locator('a[href="/squirrel-sheet/"]').count() >= 1, 'a 404 não leva ao jogo');
  await b.close();
  console.log(`${oks} conferências ok, ${falhas} falharam`);
  process.exit(falhas ? 1 : 0);
})();

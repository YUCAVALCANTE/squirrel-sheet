// Prints para a auditoria de UI/UX (passo 7 do prompt de jogo novo).
// Tira, no computador (1280x900) e no celular (390x844), em PT e EN: capa, mapa, lição,
// retorno de erro, retorno de acerto e comemoração do fim da lição. Também repete o celular em PT
// com "reduzir movimento" e mede rolagem vertical e lateral de cada tela.
// Uso: node ferramentas/prints-uiux.mjs http://localhost:8765/ pasta-de-saida
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright');

const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const SAIDA = process.argv[3] || 'prints-uiux';
fs.mkdirSync(SAIDA, { recursive: true });

const TAMANHOS = {
  computador: { viewport: { width: 1280, height: 900 } },
  celular: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
};
const LICAO = 'a-grade-e-o-endereco';
const medidas = [];
const DEF = await (await fetch(`${BASE}conteudo/licoes/${LICAO}.json`)).json();

async function rodada(b, tam, lang, reduzir) {
  const ctx = await b.newContext({ ...TAMANHOS[tam], locale: lang === 'pt' ? 'pt-BR' : 'en-US', reducedMotion: reduzir ? 'reduce' : 'no-preference' });
  const p = await ctx.newPage();
  const erros = [];
  p.on('pageerror', e => erros.push(e.message));
  const nome = `${tam}-${lang}${reduzir ? '-reduzir' : ''}`;
  const print = async tela => {
    await p.waitForTimeout(reduzir ? 150 : 700);
    await p.screenshot({ path: path.join(SAIDA, `${nome}-${tela}.png`) });
    const m = await p.evaluate(() => ({ altura: document.documentElement.scrollHeight, vh: innerHeight, lateral: document.documentElement.scrollWidth - innerWidth }));
    medidas.push({ rodada: nome, tela, ...m });
  };
  const btn = p.locator('.foco-btn');

  await p.goto(`${BASE}?lang=${lang}`);
  await p.waitForSelector('.cartao-jornada');
  await print('1-capa');
  // mapa: a aba Resumo da pasta de trabalho, com os 14 mundos
  await p.locator('.aba').first().click();
  await print('2-mapa');

  await p.goto(`${BASE}?lang=${lang}#/licao/${LICAO}`);
  await p.waitForSelector('.foco-btn');
  await print('3-licao');
  let errou = false, acertou = false;
  for (let g = 0; g < 30; g++) {
    if (await p.locator('.fim-licao').count()) break;
    const op = p.locator('.opcao');
    if (await op.count() && !(await btn.isEnabled() && /Continu/.test(await btn.textContent()))) {
      // erra a primeira pergunta e acerta as outras (a resposta certa vem do arquivo da lição)
      const exId = await p.locator('.exercicio').getAttribute('data-ex');
      const certa = DEF.exercicios.find(e => e.id === exId).opcoes.findIndex(o => o.ok);
      const k = !errou ? (certa === 0 ? 1 : 0) : certa;
      await op.nth(k).click();
      await btn.click();
      if (!errou) { errou = true; await print('4-erro'); }
      else if (!acertou && await p.locator('.foco-rodape.ok').count()) { acertou = true; await print('5-acerto'); }
    } else if (await p.locator('.bancada td[data-celula="B2"]').count() && await btn.isDisabled()) {
      await p.locator('.bancada td[data-celula="B2"]').last().click();
      await p.locator('.bancada .btn-apontar').last().click();
      await p.waitForTimeout(250);
      if (!acertou) { acertou = true; await print('5-acerto'); }
    }
    if (await btn.isEnabled()) await btn.click();
    await p.waitForTimeout(120);
  }
  if (await p.locator('.fim-licao').count()) await print('6-comemoracao');
  else medidas.push({ rodada: nome, tela: '6-comemoracao', falhou: 'a lição não terminou' });
  if (erros.length) medidas.push({ rodada: nome, erros });
  await ctx.close();
}

const b = await chromium.launch();
for (const tam of Object.keys(TAMANHOS)) for (const lang of ['pt', 'en']) await rodada(b, tam, lang, false);
await rodada(b, 'celular', 'pt', true);
await b.close();
fs.writeFileSync(path.join(SAIDA, 'medidas.json'), JSON.stringify(medidas, null, 2));
for (const m of medidas) console.log(m.rodada.padEnd(22), (m.tela || '').padEnd(14), m.falhou || (m.erros ? 'ERROS ' + m.erros.join(' | ') : `altura ${m.altura}/${m.vh}${m.lateral ? ' LATERAL ' + m.lateral : ''}`));

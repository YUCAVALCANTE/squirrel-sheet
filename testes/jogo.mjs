// Squirrel.sheet · ponta a ponta: um navegador joga todas as lições e desafios até o fim, digitando as fórmulas
// na planilha com as respostas tiradas do próprio conteúdo, e confere: o $ esquecido é pego, errar faz a pergunta voltar, XP e nível sobem, o mapa libera em ordem,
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
const esperar = ms => p.waitForTimeout(ms);

// ---------- solucionadores das bancadas ----------
// Planilha: digita a fórmula de cada célula da solução na barra fx (Enter confirma), usa os botões de copiar para baixo
// e confere. No modo apontar, clica na célula da resposta e confirma.
async function resolverBancada(ex) {
  const d = ex.bancada, area = p.locator('.bancada').last();
  if (d.tipo === 'planilha' && d.modo === 'apontar') {
    await area.locator(`td[data-celula="${d.resposta}"]`).click();
    await area.locator('.btn-apontar').click();
  } else if (d.tipo === 'planilha') {
    for (const [cel, f] of Object.entries(d.solucao)) {
      await area.locator(`td[data-celula="${cel}"]`).click();
      const campo = area.locator('.pl-campo');
      await campo.click();
      await campo.fill(String(pt(f)));
      await campo.press('Enter');
      await esperar(40);
    }
    const n = await area.locator('.btn-preencher').count();
    for (let i = 0; i < n; i++) { await area.locator('.btn-preencher').nth(i).click(); await esperar(120); }
    await area.locator('.btn-conferir').click();
  } else if (d.tipo === 'ordenar') {
    const certos = d.cartoes.map(c => pt(c.texto));
    for (let pos = 0; pos < certos.length; pos++) {
      for (let g = 0; g < 20; g++) {
        const atuais = await area.locator('.cartao-txt').allInnerTexts();
        if (atuais[pos].trim() === certos[pos].replace(/\*\*/g, '')) break;
        const j = atuais.findIndex((t, k) => k > pos && t.trim() === certos[pos].replace(/\*\*/g, ''));
        await area.locator('.cartao-inst').nth(j).locator('.mover').first().click();
      }
    }
    await area.getByRole('button', { name: /Conferir a ordem/ }).click();
    await esperar(1800);
  } else if (d.tipo === 'dinamica') {
    const m = d.meta;
    if (d.novas) await area.locator('.dn-chegar').click();
    if (m.atualizada) await area.locator('.dn-atualizar').click();
    await area.locator('.dn-linhas').selectOption(String(m.linhas));
    await area.locator('.dn-colunas').selectOption(m.colunas == null ? '' : String(m.colunas));
    await area.locator('.dn-valores').selectOption(String(m.valores));
    await area.locator('.dn-resumo').selectOption(m.resumo);
    if (m.agrupar) await area.locator('.dn-agrupar').check();
    if (m.filtro) { await area.locator('.dn-filtro').selectOption(String(m.filtro.campo)); await area.locator('.dn-filtro-valor').selectOption(pt(m.filtro.valor)); }
    await area.locator('.dn-conferir').click();
  } else if (d.tipo === 'grafico') {
    await area.locator(`.gr-tipos input[value="${d.meta.tipo}"]`).check();
    if (d.meta.zero != null && (await area.locator('.gr-zero').isChecked()) !== d.meta.zero) await area.locator('.gr-zero').click();
    await area.locator('.gr-conferir').click();
  } else if (d.tipo === 'consulta') {
    if (d.novos) { await area.locator('.cq-novo').click(); await area.locator('.cq-atualizar').click(); }
    for (const id of d.meta) if (!(d.inicial || []).includes(id)) await area.locator(`.cq-add[data-passo="${id}"]`).click();
    await area.locator('.cq-conferir').click();
  } else if (d.tipo === 'avaliar') {
    for (let i = 1; i < d.etapas.length; i++) await area.locator('.av-avancar').click();
  } else if (d.tipo === 'codigo') {
    await area.locator(`.cd-op input[value="${d.resposta}"]`).check();
    await area.locator('.cd-apontar').click();
  } else if (d.tipo === 'classificar') {
    const fs_ = area.locator('.cl-item');
    for (let i = 0; i < d.itens.length; i++) await fs_.nth(i).locator(`input[value="${d.itens[i].certa}"]`).check();
    await area.locator('.acoes .btn').click();
  }
  await esperar(250);
}

// Testes de comportamento da planilha (antes de jogar tudo): valor digitado e $ esquecido são pegos
async function conferirArmadilhas() {
  await p.goto(`${BASE}?lang=pt#/licao/${IDS[0]}`);
  await p.waitForSelector('.foco-btn');
  await p.evaluate(ids => {
    const st = JSON.parse(localStorage.getItem('squirrel-sheet:v1') || '{"v":1,"licoes":{}}');
    ids.forEach(id => { st.licoes[id] = { concluida: true }; });
    localStorage.setItem('squirrel-sheet:v1', JSON.stringify(st));
  }, IDS.slice(0, IDS.indexOf('o-cifrao')));
  await p.goto('about:blank');
  await p.goto(`${BASE}?lang=pt#/licao/o-cifrao`);
  await p.waitForSelector('.foco-btn');
  for (let g = 0; g < 10 && !(await p.locator('.ex-bancada').count()); g++) {
    const t = (await btn().textContent()).trim();
    if (t === 'Entendi' || t === 'Continuar') { await btn().click(); await esperar(60); continue; }
    const ex = EX[await p.locator('.exercicio').getAttribute('data-ex')];
    if (ex.tipo === 'escolha') { await p.locator(`.opcao[data-op="${ex.opcoes.findIndex(o => o.ok)}"]`).click(); await btn().click(); }
    else if (ex.tipo === 'numero') { await p.locator('.campo-num').fill(String(ex.valor).replace('.', ',')); await btn().click(); }
    await esperar(60);
  }
  const ex = EX[await p.locator('.exercicio').getAttribute('data-ex')];
  if (ex.previsao) {
    await p.locator(`.pv-op input[value="${ex.previsao.certa}"]`).check();
    await p.locator('.pv-conf input').nth(1).check();
    await btn().click();
    await p.waitForSelector('.bancada');
  }
  const area = p.locator('.bancada').last();
  const origem = Object.keys(ex.bancada.solucao)[0];
  const sem$ = String(pt(ex.bancada.solucao[origem])).replaceAll('$', '');
  await area.locator(`td[data-celula="${origem}"]`).click();
  await area.locator('.pl-campo').click();
  await area.locator('.pl-campo').fill(sem$);
  await area.locator('.pl-campo').press('Enter');
  await area.locator('.btn-preencher').first().click(); await esperar(150);
  await area.locator('.btn-conferir').click(); await esperar(200);
  ok((await btn().textContent()).trim() !== 'Continuar', 'o $ esquecido passou na conferência');
  // apontar inserindo endereço: com "=" no campo, clicar numa célula insere o endereço
  await area.locator(`td[data-celula="${origem}"]`).click();
  await area.locator('.pl-campo').click();
  await area.locator('.pl-campo').fill('=');
  await area.locator('td[data-celula="B4"]').dispatchEvent('pointerdown');
  ok(/B4/.test(await area.locator('.pl-campo').inputValue()), 'clicar numa célula durante a fórmula não inseriu o endereço');
  await p.evaluate(() => localStorage.removeItem('squirrel-sheet:v1'));
  await p.goto('about:blank');
}

// ---------- joga uma lição inteira ----------
async function jogar(id, { errarPrimeira = false } = {}) {
  await p.goto(`${BASE}?lang=pt#/licao/${id}`);
  await p.waitForSelector('.foco-btn');
  let errou = !errarPrimeira, viuRepetida = false, vezes = {};
  for (let g = 0; g < 120; g++) {
    if (await p.locator('.fim-licao').count()) return { viuRepetida };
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
await p.waitForSelector('.cartao-jornada');
ok(await p.locator('.voltar-cf').count() === 1, 'falta o botão "< Code Fauna" no topo');
ok(/Começar a jornada/.test(await p.locator('.cartao-jornada .btn').textContent()), 'cartão sem "Começar a jornada"');
ok(await p.locator('.abas-lista [role="tab"][data-mundo]:not([data-mundo=""])').count() === 14, 'a pasta de trabalho não tem uma aba para cada um dos 14 mundos');
ok(await p.locator('.barra-formula .bf-nome').textContent() === '01!A2', 'a caixa de nome não aponta para a primeira lição');
ok(await p.locator('.celula-ativa').count() === 1, 'a próxima lição não está como célula ativa');
await p.locator('[role="tab"]').first().focus(); await p.keyboard.press('ArrowRight'); await p.keyboard.press('ArrowRight');
ok(await p.locator('[role="tab"][aria-selected="true"]').getAttribute('data-mundo') === '02', 'as setas não trocam de aba');
await p.keyboard.press('End');
ok(await p.locator('.aviso-protegida').count() === (MUNDOS.length < 14 ? 1 : 0), MUNDOS.length < 14 ? 'a última aba deveria ser uma planilha protegida' : 'com os 14 mundos prontos, nenhuma aba deveria estar protegida');
await p.reload(); await p.waitForSelector('.cartao-jornada');
ok(await p.locator('.cel-trancada').count() >= 4, 'as lições seguintes deveriam estar travadas');
await p.goto(`${BASE}?lang=pt#/licao/${IDS[1]}`); await esperar(300);
ok(!(await p.locator('.foco').count()), 'abriu uma lição travada pelo endereço');

await conferirArmadilhas();

// 2. joga tudo
for (const [k, id] of IDS.entries()) {
  const r = await jogar(id, { errarPrimeira: k === 0 });
  if (k === 0) ok(r.viuRepetida, 'a pergunta errada não voltou no fim da lição');
  if (r.travou) break;
  process.stdout.write(`  ✓ ${id}\n`);
}
const st = await p.evaluate(() => JSON.parse(localStorage.getItem('squirrel-sheet:v1')));
const concl = IDS.filter(id => st.licoes[id]?.concluida).length;
ok(concl === IDS.length, `concluídas ${concl} de ${IDS.length}`);
ok(st.xp >= IDS.length * 20, `XP baixo: ${st.xp}`);
ok((st.previsoes || []).length > 0, 'nenhuma previsão registrada');

// 3. telas
await p.goto(`${BASE}?lang=pt#/`); await p.waitForSelector('.cartao-jornada');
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
const st2 = await p2.evaluate(() => JSON.parse(localStorage.getItem('squirrel-sheet:v1')));
ok(MUNDOS[0].licoes.every(id => st2.licoes[id]?.concluida), 'o diagnóstico não liberou o Mundo 01');
// inglês
await p.goto(`${BASE}?lang=en#/`); await p.waitForSelector('.cartao-jornada');
ok(/Worlds? 01/.test(await p.locator('.cartao-jornada').textContent()) && /Summary/.test(await p.locator('.abas-lista').textContent()), 'a versão em inglês não traduziu a pasta de trabalho');

ok(envios.length === 0, 'métricas foram enviadas em localhost');
ok(erros.length === 0, 'erros no console:\n    ' + erros.join('\n    '));
await b.close();
console.log(`\n${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);

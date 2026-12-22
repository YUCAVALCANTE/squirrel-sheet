// Squirrel.sheet: a bancada da tabela dinâmica (mundo 10). Os dados de origem ficam numa tabela; a pessoa escolhe,
// como no painel de campos do Excel, o que vai nas Linhas, nas Colunas, nos Valores, como resumir (soma, contagem,
// média), um filtro e se agrupa as datas por mês. O resumo aparece na hora. Como no Excel, a tabela dinâmica guarda
// uma cópia dos dados: quando chegam linhas novas, ela só muda depois de "Atualizar".
// def: { colunas: [rótulo], linhas: [[valor]], datas: [índices das colunas de data], numericas?: [índices],
//        meta: { linhas, colunas, valores, resumo: 'soma'|'contagem'|'media', agrupar, filtro: { campo, valor }, atualizada },
//        novas?: [[valor]] (linhas que chegam depois), formato?: 'moeda', legenda? }
// Os campos são índices das colunas, para a conferência valer nos dois idiomas.
import { tx, L, getLang } from './i18n.js';
import { h, anunciar, limpar, rico } from './ui.js';
import { som } from './audio.js';
import { lerData, partesData } from './formulas.js';

let serial = 0;
const MESES = { pt: ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'], en: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'] };

export function dinamica(def, ctx = {}) {
  const id = `dn${++serial}`;
  const lang = getLang();
  const nomes = def.colunas.map(c => tx(c));
  const datas = new Set(def.datas || []);
  const valor = v => (v && typeof v === 'object' ? tx(v) : v);
  let origem = def.linhas.map(l => l.map(valor));
  let cache = origem.map(l => [...l]); // a cópia que a tabela dinâmica usa até ser atualizada
  let chegaram = false, feita = false;
  const numericas = def.numericas || nomes.map((_, i) => i).filter(i => !datas.has(i) && origem.every(l => typeof l[i] === 'number'));
  const fmtNum = n => (def.formato === 'moeda' ? `${lang === 'pt' ? 'R$' : '$'} ` : '') + n.toLocaleString(lang === 'pt' ? 'pt-BR' : 'en-US', { minimumFractionDigits: def.formato === 'moeda' ? 2 : 0, maximumFractionDigits: 2 });
  const fmtData = s => { const n = lerData(s); if (n == null) return s; const { a, m, d } = partesData(n); return lang === 'pt' ? `${String(d).padStart(2, '0')}/${String(m).padStart(2, '0')}/${a}` : `${MESES.en[m - 1]} ${d}, ${a}`; };
  const mostrarCel = (v, i) => (typeof v === 'number' ? fmtNum(v) : datas.has(i) ? fmtData(v) : String(v ?? ''));

  // ---------- o painel de campos ----------
  const sel = (rotulo, opcoes, inicial, classe) => {
    const sid = `${id}-${classe}`;
    const s = h('select', { id: sid, class: `dn-sel ${classe}` }, opcoes.map(([v, t]) => h('option', { value: String(v) }, t)));
    s.value = String(inicial);
    s.addEventListener('change', () => { som('clique'); atualizarFiltroValores(); desenhar(); });
    return { s, el: h('p', { class: 'dn-campo' }, h('label', { for: sid }, rotulo), s) };
  };
  const todos = nomes.map((n, i) => [i, n]);
  const fLin = sel(L('Linhas', 'Rows'), [['', L('(escolha um campo)', '(choose a field)')], ...todos], '', 'dn-linhas');
  const fCol = sel(L('Colunas', 'Columns'), [['', L('(nenhuma)', '(none)')], ...todos], '', 'dn-colunas');
  const fVal = sel(L('Valores', 'Values'), [['', L('(escolha um campo)', '(choose a field)')], ...todos.filter(([i]) => numericas.includes(i))], '', 'dn-valores');
  const fRes = sel(L('Resumir por', 'Summarise by'), [['soma', L('Soma', 'Sum')], ['contagem', L('Contagem', 'Count')], ['media', L('Média', 'Average')]], 'soma', 'dn-resumo');
  const fFil = sel(L('Filtro: campo', 'Filter: field'), [['', L('(sem filtro)', '(no filter)')], ...todos.filter(([i]) => !numericas.includes(i) && !datas.has(i))], '', 'dn-filtro');
  const fFilV = sel(L('Filtro: mostrar só', 'Filter: show only'), [], '', 'dn-filtro-valor');
  const agrupar = h('input', { type: 'checkbox', id: `${id}-agr`, class: 'dn-agrupar', onchange: () => { som('clique'); desenhar(); } });
  const linhaAgrupar = h('p', { class: 'dn-campo dn-check' }, agrupar, h('label', { for: `${id}-agr` }, L('Agrupar as datas por mês', 'Group dates by month')));
  function atualizarFiltroValores() {
    const c = fFil.s.value;
    const atual = fFilV.s.value;
    limpar(fFilV.s);
    fFilV.s.disabled = c === '';
    if (c === '') { fFilV.s.append(h('option', { value: '' }, '—')); return; }
    const vals = [...new Set(cache.map(l => String(l[+c])))].sort((a, b) => a.localeCompare(b));
    fFilV.s.append(...vals.map(v => h('option', { value: v }, v)));
    if (vals.includes(atual)) fFilV.s.value = atual;
  }
  if (def.inicial) { // tabela já montada (por exemplo, para a lição de atualizar)
    if (def.inicial.linhas != null) fLin.s.value = String(def.inicial.linhas);
    if (def.inicial.colunas != null) fCol.s.value = String(def.inicial.colunas);
    if (def.inicial.valores != null) fVal.s.value = String(def.inicial.valores);
    if (def.inicial.resumo) fRes.s.value = def.inicial.resumo;
  }
  atualizarFiltroValores();
  const painel = h('fieldset', { class: 'dn-painel' }, h('legend', {}, L('Campos da tabela dinâmica', 'PivotTable fields')),
    fLin.el, fCol.el, fVal.el, fRes.el, linhaAgrupar, fFil.el, fFilV.el);

  // ---------- o cálculo ----------
  const config = () => ({
    linhas: fLin.s.value === '' ? null : +fLin.s.value, colunas: fCol.s.value === '' ? null : +fCol.s.value,
    valores: fVal.s.value === '' ? null : +fVal.s.value, resumo: fRes.s.value, agrupar: agrupar.checked,
    filtro: fFil.s.value === '' ? null : { campo: +fFil.s.value, valor: fFilV.s.value },
  });
  const chave = (v, i, cfg) => {
    if (datas.has(i) && cfg.agrupar) { const n = lerData(v); if (n != null) { const { a, m } = partesData(n); return { k: `${a}-${String(m).padStart(2, '0')}`, t: `${MESES[lang][m - 1]}/${a}` }; } }
    if (datas.has(i)) return { k: String(v), t: fmtData(v) };
    return { k: String(v), t: String(v) };
  };
  function resumir(vs, resumo) {
    if (resumo === 'contagem') return vs.length;
    const nums = vs.filter(x => typeof x === 'number');
    const s = nums.reduce((a, b) => a + b, 0);
    return resumo === 'media' ? (nums.length ? s / nums.length : null) : s;
  }
  function calcular(cfg) {
    if (cfg.linhas == null || cfg.valores == null) return null;
    let dados = cache;
    if (cfg.filtro) dados = dados.filter(l => String(l[cfg.filtro.campo]) === cfg.filtro.valor);
    const unicos = i => { const m = new Map(); dados.forEach(l => { const c = chave(l[i], i, cfg); m.set(c.k, c.t); }); return [...m].sort((a, b) => a[0].localeCompare(b[0], undefined, { numeric: true })); };
    const rl = unicos(cfg.linhas), rc = cfg.colunas == null ? [] : unicos(cfg.colunas);
    const pega = (fl, fc) => resumir(dados.filter(l => (fl == null || chave(l[cfg.linhas], cfg.linhas, cfg).k === fl) && (fc == null || chave(l[cfg.colunas], cfg.colunas, cfg).k === fc)).map(l => l[cfg.valores]), cfg.resumo);
    return { rl, rc, pega };
  }

  // ---------- o resultado ----------
  const saida = h('div', { class: 'dn-saida', 'aria-live': 'polite' });
  const status = h('p', { class: 'dn-status small', role: 'status' });
  function desenhar() {
    const cfg = config();
    linhaAgrupar.hidden = !(datas.has(cfg.linhas) || datas.has(cfg.colunas));
    const r = calcular(cfg);
    limpar(saida);
    if (!r) { saida.append(h('p', { class: 'dn-vazia' }, L('Arraste… quer dizer, escolha um campo para as Linhas e um para os Valores, e o resumo aparece aqui.', 'Drag… that is, choose a field for Rows and one for Values, and the summary appears here.'))); return; }
    const rotRes = { soma: L('Soma de', 'Sum of'), contagem: L('Contagem de', 'Count of'), media: L('Média de', 'Average of') }[cfg.resumo];
    const fmt = v => (v == null ? '' : cfg.resumo === 'contagem' ? String(v) : fmtNum(Math.round(v * 100) / 100));
    const cab = h('tr', {}, h('th', { scope: 'col' }, `${rotRes} ${nomes[cfg.valores]}`),
      ...(r.rc.length ? r.rc.map(([, t]) => h('th', { scope: 'col', class: 'num' }, t)) : []), h('th', { scope: 'col', class: 'num' }, L('Total geral', 'Grand total')));
    const corpo = r.rl.map(([k, t]) => h('tr', {}, h('th', { scope: 'row' }, t), ...r.rc.map(([kc]) => h('td', { class: 'num' }, fmt(r.pega(k, kc)))), h('td', { class: 'num total' }, fmt(r.pega(k, null)))));
    const rodape = h('tr', { class: 'dn-total' }, h('th', { scope: 'row' }, L('Total geral', 'Grand total')), ...r.rc.map(([kc]) => h('td', { class: 'num' }, fmt(r.pega(null, kc)))), h('td', { class: 'num total' }, fmt(r.pega(null, null))));
    saida.append(h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Tabela dinâmica', 'PivotTable') },
      h('table', { class: 'dn-tabela' }, h('caption', { class: 'visualmente-oculto' }, L('Tabela dinâmica', 'PivotTable')), h('thead', {}, cab), h('tbody', {}, ...corpo, rodape))));
  }

  // ---------- os dados de origem ----------
  const corpoOrigem = h('tbody');
  const resumoOrigem = h('summary', {});
  function desenharOrigem() {
    resumoOrigem.textContent = L(`Dados de origem (${origem.length} linhas)`, `Source data (${origem.length} rows)`);
    limpar(corpoOrigem).append(...origem.map((l, k) => h('tr', { class: k >= def.linhas.length ? 'dn-nova' : null }, l.map((v, i) => h('td', { class: typeof v === 'number' ? 'num' : null }, mostrarCel(v, i))))));
  }
  desenharOrigem();
  const tabOrigem = h('details', { class: 'dn-origem', open: def.abrirOrigem ? '' : null },
    resumoOrigem,
    h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Dados de origem', 'Source data') },
      h('table', { class: 'tab-dados' }, h('thead', {}, h('tr', {}, nomes.map(n => h('th', { scope: 'col' }, n)))), corpoOrigem)));

  const acoes = h('div', { class: 'acoes esq' });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  if (def.novas) {
    const btnChegar = h('button', { class: 'btn alt mini dn-chegar', type: 'button', onclick: () => {
      if (chegaram) return;
      chegaram = true; btnChegar.disabled = true;
      origem = [...origem, ...def.novas.map(l => l.map(valor))];
      desenharOrigem(); tabOrigem.open = true; som('mover');
      status.textContent = L(`Chegaram ${def.novas.length} linhas novas nos dados. A tabela dinâmica ainda mostra os números antigos.`, `${def.novas.length} new rows arrived in the data. The PivotTable still shows the old numbers.`);
    } }, L(`Registrar ${def.novas.length} vendas novas`, `Record ${def.novas.length} new sales`));
    acoes.append(btnChegar);
  }
  const btnAtualizar = h('button', { class: 'btn alt mini dn-atualizar', type: 'button', onclick: () => {
    cache = origem.map(l => [...l]); som('virar'); atualizarFiltroValores(); desenhar();
    status.textContent = L('Tabela dinâmica atualizada com os dados de origem.', 'PivotTable refreshed from the source data.');
    anunciar(status.textContent);
  } }, L('Atualizar', 'Refresh'));
  const btnConferir = h('button', { class: 'btn primario mini dn-conferir', type: 'button', onclick: conferir }, L('Conferir a tabela dinâmica', 'Check the PivotTable'));
  acoes.append(btnAtualizar, btnConferir);

  function conferir() {
    const cfg = config(), m = def.meta;
    const fb = [];
    if (cfg.linhas !== m.linhas) fb.push(L(`Nas Linhas, a pergunta pede um item por **${nomes[m.linhas]}**.`, `In Rows, the question asks for one item per **${nomes[m.linhas]}**.`));
    if ((cfg.colunas ?? null) !== (m.colunas ?? null)) fb.push(m.colunas == null ? L('Esta pergunta não precisa de nada nas Colunas.', 'This question needs nothing in Columns.') : L(`Nas Colunas vai **${nomes[m.colunas]}**, para abrir cada linha lado a lado.`, `**${nomes[m.colunas]}** goes in Columns, to split each row side by side.`));
    if (cfg.valores !== m.valores) fb.push(L(`Nos Valores, o número que interessa é **${nomes[m.valores]}**.`, `In Values, the number that matters is **${nomes[m.valores]}**.`));
    if (cfg.resumo !== m.resumo) fb.push({ soma: L('A pergunta é "quanto": resuma por **Soma**.', 'The question is "how much": summarise by **Sum**.'), contagem: L('A pergunta é "quantas vezes": resuma por **Contagem**.', 'The question is "how many times": summarise by **Count**.'), media: L('A pergunta é "em média": resuma por **Média**.', 'The question is "on average": summarise by **Average**.') }[m.resumo]);
    if (!!cfg.agrupar !== !!m.agrupar) fb.push(m.agrupar ? L('As datas precisam virar meses: marque **Agrupar as datas por mês**.', 'The dates need to become months: tick **Group dates by month**.') : L('Aqui não é para agrupar as datas.', 'Don\'t group the dates here.'));
    const fm = m.filtro ? { campo: m.filtro.campo, valor: valor(m.filtro.valor) } : null;
    if (JSON.stringify(cfg.filtro) !== JSON.stringify(fm)) fb.push(fm ? L(`Falta filtrar: **${nomes[fm.campo]}** mostrando só **${fm.valor}**.`, `It needs a filter: **${nomes[fm.campo]}** showing only **${fm.valor}**.`) : L('Esta pergunta é sobre todos os dados: tire o filtro.', 'This question is about all the data: remove the filter.'));
    if (m.atualizada && (!chegaram || cache.length !== origem.length)) fb.push(!chegaram ? L('Primeiro registre as vendas novas.', 'First record the new sales.') : L('Os dados mudaram, mas a tabela dinâmica ainda mostra a cópia antiga. Clique em **Atualizar**.', 'The data changed, but the PivotTable still shows the old copy. Click **Refresh**.'));
    if (fb.length) {
      som('erro');
      limpar(ret).append(h('p', {}, L(`Ainda não responde à pergunta (${fb.length} ${fb.length === 1 ? 'ajuste' : 'ajustes'}):`, `It doesn't answer the question yet (${fb.length} ${fb.length === 1 ? 'fix' : 'fixes'}):`)), rico(fb[0], 'p'));
      ctx.aoErro?.(`dinamica:${fb.length}`);
      return;
    }
    limpar(ret).append(h('p', { class: 'ok' }, L('A tabela dinâmica responde à pergunta.', 'The PivotTable answers the question.')));
    if (!feita) { feita = true; ctx.aoMeta?.(); }
  }

  desenhar();
  const el = h('div', { class: 'bancada-dinamica' },
    def.legenda ? h('p', { class: 'pl-legenda' }, tx(def.legenda)) : null,
    tabOrigem, h('div', { class: 'dn-grade' }, painel, h('div', { class: 'dn-resultado' }, saida, status)), acoes, ret);
  return { el, pronta: () => feita };
}

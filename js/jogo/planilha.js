// Squirrel.sheet: a planilha das bancadas. Uma grade pequena e de verdade, com barra de fórmulas, caixa de nome,
// copiar para baixo (alça de preenchimento), "Mostrar fórmulas" e conferência que testa a fórmula com outros dados.
// Modos: 'editar' (escrever fórmulas nas células liberadas), 'apontar' (escolher uma célula) e 'ver' (só olhar).
// Teclado: setas andam pela grade, Enter ou F2 editam, digitar já começa a editar, Delete apaga, Esc cancela.
// Enquanto você escreve uma fórmula, clicar numa célula insere o endereço dela (como no Excel e no Google Planilhas).
import { tx, L, getLang } from './i18n.js';
import { h, anunciar, limpar, rico } from './ui.js';
import { som } from './audio.js';
import * as F from './formulas.js';

let serial = 0;
const expandir = lista => [].concat(lista || []).flatMap(x => (x.includes(':') ? F.celulasDoIntervalo(x) : [x]));
const igual = (a, b) => {
  if (F.ehErro(a) || F.ehErro(b)) return F.ehErro(a) && F.ehErro(b) && a.erro === b.erro;
  if (typeof a === 'number' && typeof b === 'number') return Math.abs(a - b) < 1e-6 * Math.max(1, Math.abs(b));
  if ((a === '' || a == null) && (b === '' || b == null)) return true;
  return typeof a === typeof b && String(a).toLowerCase() === String(b).toLowerCase();
};

function formatar(v, fmt, lang) {
  if (typeof v !== 'number' || !fmt) return F.mostrar(v, lang);
  if (fmt === 'data') return F.mostrarData(v, lang);
  if (fmt === 'int') return n(v, 0);
  const n = (x, d) => x.toLocaleString(lang === 'pt' ? 'pt-BR' : 'en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
  if (fmt === 'moeda') return `${lang === 'pt' ? 'R$' : '$'} ${n(v, 2)}`;
  if (fmt === 'pct') return `${n(v * 100, Number.isInteger(Math.round(v * 1000) / 10) ? 0 : 1)}%`;
  if (fmt === 'dec2') return n(v, 2);
  return F.mostrar(v, lang);
}

// A solução guarda só as fórmulas digitadas; as células de "copiar para baixo" saem da origem, como na tela.
export function solucaoExpandida(def, cols = def.cols || 4, linhas = def.linhas || 6) {
  const sol = Object.fromEntries(Object.entries(def.solucao || {}).map(([k, v]) => [k, v && typeof v === 'object' ? tx(v) : v]));
  for (const faixa of [].concat(def.preencher || [])) {
    const ids = F.celulasDoIntervalo(faixa), o = F.endereco(ids[0]);
    if (sol[ids[0]] == null) continue;
    for (const k of ids.slice(1)) if (sol[k] == null) { const e = F.endereco(k); sol[k] = F.deslocar(sol[ids[0]], e.l - o.l, e.c - o.c, { cols, linhas }); }
  }
  return sol;
}

export function planilha(def, ctx = {}) {
  const id = `pl${++serial}`;
  const modo = def.modo || 'editar';
  const lang = getLang();
  const cols = def.cols || 4, linhas = def.linhas || 6;
  // células de texto podem vir em dois idiomas ({pt, en}): a planilha mostra no idioma de quem joga
  const inicial = Object.fromEntries(Object.entries(def.celulas || {}).map(([k, v]) => [k, v && typeof v === 'object' ? tx(v) : v]));
  let celulas = { ...inicial };
  const editaveis = new Set(modo === 'editar' ? expandir(def.editaveis) : []);
  const alvos = expandir(def.alvos || def.editaveis);
  const destaque = new Set(expandir(def.destaque));
  let sel = def.inicio || (modo === 'editar' && editaveis.size ? [...editaveis][0] : 'A1');
  let feita = modo === 'ver';
  let mostrarFormulas = false;
  let editando = false; // a barra de fórmulas está com o foco (cliques na grade inserem endereço)

  // ---------- peças ----------
  const caixaNome = h('output', { class: 'pl-nome', 'aria-label': L('Célula selecionada', 'Selected cell') });
  const campoId = `${id}-f`;
  const campo = h('input', { id: campoId, class: 'pl-campo', type: 'text', autocomplete: 'off', autocapitalize: 'off', spellcheck: 'false', 'aria-describedby': `${id}-dica` });
  const btnOk = h('button', { class: 'btn mini pl-ok', type: 'button', 'aria-label': L('Confirmar o conteúdo da célula', 'Confirm the cell content') }, '✓');
  const barra = h('div', { class: 'pl-barra' }, caixaNome,
    h('label', { class: 'pl-fx', for: campoId }, h('span', { 'aria-hidden': 'true' }, 'fx'), h('span', { class: 'visualmente-oculto' }, L('Conteúdo da célula', 'Cell content'))),
    campo, modo === 'editar' ? btnOk : null);
  const dica = h('p', { class: 'pl-dica small', id: `${id}-dica` });
  const tabela = h('table', { class: 'pl-grade', role: 'grid', 'aria-label': tx(def.legenda) || L('Planilha', 'Spreadsheet'), 'aria-describedby': `${id}-dica` });
  const tds = {};
  const ret = h('div', { class: 'retorno-area pl-ret', 'aria-live': 'polite' });

  // cabeçalho com as letras das colunas
  const cab = h('tr', { role: 'row' }, h('th', { class: 'pl-canto', role: 'columnheader' }, h('span', { class: 'visualmente-oculto' }, L('Linha', 'Row'))),
    Array.from({ length: cols }, (_, c) => h('th', { role: 'columnheader', scope: 'col', class: 'pl-col' }, F.letra(c))));
  const corpo = [];
  for (let l = 0; l < linhas; l++) {
    const tr = h('tr', { role: 'row' }, h('th', { role: 'rowheader', scope: 'row', class: 'pl-lin' }, String(l + 1)));
    for (let c = 0; c < cols; c++) {
      const nome = F.nomeCelula(c, l);
      const td = h('td', { role: 'gridcell', tabindex: '-1', 'data-celula': nome, class: `pl-cel${editaveis.has(nome) ? ' editavel' : ''}${destaque.has(nome) ? ' destaque' : ''}` });
      td.addEventListener('pointerdown', e => {
        if (editando && campo.value.trim().startsWith('=') && modo === 'editar') {
          e.preventDefault(); // mantém o foco na barra e insere o endereço, como no Excel
          inserir(nome); td.classList.add('apontada'); setTimeout(() => td.classList.remove('apontada'), 500);
          return;
        }
      });
      td.addEventListener('click', () => { if (!(editando && campo.value.trim().startsWith('='))) { selecionar(nome); td.focus(); } });
      td.addEventListener('dblclick', () => { if (editaveis.has(nome)) editar(); });
      tds[nome] = td;
      tr.append(td);
    }
    corpo.push(tr);
  }
  tabela.append(h('thead', {}, cab), h('tbody', {}, corpo));
  const moldura = h('div', { class: 'pl-moldura', role: 'region', tabindex: '-1', 'aria-label': L('Área da planilha (role para os lados se precisar)', 'Spreadsheet area (scroll sideways if needed)') }, tabela);

  // fichas para inserir no celular (e para quem não acha o $ no teclado)
  const chips = modo === 'editar' && def.chips !== false
    ? h('div', { class: 'pl-chips', role: 'group', 'aria-label': L('Inserir na fórmula', 'Insert into the formula') },
      [...new Set(['=', ...(def.chips || []).map(c => F.traduzir('=' + c, lang).slice(1)), '+', '-', '*', '/', '(', ')', lang === 'pt' ? ';' : ',', '$'])].map(c =>
        h('button', { class: 'pl-chip', type: 'button', onmousedown: e => e.preventDefault(), onclick: () => { inserir(c); campo.focus(); } }, c)))
    : null;

  // ---------- desenhar ----------
  function valores(cels = celulas) { return F.calcular(cels, { cols, linhas, lang }); }
  function desenhar() {
    const v = valores();
    for (const [nome, td] of Object.entries(tds)) {
      const bruto = celulas[nome];
      const ehF = typeof bruto === 'string' && bruto.trim().startsWith('=');
      const col = nome.replace(/\d+/, '');
      const txt = mostrarFormulas && ehF ? F.traduzir(bruto, lang) : formatar(v[nome], def.formatos?.[nome] || def.formatos?.[col], lang);
      td.textContent = txt;
      td.classList.toggle('vazia', !txt);
      td.classList.toggle('num', typeof v[nome] === 'number' && !(mostrarFormulas && ehF));
      td.classList.toggle('erro', F.ehErro(v[nome]) && !(mostrarFormulas && ehF));
      td.classList.toggle('texto-cel', typeof v[nome] === 'string' && !(mostrarFormulas && ehF));
      td.classList.toggle('formula', ehF);
      td.classList.toggle('logico', typeof v[nome] === 'boolean');
      td.classList.toggle('despejada', !!v.__despejo[nome] && bruto == null);
      td.classList.toggle('ancora', Object.values(v.__despejo).includes(nome));
      if (!txt && editaveis.has(nome)) td.append(h('span', { class: 'pl-vazio', 'aria-hidden': 'true' }, '?'), h('span', { class: 'visualmente-oculto' }, L('vazia, editável', 'empty, editable')));
    }
    mostrarSel();
  }
  function mostrarSel() {
    for (const [nome, td] of Object.entries(tds)) {
      const s = nome === sel;
      td.classList.toggle('sel', s);
      td.setAttribute('aria-selected', String(s));
      td.tabIndex = s ? 0 : -1;
    }
    caixaNome.textContent = sel;
    const bruto = celulas[sel];
    const origem = bruto == null ? valores().__despejo[sel] : null; // célula preenchida pelo despejo de outra fórmula
    campo.value = origem ? F.traduzir(celulas[origem], lang) : bruto == null ? '' : typeof bruto === 'string' && bruto.trim().startsWith('=') ? F.traduzir(bruto, lang) : F.mostrar(F.lerLiteral(bruto), lang);
    campo.classList.toggle('pl-fantasma', !!origem);
    const pode = editaveis.has(sel);
    campo.readOnly = !pode;
    campo.setAttribute('aria-label', pode ? L(`Fórmula da célula ${sel}`, `Formula for cell ${sel}`) : L(`Conteúdo da célula ${sel} (só leitura)`, `Content of cell ${sel} (read only)`));
    if (rastro) marcarPrecedentes();
    dica.textContent = origem ? L(`${sel} recebeu o resultado despejado pela fórmula de ${origem}. Para mudar, edite ${origem}.`, `${sel} holds a result spilled by the formula in ${origem}. To change it, edit ${origem}.`)
      : modo === 'apontar' ? L('Use as setas ou clique para escolher a célula.', 'Use the arrow keys or click to choose the cell.')
      : modo === 'ver' ? L('Clique numa célula (ou use as setas) para ver o que tem dentro na barra fx.', 'Click a cell (or use the arrow keys) to see what\'s inside it in the fx bar.')
        : pode ? L(`${sel} é editável: digite e aperte Enter. Escrevendo uma fórmula, clique numa célula para inserir o endereço.`, `${sel} is editable: type and press Enter. While writing a formula, click a cell to insert its address.`)
          : L(`${sel} é só de leitura. As células com “?” e borda tracejada são as suas.`, `${sel} is read only. Cells with “?” and a dashed border are yours.`);
  }
  function selecionar(nome) { sel = nome; mostrarSel(); rolarAte(nome); }
  // planilha mais larga que a tela: rola na horizontal até a célula selecionada ficar visível (sem mexer na página)
  function rolarAte(nome) {
    const td = tds[nome];
    if (!td || !moldura.isConnected) return;
    const m = moldura.getBoundingClientRect(), r = td.getBoundingClientRect(), cab = tabela.querySelector('.pl-canto')?.getBoundingClientRect().width || 0;
    if (r.right > m.right) moldura.scrollLeft += r.right - m.right + 8;
    else if (r.left < m.left + cab) moldura.scrollLeft -= m.left + cab - r.left + 8;
  }

  // ---------- editar ----------
  function editar(inicio) {
    if (!editaveis.has(sel)) { som('erro'); anunciar(L(`${sel} é só de leitura.`, `${sel} is read only.`)); return; }
    if (inicio != null) campo.value = inicio;
    campo.focus();
    const n = campo.value.length; campo.setSelectionRange(n, n);
  }
  function inserir(txt) {
    if (!editaveis.has(sel)) return;
    const a = campo.selectionStart ?? campo.value.length, b = campo.selectionEnd ?? campo.value.length;
    campo.value = campo.value.slice(0, a) + txt + campo.value.slice(b);
    const p = a + txt.length; campo.setSelectionRange(p, p);
    editando = true;
  }
  function confirmar(mover = true) {
    if (!editaveis.has(sel)) return true;
    const digitado = campo.value;
    let novo;
    try { novo = F.normalizar(digitado, lang); }
    catch (e) {
      som('erro');
      limpar(ret).append(h('p', { class: 'nao-txt' }, F.explicarSintaxe(e, L)));
      campo.setAttribute('aria-invalid', 'true');
      return false;
    }
    campo.removeAttribute('aria-invalid');
    const antes = celulas[sel];
    if (novo === '') delete celulas[sel]; else celulas[sel] = novo;
    if (antes !== celulas[sel]) { som('clique'); limparMarcas(); }
    desenhar();
    const v = valores()[sel];
    if (novo !== '') anunciar(L(`${sel}: ${F.mostrar(v, lang)}`, `${sel}: ${F.mostrar(v, lang)}`));
    if (mover) {
      const e = F.endereco(sel);
      const abaixo = F.nomeCelula(e.c, Math.min(linhas - 1, e.l + 1));
      selecionar(abaixo);
      tds[sel].focus();
    }
    return true;
  }
  function limparMarcas() { Object.values(tds).forEach(td => td.classList.remove('certo', 'errado')); }

  campo.addEventListener('focus', () => { editando = !campo.readOnly; });
  campo.addEventListener('blur', () => { editando = false; });
  campo.addEventListener('keydown', e => {
    if (campo.readOnly) { if (e.key === 'Escape' || e.key === 'Enter') { e.preventDefault(); tds[sel].focus(); } return; }
    if (e.key === 'Enter') { e.preventDefault(); e.stopPropagation(); confirmar(true); }
    else if (e.key === 'Escape') { e.preventDefault(); mostrarSel(); tds[sel].focus(); }
  });
  campo.addEventListener('change', () => { if (!campo.readOnly) confirmar(false); });
  btnOk.addEventListener('click', () => confirmar(true));

  tabela.addEventListener('keydown', e => {
    const p = F.endereco(sel);
    const ir = (dc, dl) => { e.preventDefault(); const c = Math.max(0, Math.min(cols - 1, p.c + dc)), l = Math.max(0, Math.min(linhas - 1, p.l + dl)); selecionar(F.nomeCelula(c, l)); tds[sel].focus(); };
    if (e.key === 'ArrowRight') return ir(1, 0);
    if (e.key === 'ArrowLeft') return ir(-1, 0);
    if (e.key === 'ArrowDown') return ir(0, 1);
    if (e.key === 'ArrowUp') return ir(0, -1);
    if (e.key === 'Home') return ir(-cols, 0);
    if (e.key === 'End') return ir(cols, 0);
    if (modo === 'apontar' && (e.key === 'Enter' || e.key === ' ')) { e.preventDefault(); escolherApontada(); return; }
    if (modo !== 'editar') return;
    if (e.key === 'Enter' || e.key === 'F2') { e.preventDefault(); e.stopPropagation(); editar(); return; }
    if ((e.key === 'Delete' || e.key === 'Backspace') && editaveis.has(sel)) { e.preventDefault(); delete celulas[sel]; limparMarcas(); desenhar(); anunciar(L(`${sel} apagada.`, `${sel} cleared.`)); return; }
    if (e.key.length === 1 && !e.ctrlKey && !e.metaKey && !e.altKey && editaveis.has(sel)) { e.preventDefault(); editar(e.key); }
  });

  // ---------- ações ----------
  const acoes = h('div', { class: 'acoes esq pl-acoes' });
  const btnFormulas = h('button', { class: 'btn alt mini', type: 'button', 'aria-pressed': 'false', onclick: () => {
    mostrarFormulas = !mostrarFormulas; btnFormulas.setAttribute('aria-pressed', String(mostrarFormulas)); som('clique'); desenhar();
  } }, L('Mostrar fórmulas', 'Show formulas'));
  const preenchimentos = modo === 'editar' ? [].concat(def.preencher || []) : [];
  for (const faixa of preenchimentos) {
    const ids = F.celulasDoIntervalo(faixa);
    const origem = ids[0];
    const destino = faixa.split(':')[1];
    const mesmaColuna = faixa.match(/^[A-Z]+/)[0] === destino.match(/^[A-Z]+/)[0];
    const btn = h('button', { class: 'btn alt mini btn-preencher', type: 'button', 'data-faixa': faixa, onclick: () => {
      const f = celulas[origem];
      if (f == null || f === '') { som('erro'); limpar(ret).append(h('p', {}, L(`Escreva primeiro a fórmula em ${origem}; depois copie.`, `First write the formula in ${origem}; then copy it.`))); return; }
      const o = F.endereco(origem);
      for (const k of ids.slice(1)) { const e = F.endereco(k); celulas[k] = F.deslocar(f, e.l - o.l, e.c - o.c, { cols, linhas }); }
      limparMarcas(); desenhar(); som('mover');
      ids.slice(1).forEach((k, i) => { tds[k].classList.remove('copiada'); void tds[k].offsetWidth; tds[k].style.setProperty('--atraso', `${i * 60}ms`); tds[k].classList.add('copiada'); });
      anunciar(L(`Fórmula de ${origem} copiada até ${destino}.`, `Formula from ${origem} copied through ${destino}.`));
    } }, mesmaColuna ? L(`Copiar ${origem} para baixo, até ${destino}`, `Copy ${origem} down to ${destino}`) : L(`Copiar ${origem} até ${destino}`, `Copy ${origem} through ${destino}`));
    acoes.append(btn);
  }
  acoes.append(btnFormulas);
  // Rastrear precedentes (auditoria): acende as células que a fórmula selecionada usa
  let rastro = false;
  function marcarPrecedentes() {
    Object.values(tds).forEach(td => td.classList.remove('precedente'));
    if (!rastro) return;
    const info = F.inspecionar(celulas[sel]);
    const usados = info.refs.flatMap(r => F.celulasDoIntervalo(r.replace(/\$/g, ''))).filter(k => tds[k]);
    usados.forEach(k => tds[k].classList.add('precedente'));
    anunciar(usados.length ? L(`${sel} usa: ${info.refs.join(', ')}.`, `${sel} uses: ${info.refs.join(', ')}.`) : L(`${sel} não usa nenhuma célula.`, `${sel} doesn't use any cell.`));
  }
  if (def.rastrear) {
    const btnRastro = h('button', { class: 'btn alt mini btn-rastrear', type: 'button', 'aria-pressed': 'false', onclick: () => {
      rastro = !rastro; btnRastro.setAttribute('aria-pressed', String(rastro)); som('clique'); marcarPrecedentes();
    } }, L('Rastrear precedentes', 'Trace precedents'));
    acoes.append(btnRastro);
  }
  if (modo === 'editar') {
    acoes.append(h('button', { class: 'btn alt mini', type: 'button', onclick: () => { celulas = { ...inicial }; limparMarcas(); limpar(ret); desenhar(); som('virar'); anunciar(L('Planilha de volta ao começo.', 'Spreadsheet back to the start.')); } }, L('Recomeçar', 'Start over')),
      h('button', { class: 'btn primario mini btn-conferir', type: 'button', onclick: conferir }, L('Conferir a planilha', 'Check the spreadsheet')));
  }
  if (modo === 'apontar') acoes.append(h('button', { class: 'btn primario mini btn-apontar', type: 'button', onclick: escolherApontada }, L('É esta célula', 'This is the cell')));

  // ---------- conferir ----------
  const solucaoCompleta = base => ({ ...base, ...solucaoExpandida(def, cols, linhas) });
  function conferir() {
    if (editando) confirmar(false);
    limparMarcas();
    const faltam = alvos.filter(k => celulas[k] == null || celulas[k] === '');
    if (faltam.length) { som('erro'); limpar(ret).append(h('p', {}, L(`Ainda faltam: ${faltam.join(', ')}.`, `Still missing: ${faltam.join(', ')}.`))); ctx.aoErro?.('faltam'); return; }
    const vu = valores(), vs = valores(solucaoCompleta(inicial));
    const errados = alvos.filter(k => !igual(vu[k], vs[k]));
    const exige = def.exige || {};
    const msgs = [];
    if (errados.length) {
      errados.forEach(k => tds[k].classList.add('errado'));
      alvos.filter(k => !errados.includes(k)).forEach(k => tds[k].classList.add('certo'));
      const k = errados[0];
      const bruto = celulas[k], info = F.inspecionar(bruto), v = vu[k];
      const custom = (def.erros || []).find(x => (!x.celula || x.celula === k) && ((x.valor !== undefined && igual(v, x.valor)) || (x.formula && typeof bruto === 'string' && bruto.replace(/\s/g, '').toUpperCase() === tx(x.formula).replace(/\s/g, '').toUpperCase())));
      if (custom) msgs.push(tx(custom.fb));
      else if (F.ehErro(v)) msgs.push(explicarErro(v, k));
      else if (exige.formula !== false && !info.formula) msgs.push(L(`Em ${k} você digitou o valor pronto. Escreva uma fórmula, começando com =, para a planilha fazer a conta.`, `In ${k} you typed the finished value. Write a formula, starting with =, so the spreadsheet does the maths.`));
      else if (preenchimentos.some(fx => { const ids = F.celulasDoIntervalo(fx); return errados.every(x => ids.includes(x) && x !== ids[0]); })) msgs.push(L(`A primeira fórmula está certa, mas as copiadas não: ao copiar, as referências andaram junto. Alguma delas precisava ficar presa com $?`, `The first formula is right, but the copies are not: when copied, the references moved along. Did one of them need to be locked with $?`));
      else msgs.push(L(`${k} mostra ${F.mostrar(v, lang) || L('nada', 'nothing')}, mas o resultado esperado é outro. Confira quais células a fórmula usa.`, `${k} shows ${F.mostrar(v, lang) || 'nothing'}, but a different result is expected. Check which cells the formula uses.`));
      if (errados.length > 1) msgs.push(L(`Células para rever: ${errados.join(', ')}.`, `Cells to revisit: ${errados.join(', ')}.`));
      return falhou(msgs, `valor:${k}`);
    }
    // exigências de forma
    for (const k of alvos) {
      const info = F.inspecionar(celulas[k]);
      if (exige.formula !== false && !info.formula) { tds[k].classList.add('errado'); return falhou([L(`${k} mostra o número certo, mas foi digitado à mão. Se os dados mudarem, ele não muda. Troque por uma fórmula com =.`, `${k} shows the right number, but it was typed by hand. If the data changes, it won't. Replace it with a formula starting with =.`)], `digitado:${k}`); }
      const fn = typeof exige.funcao === 'string' ? exige.funcao : exige.funcao?.[k];
      if (fn && !info.funcoes.includes(fn)) { tds[k].classList.add('errado'); return falhou([L(`${k} dá o resultado certo, mas esta missão pede a função ${F.nomeFuncao(fn, 'pt')}. Ela deixa a fórmula mais curta e segura.`, `${k} gives the right result, but this mission asks for the ${fn} function. It makes the formula shorter and safer.`)], `funcao:${k}`); }
      const permitidos = def.numerosOk || [];
      if (exige.semNumeros && info.numeros.some(n => !permitidos.includes(n))) { tds[k].classList.add('errado'); return falhou([L(`${k} tem um número digitado dentro da fórmula (${info.numeros.map(n => F.fmtNumero(n, lang)).join(', ')}). Aponte para a célula onde o dado está: se ele mudar, a conta acompanha.`, `${k} has a number typed inside the formula (${info.numeros.map(n => F.fmtNumero(n, lang)).join(', ')}). Point to the cell where the data lives: if it changes, the maths follows.`)], `numero:${k}`); }
    }
    // a prova dos dados novos: a fórmula continua certa se as entradas mudarem?
    for (const varia of def.variacoes || []) {
      const u = valores({ ...celulas, ...varia }), s = valores({ ...inicial, ...varia, ...solucaoExpandida(def, cols, linhas) });
      const k = [...alvos, ...expandir(def.confere)].find(x => !igual(u[x], s[x]));
      if (k) {
        tds[k].classList.add('errado');
        const mud = Object.entries(varia).map(([c, x]) => `${c} = ${F.mostrar(F.lerLiteral(x), lang)}`).join(', ');
        return falhou([L(`Com os dados de hoje está certo. Mas, se ${mud}, ${k} mostraria ${F.mostrar(u[k], lang)} em vez de ${F.mostrar(s[k], lang)}.`, `With today's data it's right. But if ${mud}, ${k} would show ${F.mostrar(u[k], lang)} instead of ${F.mostrar(s[k], lang)}.`),
          L('Tem número digitado dentro da fórmula, ou faltou um $ para prender uma referência?', 'Is there a number typed inside the formula, or a missing $ to lock a reference?')], `variacao:${k}`);
      }
    }
    // células conferidas só pelo valor (por exemplo, as que recebem o despejo de uma matriz dinâmica)
    const extra = expandir(def.confere).find(k => !igual(vu[k], vs[k]));
    if (extra) { tds[extra].classList.add('errado'); return falhou([L(`${extra} deveria mostrar ${F.mostrar(vs[extra], lang) || L('nada', 'nothing')}, mas mostra ${F.mostrar(vu[extra], lang) || L('nada', 'nothing')}.`, `${extra} should show ${F.mostrar(vs[extra], lang) || 'nothing'}, but it shows ${F.mostrar(vu[extra], lang) || 'nothing'}.`)], `confere:${extra}`); }
    alvos.forEach(k => tds[k].classList.add('certo'));
    limpar(ret).append(h('p', { class: 'ok' }, (def.variacoes || []).length
      ? L('Tudo certo, e testei com outros dados: as fórmulas acompanham.', 'All correct, and I tested it with other data: the formulas keep up.')
      : L('Tudo certo!', 'All correct!')));
    if (!feita) { feita = true; ctx.aoMeta?.(); }
  }
  function falhou(msgs, detalhe) {
    som('erro');
    limpar(ret).append(...msgs.map(m => rico(m, 'p')));
    ctx.aoErro?.(detalhe);
  }
  function explicarErro(v, k) {
    const e = v.erro;
    if (e === 'div0') return L(`${k} mostra #DIV/0!: a fórmula está dividindo por zero (ou por uma célula vazia).`, `${k} shows #DIV/0!: the formula is dividing by zero (or by an empty cell).`);
    if (e === 'nome') return L(`${k} mostra ${F.ERROS.nome.pt}: a planilha não reconheceu um nome. Confira a grafia da função (por exemplo, SOMA) e se o texto está entre aspas.`, `${k} shows #NAME?: the spreadsheet didn't recognise a name. Check the function's spelling (for example, SUM) and that text is in quotes.`);
    if (e === 'valor') return L(`${k} mostra ${F.ERROS.valor.pt}: a conta misturou texto com número.`, `${k} shows #VALUE!: the maths mixed text with a number.`);
    if (e === 'na') return L(`${k} mostra #N/D: a busca não encontrou o valor procurado. Confira a grafia e se está procurando na coluna certa.`, `${k} shows #N/A: the lookup didn't find the value. Check the spelling and that you're searching the right column.`);
    if (e === 'despejar') return L(`${k} mostra #DESPEJAR!: o resultado tem várias células, mas alguma delas no caminho já está ocupada. Libere o espaço abaixo ou ao lado.`, `${k} shows #SPILL!: the result needs several cells, but one in the way is already taken. Clear the space below or beside it.`);
    if (e === 'calc') return L(`${k} mostra #CALC!: o filtro não encontrou nenhuma linha. Dá para dizer o que mostrar quando vier vazio, no último argumento.`, `${k} shows #CALC!: the filter found no rows. You can say what to show when it's empty, in the last argument.`);
    if (e === 'ref') return L(`${k} mostra #REF!: a fórmula aponta para uma célula que não existe ou para ela mesma.`, `${k} shows #REF!: the formula points to a cell that doesn't exist, or to itself.`);
    return L(`${k} mostra um erro.`, `${k} shows an error.`);
  }

  function escolherApontada() {
    if (feita) return;
    if (sel === def.resposta) {
      tds[sel].classList.add('certo'); feita = true;
      limpar(ret).append(h('p', { class: 'ok' }, tx(def.fbCerto) || L(`Isso: ${sel}.`, `That's it: ${sel}.`)));
      ctx.aoMeta?.();
    } else {
      som('erro');
      limparMarcas(); tds[sel].classList.add('errado');
      const e = F.endereco(sel);
      const fb = def.fbApontar?.[sel] ? tx(def.fbApontar[sel]) : L(`Essa é a ${sel}: coluna ${F.letra(e.c)}, linha ${e.l + 1}.`, `That's ${sel}: column ${F.letra(e.c)}, row ${e.l + 1}.`);
      limpar(ret).append(rico(fb, 'p'));
      ctx.aoErro?.(`apontar:${sel}`);
    }
  }

  desenhar();
  requestAnimationFrame(() => requestAnimationFrame(() => rolarAte(sel)));
  const el = h('div', { class: `bancada-planilha pl-${modo}${cols >= 8 ? ' pl-larga' : ''}` },
    def.legenda ? h('p', { class: 'pl-legenda' }, tx(def.legenda)) : null,
    barra, chips, moldura, dica, acoes, ret);
  return { el, pronta: () => feita, _celulas: () => celulas };
}

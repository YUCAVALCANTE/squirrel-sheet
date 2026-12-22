// Squirrel.sheet: a bancada de consulta (mundo 12), no jeito do Power Query. O arquivo bruto chega; a pessoa vai
// acrescentando passos (usar a 1ª linha como cabeçalho, separar coluna, mudar o tipo, mesclar...) e a prévia se refaz a
// cada passo. Os passos ficam numa lista, como em "Etapas aplicadas": dá para tirar um e ver o efeito. Quando chega o
// arquivo do mês seguinte, basta Atualizar: os mesmos passos rodam de novo nos dados novos.
// def: { linhas: [[valor]] (o arquivo bruto; a 1ª linha pode ser o cabeçalho), colunas?: [rótulo] (se o arquivo já tem
//        cabeçalho reconhecido), passos: [{ id, rotulo, acao: {op, ...}, fb?, fbOrdem? }], meta: [ids, na ordem certa],
//        inicial?: [ids] (passos já aplicados), novos?: [[valor]] (o arquivo do mês seguinte), legenda? }
// As colunas são chamadas pelo nome em português (k), para os passos valerem nos dois idiomas.
import { tx, L, getLang } from './i18n.js';
import { h, anunciar, limpar, rico } from './ui.js';
import { som } from './audio.js';

let serial = 0;
const ERRO = { erro: true };
const chave = v => (v && typeof v === 'object' && !v.erro ? (v.pt ?? '') : String(v ?? ''));

function lerNumero(v, local) {
  if (typeof v === 'number') return v;
  const s = String(v ?? '').trim();
  if (s === '') return null;
  const limpo = local === 'en' ? s.replace(/,/g, '') : s.replace(/\./g, '').replace(',', '.');
  return /^-?\d+(\.\d+)?$/.test(limpo) ? Number(limpo) : ERRO;
}

// aplica um passo ao estado { cols: [{k, rot}], rows: [[v]], tipos: {k: tipo} }
function aplicar(est, acao) {
  const idx = k => est.cols.findIndex(c => c.k === k);
  const cols = est.cols.map(c => ({ ...c })), tipos = { ...est.tipos };
  let rows = est.rows.map(r => [...r]);
  switch (acao.op) {
    case 'cabecalho': {
      const [cab, ...resto] = rows;
      return { cols: cab.map(v => ({ k: chave(v), rot: v })), rows: resto, tipos: {} };
    }
    case 'remover_vazias':
      return { cols, rows: rows.filter(r => r.some(v => String(chave(v)).trim() !== '')), tipos };
    case 'arrumar': {
      const i = idx(acao.col); if (i < 0) return est;
      const apara = t => String(t).trim().replace(/\s+/g, ' ');
      rows.forEach(r => { if (typeof r[i] === 'string') r[i] = apara(r[i]); else if (r[i] && typeof r[i] === 'object' && 'pt' in r[i]) r[i] = { pt: apara(r[i].pt), en: apara(r[i].en ?? r[i].pt) }; });
      return { cols, rows, tipos };
    }
    case 'dividir': {
      const i = idx(acao.col); if (i < 0) return est;
      const novas = acao.nomes.map(n => ({ k: chave(n), rot: n }));
      cols.splice(i, 1, ...novas);
      // um texto {pt, en} é separado nos dois idiomas; espaços sobrando ficam (é o passo Aparar que tira)
      const parte = (v, j) => { if (v && typeof v === 'object') return { pt: String(v.pt ?? '').split(acao.sep)[j] ?? '', en: String(v.en ?? v.pt ?? '').split(acao.sep)[j] ?? '' }; return String(v ?? '').split(acao.sep)[j] ?? ''; };
      rows = rows.map(r => { const out = [...r]; out.splice(i, 1, ...novas.map((_, j) => parte(r[i], j))); return out; });
      return { cols, rows, tipos };
    }
    case 'tipo': {
      const i = idx(acao.col); if (i < 0) return est;
      rows.forEach(r => { r[i] = acao.tipo === 'numero' ? lerNumero(r[i], acao.local || 'pt') : r[i]; });
      tipos[acao.col] = acao.tipo;
      return { cols, rows, tipos };
    }
    case 'remover_coluna': {
      const i = idx(acao.col); if (i < 0) return est;
      cols.splice(i, 1); rows.forEach(r => r.splice(i, 1));
      return { cols, rows, tipos };
    }
    case 'remover_linhas': {
      const i = idx(acao.col); if (i < 0) return est;
      return { cols, rows: rows.filter(r => chave(r[i]) !== chave(acao.valor)), tipos };
    }
    case 'duplicatas': {
      const vistos = new Set();
      return { cols, rows: rows.filter(r => { const c = JSON.stringify(r.map(chave)); if (vistos.has(c)) return false; vistos.add(c); return true; }), tipos };
    }
    case 'acrescentar':
      return { cols, rows: [...rows, ...acao.linhas.map(r => [...r])], tipos };
    case 'mesclar': {
      const i = idx(acao.col); if (i < 0) return est;
      const mapa = new Map(acao.tabela.map(([k, v]) => [chave(k), v]));
      cols.push({ k: chave(acao.nome), rot: acao.nome });
      rows.forEach(r => r.push(mapa.has(chave(r[i])) ? mapa.get(chave(r[i])) : null));
      if (acao.tipo) tipos[chave(acao.nome)] = acao.tipo;
      return { cols, rows, tipos };
    }
    default: return est;
  }
}

export function consulta(def, ctx = {}) {
  const id = `cq${++serial}`;
  const lang = getLang();
  const porId = new Map(def.passos.map(p => [p.id, p]));
  let bruto = def.linhas;
  let aplicados = [...(def.inicial || [])];
  let chegou = false, atualizada = !def.novos, feita = false;
  const base = () => ({ cols: def.colunas ? def.colunas.map(c => ({ k: chave(c), rot: c })) : bruto[0].map((_, j) => ({ k: `Coluna${j + 1}`, rot: { pt: `Coluna${j + 1}`, en: `Column${j + 1}` } })), rows: bruto.map(r => [...r]), tipos: {} });
  let ultimoBruto = bruto;
  const rodar = () => aplicados.reduce((e, pid) => aplicar(e, porId.get(pid).acao), { ...base(), rows: ultimoBruto.map(r => [...r]) });

  const fmt = v => {
    if (v === null) return 'null';
    if (v && v.erro) return 'Error';
    if (typeof v === 'number') return v.toLocaleString(lang === 'pt' ? 'pt-BR' : 'en-US', { maximumFractionDigits: 2 });
    // espaços sobrando aparecem como ␣, para dar para ver o que o passo Aparar vai tirar
    return String(tx(v)).replace(/^ +| +$| {2,}/g, m => '␣'.repeat(m.length));
  };
  const icone = tp => (tp === 'numero' ? '1.2' : tp === 'data' ? '📅' : 'ABC');

  const lista = h('ol', { class: 'cq-passos' });
  const previa = h('div', { class: 'tab-rolagem cq-previa', tabindex: '0', role: 'region', 'aria-label': L('Prévia dos dados', 'Data preview') });
  const resumo = h('p', { class: 'small cq-resumo', 'aria-live': 'polite' });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });

  function desenhar(foco) {
    limpar(lista);
    lista.append(h('li', { class: 'cq-passo fonte' }, h('span', {}, L('Fonte (arquivo bruto)', 'Source (raw file)'))));
    aplicados.forEach((pid, k) => {
      const p = porId.get(pid);
      lista.append(h('li', { class: 'cq-passo' }, h('span', {}, tx(p.rotulo)),
        def.inicial?.includes(pid) && def.novos ? null : h('button', { type: 'button', class: 'cq-remover', 'aria-label': L(`Remover o passo ${tx(p.rotulo)}`, `Remove the step ${tx(p.rotulo)}`), onclick: () => { aplicados.splice(k, 1); som('clique'); desenhar(); anunciar(L(`Passo removido: ${tx(p.rotulo)}`, `Step removed: ${tx(p.rotulo)}`)); } }, '×')));
    });
    const est = rodar();
    const erros = est.rows.reduce((n, r) => n + r.filter(v => v && v.erro).length, 0);
    limpar(previa).append(h('table', { class: 'tab-dados cq-tabela' },
      h('caption', { class: 'visualmente-oculto' }, L('Prévia do resultado da consulta', 'Preview of the query result')),
      h('thead', {}, h('tr', {}, est.cols.map(c => h('th', { scope: 'col' }, h('span', { class: 'cq-tipo', 'aria-label': est.tipos[c.k] === 'numero' ? L('número', 'number') : L('texto', 'text') }, icone(est.tipos[c.k])), ' ', tx(c.rot))))),
      h('tbody', {}, est.rows.map(r => h('tr', {}, r.map((v, j) => h('td', { class: [v && v.erro ? 'cq-erro' : '', v === null ? 'cq-nulo' : '', typeof v === 'number' ? 'num' : ''].join(' ').trim() || null, 'data-col': est.cols[j]?.k }, fmt(v))))))));
    resumo.textContent = L(`${est.rows.length} linhas, ${est.cols.length} colunas${erros ? `, ${erros} células com Error` : ''}.`, `${est.rows.length} rows, ${est.cols.length} columns${erros ? `, ${erros} cells with Error` : ''}.`);
    menu.querySelectorAll('.cq-add').forEach(b => { b.disabled = aplicados.includes(b.dataset.passo); });
    if (foco) foco.focus();
  }

  const menu = h('div', { class: 'cq-menu', role: 'group', 'aria-label': L('Passos disponíveis', 'Available steps') },
    def.passos.filter(p => !def.inicial?.includes(p.id) || !def.novos).map(p => h('button', { type: 'button', class: 'btn mini alt cq-add', 'data-passo': p.id, onclick: e => {
      if (aplicados.includes(p.id)) return;
      aplicados.push(p.id); som('clique'); desenhar(); anunciar(L(`Passo aplicado: ${tx(p.rotulo)}`, `Step applied: ${tx(p.rotulo)}`)); e.currentTarget.blur();
    } }, '+ ', tx(p.rotulo))));

  const acoes = h('div', { class: 'acoes esq' });
  if (def.novos) {
    acoes.append(
      h('button', { type: 'button', class: 'btn mini alt cq-novo', onclick: e => { if (chegou) return; chegou = true; bruto = def.novos; e.currentTarget.disabled = true; som('clique'); limpar(ret).append(h('p', {}, L('O arquivo novo chegou na pasta. A prévia ainda mostra o mês anterior: falta Atualizar.', 'The new file landed in the folder. The preview still shows the previous month: you need to Refresh.'))); } }, L('Chegou o arquivo do mês seguinte', "Next month's file arrived")),
      h('button', { type: 'button', class: 'btn mini alt cq-atualizar', onclick: () => { ultimoBruto = bruto; if (chegou) atualizada = true; som('clique'); desenhar(); anunciar(L('Consulta atualizada: os mesmos passos rodaram de novo.', 'Query refreshed: the same steps ran again.')); } }, L('Atualizar', 'Refresh')));
  }
  acoes.append(h('button', { type: 'button', class: 'btn primario mini cq-conferir', onclick: conferir }, L('Conferir a consulta', 'Check the query')));

  function conferir() {
    const meta = def.meta, fb = [];
    const faltam = meta.filter(m => !aplicados.includes(m));
    const sobram = aplicados.filter(a => !meta.includes(a));
    sobram.forEach(a => fb.push(porId.get(a).fb ? tx(porId.get(a).fb) : L(`O passo **${tx(porId.get(a).rotulo)}** não ajuda aqui: tire-o da lista.`, `The step **${tx(porId.get(a).rotulo)}** doesn't help here: remove it from the list.`)));
    const esperado = JSON.stringify(meta.reduce((e, pid) => aplicar(e, porId.get(pid).acao), { ...base(), rows: ultimoBruto.map(r => [...r]) }));
    const igual = JSON.stringify(rodar()) === esperado;
    if (faltam.length) fb.push(L(`Ainda falta${faltam.length > 1 ? 'm' : ''} ${faltam.length} passo${faltam.length > 1 ? 's' : ''}. Olhe a prévia: o que ainda está errado nos dados?`, `${faltam.length} step${faltam.length > 1 ? 's are' : ' is'} still missing. Look at the preview: what's still wrong with the data?`));
    // passos certos, resultado diferente: a ordem atrapalhou (um passo rodou antes da coluna existir, por exemplo)
    if (!faltam.length && !sobram.length && !igual) {
      const k = aplicados.findIndex((a, i) => a !== meta[i]);
      const p = porId.get(meta[Math.max(k, 0)]);
      fb.push(p.fbOrdem ? tx(p.fbOrdem) : L('Os passos certos estão aí, mas a ordem importa: um deles roda antes do que precisa. Tire e ponha de novo na ordem.', 'The right steps are there, but order matters: one of them runs before it should. Remove it and add it again in order.'));
    }
    if (def.novos && !atualizada) fb.push(chegou ? L('O arquivo novo chegou, mas a consulta ainda mostra o mês anterior: clique em **Atualizar**.', 'The new file arrived, but the query still shows last month: click **Refresh**.') : L('Primeiro registre a chegada do arquivo do mês seguinte.', "First record the arrival of next month's file."));
    if (fb.length) { som('erro'); limpar(ret).append(...fb.map(f => rico(f, 'p'))); ctx.aoErro?.(`consulta:${aplicados.join(',')}`); return; }
    limpar(ret).append(h('p', { class: 'ok' }, L('A consulta deixa os dados prontos, e os passos ficam guardados para o próximo arquivo.', 'The query leaves the data ready, and the steps are saved for the next file.')));
    if (!feita) { feita = true; ctx.aoMeta?.(); }
  }

  desenhar();
  const el = h('div', { class: 'bancada-consulta' },
    def.legenda ? h('p', { class: 'small cq-legenda' }, tx(def.legenda)) : null,
    h('div', { class: 'cq-grade' },
      h('div', { class: 'cq-lado' }, h('p', { class: 'mini-tit', id: `${id}-et` }, L('Etapas aplicadas', 'Applied steps')), lista, menu.children.length ? h('p', { class: 'mini-tit' }, L('Acrescentar passo', 'Add step')) : null, menu.children.length ? menu : null),
      h('div', { class: 'cq-centro' }, previa, resumo)),
    acoes, ret);
  lista.setAttribute('aria-labelledby', `${id}-et`);
  return { el, pronta: () => feita };
}

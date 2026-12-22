// Squirrel.sheet: conquistas. Celebram competências que o próprio jogo consegue observar (concluir um mundo,
// prever bem antes de rodar, acertar sem errar, revisar). Não liberam nada: XP e selos não substituem domínio.
import { L } from './i18n.js';
import { h } from './ui.js';

const doMundo = (no, cor, icone, nome, desc) => ({
  id: `mundo-${no}`, cor, icone, nome, desc,
  medir: (C, st) => {
    const m = C.mundos.find(x => x.numero === no);
    const ids = m ? [...(m.licoes || []), m.desafio].filter(Boolean) : [];
    return { feitos: ids.filter(id => st.licoes[id]?.concluida).length, total: ids.length };
  },
});

export const CONQUISTAS = [
  doMundo('01', '#C2477A', 'M4 6h6v4H4zM14 14h6v4h-6zM10 8h4v8M7 10v8h7',
    { pt: 'Primeiros passos', en: 'First steps' },
    { pt: 'Concluiu o Mundo 01: células, tipos de dado e a primeira fórmula.', en: 'Completed World 01: cells, data types and the first formula.' }),
  doMundo('02', '#A86A0E', 'M3 20h18M5 20c3-1 6-4 8-8s3-7 6-8',
    { pt: 'Mestre do cifrão', en: 'Dollar-sign master' },
    { pt: 'Concluiu o Mundo 02: copiar fórmulas e referências fixas.', en: 'Completed World 02: copying formulas and fixed references.' }),
  doMundo('03', '#178077', 'M3 8h4v8H3zM10 8h4v8h-4zM17 8h4v8h-4z',
    { pt: 'Contas em dia', en: 'Books balanced' },
    { pt: 'Concluiu o Mundo 03: SOMA, MÉDIA, contagens e porcentagem.', en: 'Completed World 03: SUM, AVERAGE, counts and percentages.' }),
  doMundo('04', '#6D4FC4', 'M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM16 16l5 5',
    { pt: 'Lógica afiada', en: 'Sharp logic' },
    { pt: 'Concluiu o Mundo 04: comparações, SE, E, OU e SEERRO.', en: 'Completed World 04: comparisons, IF, AND, OR and IFERROR.' }),
  doMundo('05', '#7A5C99', 'M4 6h10M4 12h7M4 18h10M17 4v16M15 4h4M15 20h4',
    { pt: 'Tesoura de texto', en: 'Text scissors' },
    { pt: 'Concluiu o Mundo 05: juntar e recortar textos, datas e dias úteis.', en: 'Completed World 05: joining and cutting text, dates and working days.' }),
  doMundo('06', '#2E7D7A', 'M3 5h18l-7 8v6l-4 2v-8z',
    { pt: 'Peneira fina', en: 'Fine sieve' },
    { pt: 'Concluiu o Mundo 06: CONT.SE, SOMASE, SOMASES e critérios.', en: 'Completed World 06: COUNTIF, SUMIF, SUMIFS and criteria.' }),
  doMundo('07', '#8C5A2B', 'M4 6h9M4 11h6M4 16h5M15 15a4 4 0 1 0 0-.01M18 18l3 3',
    { pt: 'Faro de esquilo', en: 'Squirrel nose' },
    { pt: 'Concluiu o Mundo 07: PROCX, PROCV, #N/D e ÍNDICE com CORRESP.', en: 'Completed World 07: XLOOKUP, VLOOKUP, #N/A and INDEX with MATCH.' }),
  doMundo('08', '#3D6FB0', 'M4 4h6v6H4zM10 7h10M7 10v10M14 14h6v6h-6z',
    { pt: 'Despejo certeiro', en: 'Clean spill' },
    { pt: 'Concluiu o Mundo 08: matrizes dinâmicas, ÚNICO, CLASSIFICAR e FILTRO.', en: 'Completed World 08: dynamic arrays, UNIQUE, SORT and FILTER.' }),
  doMundo('09', '#4A7F3C', 'M15 3l-5 9M6 12l7 3-2 6H4l1-6zM18 9v4M16 11h4',
    { pt: 'Vassoura de dados', en: 'Data broom' },
    { pt: 'Concluiu o Mundo 09: espaços, duplicatas, números como texto e validação.', en: 'Completed World 09: spaces, duplicates, numbers as text and validation.' }),
  doMundo('10', '#B0573A', 'M3 3h7v7H3zM14 5h6v5M3 14h5v6M12 12h8v8h-8z',
    { pt: 'Giro de pivô', en: 'Pivot spin' },
    { pt: 'Concluiu o Mundo 10: tabelas dinâmicas, agrupar, filtrar e atualizar.', en: 'Completed World 10: pivot tables, grouping, filtering and refreshing.' }),
  doMundo('11', '#3D6FB0', 'M3 21h18M5 14h4v7H5zM10 9h4v12h-4zM15 4h4v17h-4z',
    { pt: 'Eixo honesto', en: 'Honest axis' },
    { pt: 'Concluiu o Mundo 11: escolher o gráfico pela pergunta, eixo no zero e texto alternativo.', en: 'Completed World 11: choosing the chart by the question, axis at zero and alt text.' }),
  doMundo('12', '#5B6B2E', 'M2 8h6v8H2zM16 8h6v8h-6zM8 12h8M13 9l3 3-3 3',
    { pt: 'Receita guardada', en: 'Saved recipe' },
    { pt: 'Concluiu o Mundo 12: importar, separar, tipar, mesclar e atualizar consultas.', en: 'Completed World 12: importing, splitting, typing, merging and refreshing queries.' }),
  doMundo('13', '#7A4A8C', 'M10 3a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM7 10l2 2 4-4M15 15l6 6',
    { pt: 'Lupa de auditor', en: "Auditor's lens" },
    { pt: 'Concluiu o Mundo 13: rastrear, avaliar fórmulas, testes de sanidade e premissas.', en: 'Completed World 13: tracing, evaluating formulas, sanity checks and assumptions.' }),
  doMundo('14', '#2E6E73', 'M13 2L4 14h7l-2 8 10-12h-7z',
    { pt: 'Projeto entregue', en: 'Project delivered' },
    { pt: 'Concluiu o Mundo 14 e o projeto final: orçamento e vendas com fórmulas auditáveis, resumo e gráfico.', en: 'Completed World 14 and the final project: budget and sales with auditable formulas, a summary and a chart.' }),
  {
    id: 'previsor', cor: '#2E7FA8', icone: 'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z',
    nome: { pt: 'Olho de esquilo', en: 'Squirrel eye' },
    desc: { pt: 'Acertou 8 previsões antes de mexer na planilha.', en: 'Got 8 predictions right before touching the sheet.' },
    medir: (C, st) => ({ feitos: Math.min((st.previsoes || []).filter(p => p.certa).length, 8), total: 8 }),
  },
  {
    id: 'surpresa', cor: '#8A4FA0', icone: 'M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M18 6l-2.5 2.5M8.5 15.5L6 18',
    nome: { pt: 'Mudou de ideia', en: 'Changed your mind' },
    desc: { pt: 'Teve certeza, viu que não era bem assim e seguiu em frente. Duas vezes.', en: 'Was sure, saw it was not quite so, and carried on. Twice.' },
    medir: (C, st) => ({ feitos: Math.min((st.previsoes || []).filter(p => p.conf === 3 && !p.certa).length, 2), total: 2 }),
  },
  {
    id: 'limpo', cor: '#B0466A', icone: 'M12 3l2.6 5.6 6.1.7-4.5 4.2 1.2 6L12 16.6 6.6 19.5l1.2-6-4.5-4.2 6.1-.7z',
    nome: { pt: 'Nenhuma bolota perdida', en: 'No acorn lost' },
    desc: { pt: 'Concluiu 5 lições sem errar nenhuma resposta.', en: 'Completed 5 lessons without a single wrong answer.' },
    medir: (C, st) => ({ feitos: Math.min(Object.values(st.licoes).filter(r => r.concluida && r.semErro).length, 5), total: 5 }),
  },
  {
    id: 'memoria', cor: '#2F7D6B', icone: 'M4 12a8 8 0 1 0 2.3-5.7M4 4v4h4M12 8v4l3 2',
    nome: { pt: 'Memória de esquilo', en: 'Squirrel memory' },
    desc: { pt: 'Fez a revisão em 3 dias diferentes.', en: 'Did the review on 3 different days.' },
    medir: (C, st) => ({ feitos: Math.min((st.revisoes || []).length, 3), total: 3 }),
  },
];

export function calcularConquistas(C, st) {
  return CONQUISTAS.map(c => {
    const { feitos, total } = c.medir(C, st);
    return { ...c, feitos, total, ganha: total > 0 && feitos >= total };
  });
}
export const idsGanhas = (C, st) => new Set(calcularConquistas(C, st).filter(c => c.ganha).map(c => c.id));
export const novasDesde = (C, st, antes) => calcularConquistas(C, st).filter(c => c.ganha && !antes.has(c.id));

export function seloSVG(c, ganha = true) {
  const NS = 'http://www.w3.org/2000/svg';
  const s = document.createElementNS(NS, 'svg');
  s.setAttribute('viewBox', '0 0 48 48'); s.setAttribute('aria-hidden', 'true'); s.setAttribute('class', 'selo-svg');
  const el = (pai, tag, attrs) => { const e = document.createElementNS(NS, tag); Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v)); pai.append(e); return e; };
  const claro = '#FBF6F2';
  el(s, 'path', { d: 'M24 2l19 11v22L24 46 5 35V13z', fill: ganha ? c.cor : 'none', stroke: ganha ? c.cor : 'currentColor', 'stroke-width': 2, 'stroke-dasharray': ganha ? '' : '4 4', opacity: ganha ? 1 : 0.5 });
  el(s, 'path', { d: 'M24 7l15 8.7v16.6L24 41 9 32.3V15.7z', fill: 'none', stroke: ganha ? claro : 'currentColor', 'stroke-width': 1, opacity: ganha ? 0.55 : 0.3 });
  const g = el(s, 'g', { transform: 'translate(12 12)', fill: 'none', stroke: ganha ? claro : 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: ganha ? 1 : 0.5 });
  el(g, 'path', { d: c.icone });
  return s;
}

const rotuloProgresso = c => c.ganha ? L('Conquistada', 'Earned') : L(`${c.feitos} de ${c.total}`, `${c.feitos} of ${c.total}`);

// Seção do mapa com todas as conquistas e quanto falta para cada uma
export function secaoConquistas(C, st) {
  const lista = calcularConquistas(C, st);
  const n = lista.filter(c => c.ganha).length;
  return h('section', { class: 'conquistas', 'aria-labelledby': 'conq-t' },
    h('div', { class: 'conq-cab' }, h('h2', { id: 'conq-t' }, L('Conquistas', 'Achievements')),
      h('p', { class: 'small' }, L(`${n} de ${lista.length}. Marcam o caminho; não liberam nada.`, `${n} of ${lista.length}. They mark the path; they don't unlock anything.`))),
    h('ul', { class: 'conq-lista' }, lista.map(c => h('li', { class: `conq ${c.ganha ? 'ganha' : ''}` },
      seloSVG(c, c.ganha),
      h('div', {}, h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en)),
        h('p', { class: 'conq-prog' }, rotuloProgresso(c),
          c.ganha ? null : h('progress', { class: 'barra', max: c.total, value: c.feitos, 'aria-hidden': 'true' })))))));
}

// Cartão que aparece quando uma conquista nova chega (fim de missão ou de revisão)
export function avisoNovas(novas) {
  if (!novas.length) return null;
  return h('div', { class: 'conq-nova', role: 'status' },
    ...novas.map(c => h('div', { class: 'conq-nova-item' }, seloSVG(c, true),
      h('div', {}, h('p', { class: 'kicker' }, L('Nova conquista', 'New achievement')), h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en))))));
}

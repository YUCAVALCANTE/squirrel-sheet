// Squirrel.sheet: a bancada de gráficos (mundo 11 e projeto final). A pessoa escolhe o tipo de gráfico e se o eixo
// começa no zero, e o gráfico se redesenha na hora (SVG). Todo gráfico tem um texto equivalente (o resumo que um leitor
// de tela lê) e a tabela dos dados logo abaixo.
// def: { categorias: [rótulo], series: [{ nome, valores: [n] }], pontos?: [[x, y]] (para dispersão),
//        eixos?: { x, y }, titulo?, tipos?: ['colunas','linhas','dispersao','pizza'], inicial?: { tipo, zero },
//        meta?: { tipo, zero } (sem meta = só para olhar), formato?: 'moeda' | 'pct', fixo?: true (sem controles) }
import { tx, L, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico } from './ui.js';
import { som } from './audio.js';

let serial = 0;
const CORES = ['#2F6B4B', '#C98B2B', '#3D6FB0', '#A0523D'];
const NOMES = { colunas: ['Colunas', 'Columns'], linhas: ['Linhas', 'Lines'], dispersao: ['Dispersão', 'Scatter'], pizza: ['Pizza', 'Pie'] };

export function grafico(def, ctx = {}) {
  const id = `gr${++serial}`;
  const lang = getLang();
  // dados de dispersão também podem ser vistos como colunas ou linhas (um ponto vira uma categoria): é o erro a evitar
  const soPontos = def.pontos && !def.categorias?.length;
  const cats = soPontos ? def.pontos.map(p => String(p[0])) : (def.categorias || []).map(c => tx(c));
  const series = soPontos ? [{ nome: tx(def.eixos?.y) || 'y', valores: def.pontos.map(p => p[1]) }] : (def.series || []).map(sr => ({ nome: tx(sr.nome), valores: sr.valores }));
  const tipos = def.tipos || ['colunas', 'linhas', 'dispersao', 'pizza'];
  let tipo = def.inicial?.tipo || tipos[0];
  let zero = def.inicial?.zero ?? true;
  let feita = !def.meta;
  const fmt = n => (def.formato === 'moeda' ? `${lang === 'pt' ? 'R$' : '$'} ` : '') + (def.formato === 'pct' ? (n * 100).toLocaleString(lang === 'pt' ? 'pt-BR' : 'en-US', { maximumFractionDigits: 1 }) + '%' : n.toLocaleString(lang === 'pt' ? 'pt-BR' : 'en-US', { maximumFractionDigits: 2 }));
  const fmtCurto = n => (def.formato === 'pct' ? `${Math.round(n * 100)}%` : n.toLocaleString(lang === 'pt' ? 'pt-BR' : 'en-US', { maximumFractionDigits: 1 }));

  // ---------- desenho ----------
  const W = 640, H = 340, M = { e: 64, d: 16, t: 20, b: 56 };
  const area = h('div', { class: 'gr-area' });
  function escala(min, max) {
    const passo = (() => { const r = (max - min) || 1; const p = 10 ** Math.floor(Math.log10(r / 4)); return [1, 2, 2.5, 5, 10].map(m => m * p).find(x => r / x <= 5) || p * 10; })();
    const a = Math.floor(min / passo) * passo, b = Math.ceil(max / passo) * passo;
    const marcas = []; for (let v = a; v <= b + passo / 2; v += passo) marcas.push(Math.round(v * 1e6) / 1e6);
    return { a, b, marcas };
  }
  function eixoY(e, y) {
    return e.marcas.map(v => s('g', {}, s('line', { x1: M.e, x2: W - M.d, y1: y(v), y2: y(v), class: 'gr-grade' }), s('text', { x: M.e - 8, y: y(v) + 4, class: 'gr-rot', 'text-anchor': 'end' }, fmtCurto(v))));
  }
  function desenhar() {
    const todos = series.flatMap(sr => sr.valores);
    let svg;
    if (tipo === 'pizza') {
      const vs = series[0].valores, tot = vs.reduce((a, b) => a + b, 0) || 1;
      let ang = -Math.PI / 2; const cx = W / 2 - 80, cy = H / 2, r = 130;
      const fatias = vs.map((v, i) => {
        const a2 = ang + (v / tot) * Math.PI * 2, grande = a2 - ang > Math.PI ? 1 : 0;
        const p = `M${cx},${cy} L${cx + r * Math.cos(ang)},${cy + r * Math.sin(ang)} A${r},${r} 0 ${grande} 1 ${cx + r * Math.cos(a2)},${cy + r * Math.sin(a2)} Z`;
        ang = a2;
        return s('path', { d: p, fill: CORES[i % CORES.length], stroke: '#fff', 'stroke-width': 2 });
      });
      const legenda = vs.map((v, i) => s('g', {}, s('rect', { x: W / 2 + 80, y: 60 + i * 30, width: 16, height: 16, fill: CORES[i % CORES.length] }), s('text', { x: W / 2 + 104, y: 73 + i * 30, class: 'gr-rot' }, `${cats[i]} · ${Math.round((v / tot) * 100)}%`)));
      svg = [...fatias, ...legenda];
    } else if (tipo === 'dispersao' && def.pontos) {
      const xs = def.pontos.map(p => p[0]), ys = def.pontos.map(p => p[1]);
      const ex = escala(zero ? Math.min(0, ...xs) : Math.min(...xs), Math.max(...xs)), ey = escala(zero ? Math.min(0, ...ys) : Math.min(...ys), Math.max(...ys));
      const x = v => M.e + ((v - ex.a) / (ex.b - ex.a || 1)) * (W - M.e - M.d), y = v => H - M.b - ((v - ey.a) / (ey.b - ey.a || 1)) * (H - M.t - M.b);
      svg = [...eixoY(ey, y), ...ex.marcas.map(v => s('text', { x: x(v), y: H - M.b + 18, class: 'gr-rot', 'text-anchor': 'middle' }, fmtCurto(v))),
        ...def.pontos.map(p => s('circle', { cx: x(p[0]), cy: y(p[1]), r: 6, fill: CORES[0], 'fill-opacity': .8 }))];
    } else {
      const min = Math.min(...todos), max = Math.max(...todos);
      const e = escala(zero ? Math.min(0, min) : min - (max - min) * 0.15, max);
      const y = v => H - M.b - ((v - e.a) / (e.b - e.a || 1)) * (H - M.t - M.b);
      const larg = (W - M.e - M.d) / cats.length;
      const xCentro = i => M.e + larg * (i + .5);
      const marcas = [];
      if (tipo === 'colunas' || tipo === 'dispersao') {
        const bw = Math.min(46, (larg * .7) / series.length);
        series.forEach((sr, k) => sr.valores.forEach((v, i) => {
          const x0 = xCentro(i) - (bw * series.length) / 2 + k * bw;
          marcas.push(tipo === 'colunas' ? s('rect', { x: x0, y: Math.min(y(v), y(Math.max(e.a, 0))), width: bw - 3, height: Math.abs(y(Math.max(e.a, 0)) - y(v)) || 1, fill: CORES[k % CORES.length], rx: 2 })
            : s('circle', { cx: xCentro(i), cy: y(v), r: 6, fill: CORES[k % CORES.length] }));
        }));
      } else {
        series.forEach((sr, k) => {
          marcas.push(s('polyline', { points: sr.valores.map((v, i) => `${xCentro(i)},${y(v)}`).join(' '), fill: 'none', stroke: CORES[k % CORES.length], 'stroke-width': 3, 'stroke-linejoin': 'round' }));
          sr.valores.forEach((v, i) => marcas.push(s('circle', { cx: xCentro(i), cy: y(v), r: 4.5, fill: CORES[k % CORES.length] })));
        });
      }
      svg = [...eixoY(e, y), s('line', { x1: M.e, x2: M.e, y1: M.t, y2: H - M.b, class: 'gr-eixo' }),
        ...cats.map((c, i) => s('text', { x: xCentro(i), y: H - M.b + 18, class: 'gr-rot', 'text-anchor': 'middle' }, c)), ...marcas];
      if (!zero && e.a > 0) svg.push(s('text', { x: M.e + 4, y: H - M.b - 6, class: 'gr-aviso' }, L(`eixo começa em ${fmtCurto(e.a)}`, `axis starts at ${fmtCurto(e.a)}`)));
    }
    const resumo = descrever();
    limpar(area).append(
      def.titulo ? h('p', { class: 'gr-titulo', id: `${id}-t` }, tx(def.titulo)) : null,
      s('svg', { viewBox: `0 0 ${W} ${H}`, class: 'gr-svg', role: 'img', 'aria-label': resumo }, ...svg),
      series.length > 1 && tipo !== 'pizza' ? h('ul', { class: 'gr-legenda' }, series.map((sr, k) => h('li', {}, h('span', { class: 'gr-cor', 'aria-hidden': 'true' }), sr.nome))) : null);
    area.querySelectorAll('.gr-legenda .gr-cor').forEach((el, k) => el.style.setProperty('background', CORES[k % CORES.length]));
  }
  function descrever() {
    const nome = L(NOMES[tipo][0], NOMES[tipo][1]).toLowerCase();
    if (tipo === 'dispersao' && def.pontos) return L(`Gráfico de dispersão com ${def.pontos.length} pontos.`, `Scatter chart with ${def.pontos.length} points.`);
    const partes = series.map(sr => `${series.length > 1 ? sr.nome + ': ' : ''}${sr.valores.map((v, i) => `${cats[i]} ${fmt(v)}`).join(', ')}`).join('; ');
    return L(`Gráfico de ${nome}. ${partes}.${tipo !== 'pizza' && !zero ? ' O eixo não começa no zero.' : ''}`, `${NOMES[tipo][1]} chart. ${partes}.${tipo !== 'pizza' && !zero ? ' The axis does not start at zero.' : ''}`);
  }

  // ---------- controles ----------
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const controles = [];
  if (!def.fixo) {
    const nome = `${id}-tipo`;
    const grupo = h('fieldset', { class: 'gr-tipos' }, h('legend', {}, L('Tipo de gráfico', 'Chart type')),
      ...tipos.map(tp => h('label', { class: 'gr-op' }, h('input', { type: 'radio', name: nome, value: tp, checked: tp === tipo ? '' : null, onchange: () => { tipo = tp; som('clique'); desenhar(); } }), h('span', {}, L(...NOMES[tp])))));
    const chk = h('input', { type: 'checkbox', id: `${id}-zero`, class: 'gr-zero', checked: zero ? '' : null, onchange: () => { zero = chk.checked; som('clique'); desenhar(); } });
    controles.push(h('div', { class: 'gr-controles' }, grupo, h('p', { class: 'gr-check' }, chk, h('label', { for: `${id}-zero` }, L('O eixo começa no zero', 'The axis starts at zero')))));
  }
  const acoes = h('div', { class: 'acoes esq' });
  if (def.meta) acoes.append(h('button', { class: 'btn primario mini gr-conferir', type: 'button', onclick: conferir }, L('Conferir o gráfico', 'Check the chart')));
  function conferir() {
    const m = def.meta, fb = [];
    if (tipo !== m.tipo) fb.push(m.fbTipo ? tx(m.fbTipo) : L(`Para essa pergunta, o tipo que funciona é **${NOMES[m.tipo][0].toLowerCase()}**.`, `For this question, the type that works is **${NOMES[m.tipo][1].toLowerCase()}**.`));
    if (m.zero != null && tipo !== 'pizza' && zero !== m.zero) fb.push(m.zero ? L('As colunas estão exagerando a diferença: o eixo precisa começar no **zero**.', 'The columns are exaggerating the difference: the axis needs to start at **zero**.') : L('Aqui o eixo pode começar perto dos dados, para mostrar a variação.', 'Here the axis can start near the data, to show the variation.'));
    if (fb.length) { som('erro'); limpar(ret).append(...fb.map(f => rico(f, 'p'))); ctx.aoErro?.(`grafico:${tipo}`); return; }
    limpar(ret).append(h('p', { class: 'ok' }, L('O gráfico responde à pergunta, sem enganar.', 'The chart answers the question, without misleading.')));
    if (!feita) { feita = true; ctx.aoMeta?.(); }
  }
  desenhar();
  const tabela = h('details', { class: 'gr-dados' }, h('summary', {}, L('Ver os dados do gráfico', 'See the chart data')),
    h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Dados do gráfico', 'Chart data') },
      def.pontos && !def.categorias?.length
        ? h('table', { class: 'tab-dados' }, h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, tx(def.eixos?.x) || 'x'), h('th', { scope: 'col' }, tx(def.eixos?.y) || 'y'))), h('tbody', {}, def.pontos.map(p => h('tr', {}, h('td', { class: 'num' }, fmtCurto(p[0])), h('td', { class: 'num' }, fmtCurto(p[1]))))))
        : h('table', { class: 'tab-dados' }, h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, tx(def.eixos?.x) || ''), series.map(sr => h('th', { scope: 'col', class: 'num' }, sr.nome)))),
          h('tbody', {}, cats.map((c, i) => h('tr', {}, h('th', { scope: 'row' }, c), series.map(sr => h('td', { class: 'num' }, fmt(sr.valores[i])))))))));
  const el = h('div', { class: 'bancada-grafico' }, ...controles, area, tabela, acoes, ret);
  return { el, pronta: () => feita };
}

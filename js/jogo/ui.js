// Squirrel.sheet: peças de tela.
import { t, tx, L } from './i18n.js';
import { ordemNaTela } from './ordem.js';

export function h(tag, attrs = {}, ...filhos) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else if (k === 'class') el.className = v;
    // estilo pelo CSSOM (a política de segurança da página não aceita o atributo style)
    else if (k === 'style') String(v).split(';').forEach(d => { const i = d.indexOf(':'); if (i > 0) el.style.setProperty(d.slice(0, i).trim(), d.slice(i + 1).trim()); });
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

// Elementos SVG (h() cria HTML)
const NS = 'http://www.w3.org/2000/svg';
export function s(tag, attrs = {}, ...filhos) {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

let vivo;
export function anunciar(msg) {
  vivo = vivo || document.getElementById('anuncio');
  if (!vivo) return;
  vivo.textContent = '';
  setTimeout(() => { vivo.textContent = msg; }, 50);
}

// Ação sem volta: o primeiro clique só pergunta e quem confirma é outro clique, separado.
// Duplo clique, toque duplo e tecla segurada contam como um clique só.
export function cliqueSeparado() {
  let ultimo = -1e9;
  return e => { const colado = e.detail > 1 || e.timeStamp - ultimo < 600; ultimo = e.timeStamp; return !colado; };
}

// Esvazia o elemento e devolve um append que ignora null/false (o append nativo escreveria "null")
export const limpar = el => {
  el.replaceChildren();
  return { append: (...k) => { el.append(...k.flat(Infinity).filter(x => x != null && x !== false)); return el; } };
};

export function svgUso(simbolo, viewBox, classe) {
  return s('svg', { viewBox, 'aria-hidden': 'true', class: classe }, s('use', { href: `#${simbolo}` }));
}

// Retratos: Hazel (esquilo, guia e dona do armazém) e Tâmia (tâmia aprendiz), desenhados em símbolos na página.
export function retrato(quem, classe = '') {
  return s('svg', { viewBox: '0 0 120 120', 'aria-hidden': 'true', class: `retrato retrato-${quem} ${classe}` }, s('use', { href: `#retrato-${quem}` }));
}
const QUEM = { hazel: ['Hazel', 'Hazel'], tamia: ['Tâmia', 'Tamia'] };
export const nomeQuem = q => L(...(QUEM[q] || QUEM.hazel));

// Hazel animada: clona a esquilo inteira da página (template #tpl-hazel) para cauda, orelhas e olhos poderem se mexer e reagir.
// Os olhos seguem o ponteiro (só com animações ligadas).
const VIVAS = new Set();
let olharLigado = false;
function seguirOlhar(e) {
  if (document.documentElement.classList.contains('sem-movimento')) return;
  for (const el of VIVAS) {
    if (!el.isConnected) { VIVAS.delete(el); continue; }
    const r = el.getBoundingClientRect();
    if (!r.width) continue;
    const dx = e.clientX - (r.left + r.width / 2), dy = e.clientY - (r.top + r.height * 0.4);
    const d = Math.hypot(dx, dy) || 1, k = Math.min(1, d / 260);
    const pup = el.querySelector('.pupilas');
    if (pup) pup.style.setProperty('transform', `translate(${((dx / d) * 3.2 * k).toFixed(2)}px, ${((dy / d) * 2.4 * k).toFixed(2)}px)`);
  }
}
export function hazelVivo(classe = '', pose = '') {
  const tpl = document.getElementById('tpl-hazel');
  const el = tpl ? tpl.content.firstElementChild.cloneNode(true) : s('svg', { viewBox: '0 0 240 240' }, s('use', { href: '#hazel' }));
  el.setAttribute('class', `hazel-vivo ${classe}`); el.setAttribute('aria-hidden', 'true');
  el.removeAttribute('id'); el.querySelectorAll('[id]').forEach(n => n.removeAttribute('id'));
  if (pose) posar(el, pose);
  VIVAS.add(el);
  if (!olharLigado) { olharLigado = true; addEventListener('pointermove', seguirOlhar, { passive: true }); }
  return el;
}
// Troca o que a Hazel está fazendo: noz, prancheta, aponta, pensa ou festa (só a camada do corpo muda)
export function posar(el, pose) {
  const img = el?.querySelector('.corpo-hazel image');
  if (img) img.setAttribute('href', `img/armazem/hazel-${pose}.webp`);
}
// Cadeado desenhado (no lugar do emoji, que muda de cara em cada aparelho)
export const cadeado = () => s('svg', { viewBox: '0 0 16 16', class: 'cadeado', 'aria-hidden': 'true' },
  s('path', { d: 'M5 7V5a3 3 0 0 1 6 0v2', fill: 'none', stroke: 'currentColor', 'stroke-width': 1.7 }), s('path', { d: 'M3 7h10v7.500H3z', fill: 'currentColor' }));
// Reação momentânea da Hazel: feliz (pula), pensa (inclina a cabeça), erro (encolhe as orelhas), festa (gira a cauda)
export function reagir(el, tipo) {
  if (!el) return;
  ['feliz', 'pensa', 'erro', 'festa'].forEach(c => el.classList.remove('r-' + c));
  void el.getBoundingClientRect();
  el.classList.add('r-' + tipo);
  clearTimeout(el._r); el._r = setTimeout(() => el.classList.remove('r-' + tipo), 1400);
}

export function fala(quem, ...conteudo) {
  return h('div', { class: `fala fala-${quem}` }, retrato(quem), h('div', { class: 'fala-balao' }, h('p', { class: 'fala-quem' }, nomeQuem(quem)), ...conteudo));
}

// Texto do conteúdo com **destaque** (só negrito; nada de HTML vindo do JSON)
export function rico(o, tag = 'p', attrs = {}) {
  const el = h(tag, attrs);
  // o destaque pode conter * sozinho (fórmulas como **=B4*(1+B1)**)
  String(tx(o)).split(/(\*\*(?:(?!\*\*)[\s\S])+\*\*)/).forEach(p => {
    if (/^\*\*[\s\S]+\*\*$/.test(p)) el.append(h('strong', {}, p.slice(2, -2)));
    else if (p) el.append(p);
  });
  return el;
}

export function retorno(tipo, titulo, ...texto) {
  return h('div', { class: `retorno retorno-${tipo}`, role: tipo === 'nao' ? 'alert' : 'status' },
    h('p', { class: 'retorno-titulo' }, titulo), ...texto.filter(Boolean).map(x => typeof x === 'string' || (x && !(x instanceof Node)) ? rico(x) : x));
}

// Escolha acessível: um grupo de botões; cada um mostra o retorno da alternativa.
export function escolha(opcoes, aoEscolher, rotulo) {
  const grupo = h('div', { class: 'opcoes', role: 'group', 'aria-label': rotulo || null });
  ordemNaTela(opcoes).forEach((i, pos) => {
    const o = opcoes[i];
    const b = h('button', { class: 'opcao', type: 'button', 'data-op': i, onclick: () => aoEscolher(o, i, b) }, h('span', { class: 'opcao-letra', 'aria-hidden': 'true' }, 'ABCDE'[pos]), rico(o.texto, 'span'));
    grupo.append(b);
  });
  return grupo;
}

// Tabela simples de dados (fichas de campo). Valor null aparece como "sem registro".
export function tabelaDados({ colunas, linhas, legenda }) {
  return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(legenda) || L('Tabela de dados', 'Data table') },
    h('table', { class: 'tab-dados' },
      legenda ? h('caption', {}, tx(legenda)) : null,
      h('thead', {}, h('tr', {}, colunas.map(c => h('th', { scope: 'col' }, tx(c))))),
      h('tbody', {}, linhas.map(l => h('tr', {}, l.map(v => v == null
        ? h('td', { class: 'nulo' }, h('span', { 'aria-hidden': 'true' }, '—'), h('span', { class: 'visualmente-oculto' }, L('sem registro', 'no record')))
        : h('td', { class: typeof v === 'number' ? 'num' : null }, typeof v === 'number' ? String(v).replace('.', L(',', '.')) : tx(v))))))));
}
export { L };

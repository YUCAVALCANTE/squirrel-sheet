// Squirrel.sheet: o armazém da Hazel, em papel quadriculado recortado (imagens de ferramentas/armazem.py).
// Início: os 14 nichos da estante são os 14 mundos, e a estante tem letras e números como uma planilha.
// Lição: a prateleira do mundo, com a Hazel em cima mudando de pose. As medidas ficam em css/armazem.css.
import { tx, L } from './i18n.js';
import { h, hazelVivo } from './ui.js';

const COLUNAS = { largo: 7, estreito: 4 };

/** O armazém do início. `atual` é o mundo da vez, onde fica a Hazel pequena; `completa(mundo)` diz se o mundo terminou; `abrir(k)` abre a aba do mundo k. */
export function armazem(mundos, { completa, abrir, atual }) {
  const hazel = hazelVivo('arm-hazel', 'prancheta');
  const nichos = mundos.map((m, k) => {
    const feito = completa(m);
    return h('button', {
      type: 'button', class: `nicho ${feito ? 'nicho-feito' : ''}`, 'aria-pressed': 'false',
      style: `--c:${k % COLUNAS.largo};--l:${Math.floor(k / COLUNAS.largo)};--cc:${k % COLUNAS.estreito};--lc:${Math.floor(k / COLUNAS.estreito)}`,
      'aria-label': `${m.numero} · ${tx(m.titulo)}${feito ? L(', completo', ', complete') : ''}`, onclick: () => abrir(k),
    }, h('span', { class: `nicho-rot ${tx(m.titulo).length > 13 ? 'rot-longo' : ''}`, 'aria-hidden': 'true' }, h('b', {}, m.numero), ' ', h('span', {}, tx(m.titulo))), feito ? h('i', { class: 'nicho-ok', 'aria-hidden': 'true' }, '✓') : null);
  });
  const k = mundos.findIndex(m => m.numero === atual), anda = k < 0 ? null : h('span', { class: 'marco-anda', style: nichos[k].getAttribute('style'), 'aria-hidden': 'true' }, hazelVivo());
  const el = h('section', { class: 'armazem', 'aria-label': L('O armazém da Hazel: cada nicho da estante é um mundo', 'Hazel\'s storehouse: each niche on the shelf is a world') },
    h('div', { class: 'arm-cena' }, ...nichos, anda, h('div', { class: 'arm-lugar', 'aria-hidden': 'true' }, hazel)));
  return { el, hazel, anda, lugares: mundos.map((m, i) => ({ id: m.numero, el: nichos[i] })), marcar: k => nichos.forEach((b, i) => b.setAttribute('aria-pressed', String(i === k))) };
}

const objeto = (numero, classe) => numero ? h('img', { src: `img/armazem/mundo-${numero}.webp`, alt: '', width: 100, height: 100, class: classe }) : null;

/** A prateleira das lições, com o objeto do mundo e a Hazel. Na revisão não há mundo, então fica só a Hazel. */
export function prateleira(numero) {
  const hazel = hazelVivo('prat-hazel');
  return { hazel, el: h('div', { class: 'prateleira', 'aria-hidden': 'true' }, objeto(numero, 'prat-objeto'), hazel) };
}

/** O fundo do fim da lição: o objeto do mundo guardado na estante. */
export const cenaFim = numero => objeto(numero, 'fim-objeto');

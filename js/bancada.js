// Squirrel.sheet · bancada da ementa: "O reajuste que fugiu".
// Mostra, com o mesmo motor de fórmulas do jogo, por que =B4*(1+B1) quebra ao copiar e =B4*(1+$B$1) não.
// A página da ementa (js/squirrel.js) avisa a troca de idioma pelo evento "squirrel:idioma".
import * as F from './jogo/formulas.js';

const grade = document.getElementById('demo-grade');
const msg = document.getElementById('demo-msg');
const campo = document.getElementById('demo-reaj');
const btnCopiar = document.getElementById('demo-copiar');
const btnFormulas = document.getElementById('demo-formulas');
const idioma = () => (window.OA && window.OA.idioma) || 'pt';
const T = {
  pt: { item: 'Item', preco: 'Preço', novo: 'Novo preço', reaj: 'Reajuste', itens: ['Nozes', 'Avelãs', 'Bolotas', 'Pinhões'],
    comeco: 'Escolha a fórmula de C4 e copie para baixo.', quebrou: 'Copiada sem o $, a fórmula das avelãs virou =B5*(1+B2): o reajuste ficou para trás e os preços de baixo não subiram.',
    ok: 'Com $B$1, todas as linhas usam o mesmo reajuste. Mude o valor em B1 e veja todos os preços acompanharem.' },
  en: { item: 'Item', preco: 'Price', novo: 'New price', reaj: 'Price rise', itens: ['Walnuts', 'Hazelnuts', 'Acorns', 'Pine nuts'],
    comeco: 'Choose the formula for C4 and copy it down.', quebrou: 'Copied without the $, the hazelnuts\' formula became =B5*(1+B2): the rise was left behind and the prices below didn\'t go up.',
    ok: 'With $B$1, every row uses the same rise. Change the value in B1 and watch all the prices follow.' },
};
let copiado = false, formulas = false;

function celulas() {
  const t = T[idioma()];
  const f = document.querySelector('input[name="demo-f"]:checked').value === 'abs' ? '=B4*(1+$B$1)' : '=B4*(1+B1)';
  const c = { A1: t.reaj, B1: (Number(campo.value) || 0) / 100, A3: t.item, B3: t.preco, C3: t.novo, C4: f };
  [3, 2, 1, 5].forEach((p, i) => { c[`A${4 + i}`] = t.itens[i]; c[`B${4 + i}`] = p; });
  if (copiado) for (let l = 5; l <= 7; l++) c[`C${l}`] = F.deslocar(f, l - 4, 0);
  return c;
}
function desenhar() {
  const l = idioma(), c = celulas(), v = F.calcular(c, { cols: 3, linhas: 7, lang: l });
  const moeda = x => (typeof x === 'number' ? `${l === 'pt' ? 'R$' : '$'} ${x.toLocaleString(l === 'pt' ? 'pt-BR' : 'en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}` : F.mostrar(x, l));
  grade.replaceChildren();
  const cab = document.createElement('tr');
  const canto = Object.assign(document.createElement('th'), { scope: 'col' });
  canto.append(Object.assign(document.createElement('span'), { className: 'so-leitor', textContent: idioma() === 'pt' ? 'Linha' : 'Row' }));
  cab.append(canto, ...['A', 'B', 'C'].map(x => Object.assign(document.createElement('th'), { scope: 'col', textContent: x })));
  grade.append(cab);
  for (let lin = 1; lin <= 7; lin++) {
    const tr = document.createElement('tr');
    tr.append(Object.assign(document.createElement('th'), { scope: 'row', textContent: String(lin) }));
    for (const col of ['A', 'B', 'C']) {
      const k = `${col}${lin}`, bruto = c[k];
      const td = document.createElement('td');
      const ehF = typeof bruto === 'string' && bruto.startsWith('=');
      td.textContent = formulas && ehF ? F.traduzir(bruto, l) : k === 'B1' ? `${Math.round(v[k] * 100)}%` : lin >= 4 && col !== 'A' ? moeda(v[k]) : F.mostrar(v[k], l);
      if (ehF) td.className = 'f';
      if (copiado && col === 'C' && lin >= 5 && !c.C4.includes('$')) td.classList.add('quebrada');
      tr.append(td);
    }
    grade.append(tr);
  }
  const t = T[l];
  msg.textContent = !copiado ? t.comeco : c.C4.includes('$') ? t.ok : t.quebrou;
}
btnCopiar.addEventListener('click', () => { copiado = true; desenhar(); });
btnFormulas.addEventListener('click', () => { formulas = !formulas; btnFormulas.setAttribute('aria-pressed', String(formulas)); desenhar(); });
document.querySelectorAll('input[name="demo-f"]').forEach(r => r.addEventListener('change', () => { copiado = false; desenhar(); }));
campo.addEventListener('input', desenhar);
document.addEventListener('squirrel:idioma', desenhar);
desenhar();

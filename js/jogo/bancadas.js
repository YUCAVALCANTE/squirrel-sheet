// Squirrel.sheet: as bancadas interativas das lições (a planilha fica em planilha.js). Cada uma devolve { el, pronta() }:
// - pronta(): a meta da bancada foi cumprida (bancadas só de observar já nascem prontas);
// - ctx.aoMeta() é chamado quando a meta é cumprida pela primeira vez; ctx.aoErro(detalhe) a cada tentativa errada.
// Tudo funciona com teclado e leitor de tela: cada animação tem um texto equivalente e cor nunca é o único sinal.
import { t, tx, L, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico, tabelaDados } from './ui.js';
import { som } from './audio.js';
import { planilha } from './planilha.js';
import { dinamica } from './dinamica.js';
import { grafico } from './grafico.js';
import { consulta } from './consulta.js';

let serial = 0;
const espera = ms => new Promise(r => setTimeout(r, document.documentElement.classList.contains('sem-movimento') ? 0 : ms));

// =====================================================================
// 1. Tabela (só leitura)
// =====================================================================
function tabela(def) {
  return { el: h('div', { class: 'bancada-tabela' }, tabelaDados(def)), pronta: () => true };
}

// =====================================================================
// 2. Classificar: cada item recebe uma categoria (botões de opção nativos)
// =====================================================================
function classificar(def, ctx) {
  const id = `cl${++serial}`;
  let feita = false;
  const linhas = def.itens.map((it, i) => {
    const nome = `${id}-${i}`;
    const fb = h('p', { class: 'cl-fb', 'aria-live': 'polite' });
    const fs = h('fieldset', { class: 'cl-item' },
      h('legend', {}, rico(it.texto, 'span')),
      h('div', { class: 'cl-opcoes' }, def.categorias.map(c => h('label', { class: 'cl-op' },
        h('input', { type: 'radio', name: nome, value: c.id, onchange: () => som('clique') }), h('span', {}, tx(c.texto))))),
      fb);
    return { it, fs, fb, nome };
  });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: () => {
    let certas = 0, vazias = 0;
    linhas.forEach(({ it, fs, fb, nome }) => {
      const v = fs.querySelector(`input[name="${nome}"]:checked`)?.value;
      fs.classList.remove('certo', 'errado');
      fb.textContent = '';
      if (!v) { vazias++; return; }
      if (v === it.certa) { certas++; fs.classList.add('certo'); }
      else { fs.classList.add('errado'); fb.textContent = tx(it.fb) || L('Releia o caderno de palavras.', 'Reread the word notebook.'); }
    });
    const total = linhas.length;
    if (certas === total) {
      limpar(ret).append(h('p', { class: 'ok' }, L(`Todas as ${total} certas.`, `All ${total} correct.`)));
      if (!feita) { feita = true; ctx.aoMeta(); }
    } else {
      som('erro');
      const msg = vazias ? L(`${certas} de ${total} certas; faltam ${vazias} sem resposta.`, `${certas} of ${total} correct; ${vazias} still unanswered.`)
        : L(`${certas} de ${total} certas. As marcadas têm uma explicação embaixo.`, `${certas} of ${total} correct. The marked ones have an explanation underneath.`);
      limpar(ret).append(h('p', {}, msg));
      ctx.aoErro?.(`classificar:${certas}/${total}`);
    }
  } }, t('conferir'));
  return { el: h('div', { class: 'bancada-classificar' }, ...linhas.map(l => l.fs), h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 3. Ordenar (problema de Parsons): pôr cartões de instrução na ordem certa.
//    def.cartoes vem na ordem CERTA; def.embaralho é a ordem em que aparecem (índices).
//    Mover com os botões ↑ ↓ (teclado) ou arrastando com o dedo/mouse. Conferir marca cada cartão.
// =====================================================================
function ordenar(def, ctx) {
  let ordem = [...(def.embaralho || def.cartoes.map((_, i) => i).reverse())];
  let feita = false;
  const lista = h('ol', { class: 'cartoes' });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const recuo = c => (c.recuo ? ` recuo-${c.recuo}` : '');

  function desenhar(focoIdx = null, focoDir = null) {
    limpar(lista).append(ordem.map((k, pos) => {
      const c = def.cartoes[k];
      const cima = h('button', { class: 'mover', type: 'button', 'aria-label': L(`Subir: ${tx(c.texto)}`, `Move up: ${tx(c.texto)}`), disabled: pos === 0 || feita ? true : null, onclick: () => trocar(pos, pos - 1, 'cima') }, '↑');
      const baixo = h('button', { class: 'mover', type: 'button', 'aria-label': L(`Descer: ${tx(c.texto)}`, `Move down: ${tx(c.texto)}`), disabled: pos === ordem.length - 1 || feita ? true : null, onclick: () => trocar(pos, pos + 1, 'baixo') }, '↓');
      const li = h('li', { class: `cartao-inst${recuo(c)}`, 'data-pos': pos, draggable: feita ? null : 'true' },
        h('span', { class: 'cartao-n', 'aria-hidden': 'true' }, pos + 1),
        h('span', { class: 'cartao-txt' }, rico(c.texto, 'span')),
        h('span', { class: 'cartao-mover' }, cima, baixo));
      arrastavel(li, pos);
      return li;
    }));
    if (focoIdx != null) lista.children[focoIdx]?.querySelector(focoDir === 'cima' ? '.mover' : '.mover:last-child')?.focus();
  }
  function trocar(a, b, dir) {
    if (b < 0 || b >= ordem.length) return;
    [ordem[a], ordem[b]] = [ordem[b], ordem[a]];
    som('mover');
    lista.querySelectorAll('.cartao-inst').forEach(x => x.classList.remove('certo', 'errado'));
    desenhar(b, dir === 'cima' && b === 0 ? 'baixo' : dir === 'baixo' && b === ordem.length - 1 ? 'cima' : dir);
    anunciar(L(`${tx(def.cartoes[ordem[b]].texto)}: agora na posição ${b + 1}.`, `${tx(def.cartoes[ordem[b]].texto)}: now in position ${b + 1}.`));
  }
  // arrastar (ponteiro): soltar sobre outro cartão troca de lugar
  let origem = null;
  function arrastavel(li, pos) {
    li.addEventListener('dragstart', e => { origem = pos; li.classList.add('arrastando'); e.dataTransfer?.setData('text/plain', String(pos)); });
    li.addEventListener('dragend', () => li.classList.remove('arrastando'));
    li.addEventListener('dragover', e => { e.preventDefault(); li.classList.add('alvo-drop'); });
    li.addEventListener('dragleave', () => li.classList.remove('alvo-drop'));
    li.addEventListener('drop', e => {
      e.preventDefault(); li.classList.remove('alvo-drop');
      if (origem == null || origem === pos) return;
      const [x] = ordem.splice(origem, 1);
      ordem.splice(pos, 0, x);
      origem = null; som('mover'); desenhar();
    });
  }
  const conferir = h('button', { class: 'btn alt', type: 'button', onclick: () => {
    const els = [...lista.children];
    let primeiroErro = -1;
    ordem.forEach((k, pos) => {
      const ok = def.cartoes[pos] && tx(def.cartoes[k].texto) === tx(def.cartoes[pos].texto); // cartões iguais podem trocar entre si
      els[pos].classList.toggle('certo', ok); els[pos].classList.toggle('errado', !ok);
      if (!ok && primeiroErro < 0) primeiroErro = pos;
    });
    if (primeiroErro < 0) {
      limpar(ret).append(h('p', { class: 'ok' }, L('A sequência funciona do começo ao fim.', 'The sequence works from start to finish.')));
      if (!feita) { feita = true; desenhar(); executar(); }
    } else {
      som('erro');
      const k = ordem[primeiroErro];
      const certos = ordem.filter((x, p) => tx(def.cartoes[x].texto) === tx(def.cartoes[p].texto)).length;
      limpar(ret).append(h('p', {}, L(`${certos} de ${ordem.length} no lugar certo. O cartão ${primeiroErro + 1} ainda não:`, `${certos} of ${ordem.length} in the right place. Card ${primeiroErro + 1} is not yet:`)),
        def.cartoes[k].fb ? rico(def.cartoes[k].fb, 'p', { class: 'small' }) : null);
      ctx.aoErro?.(`ordenar:${certos}/${ordem.length}`);
    }
  } }, L('Conferir a ordem', 'Check the order'));
  // depois de acertar, "executa" a sequência: cada cartão acende por vez
  async function executar() {
    conferir.hidden = true;
    const els = [...lista.children];
    for (const el of els) { el.classList.add('rodando'); som('passo'); await espera(260); el.classList.remove('rodando'); el.classList.add('feito'); }
    ctx.aoMeta();
  }
  desenhar();
  return { el: h('div', { class: 'bancada-ordenar' },
    h('p', { class: 'dica-teclado small' }, L('Use ↑ e ↓ em cada cartão, ou arraste. Depois confira.', 'Use ↑ and ↓ on each card, or drag. Then check.')),
    lista, h('div', { class: 'acoes esq' }, conferir), ret), pronta: () => feita };
}

// =====================================================================
// 5. Avaliar fórmula (mundo 13): como o "Avaliar Fórmula" do Excel. A parte sublinhada é a próxima a ser calculada;
//    cada clique em Avaliar troca essa parte pelo resultado. def.etapas: [texto com **parte**] (já em ordem).
// =====================================================================
function avaliar(def, ctx) {
  let k = 0, feita = false;
  const caixa = h('div', { class: 'av-expr', 'aria-live': 'polite' });
  const cont = h('p', { class: 'small av-cont' });
  const btn = h('button', { type: 'button', class: 'btn alt mini av-avancar', onclick: () => {
    if (k < def.etapas.length - 1) { k++; som('clique'); } else { k = 0; }
    desenhar();
    if (k === def.etapas.length - 1 && !feita) { feita = true; ctx.aoMeta(); }
  } });
  function desenhar() {
    limpar(caixa).append(rico(def.etapas[k], 'code', { class: 'av-codigo' }));
    cont.textContent = L(`Etapa ${k + 1} de ${def.etapas.length}`, `Step ${k + 1} of ${def.etapas.length}`);
    btn.textContent = k < def.etapas.length - 1 ? L('Avaliar', 'Evaluate') : L('Recomeçar', 'Restart');
  }
  desenhar();
  return { el: h('div', { class: 'bancada-avaliar' }, def.celula ? h('p', { class: 'mini-tit' }, L(`Avaliando ${def.celula}`, `Evaluating ${def.celula}`)) : null,
    caixa, cont, h('p', { class: 'small' }, L('A parte sublinhada é a próxima a ser calculada.', 'The underlined part is the next to be calculated.')), h('div', { class: 'acoes esq' }, btn)), pronta: () => feita };
}

// =====================================================================
// 6. Código (mundo 14): uma macro ou script para ler. No modo apontar, a pessoa escolhe a linha com o problema.
//    def: { linguagem, linhas: [texto], modo: 'ver' | 'apontar', resposta: índice, fbCerto, fbLinhas?: { índice: texto } }
// =====================================================================
function codigo(def, ctx) {
  const id = `cd${++serial}`;
  let feita = def.modo !== 'apontar';
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const apontar = def.modo === 'apontar';
  const linhas = def.linhas.map((l, i) => {
    const txt = tx(l);
    const recuo = txt.match(/^ */)[0].length;
    const conteudo = h('code', { style: null }, txt.trimStart() || ' ');
    conteudo.style.setProperty('padding-left', `${recuo / 2}em`);
    return h('li', { class: 'cd-linha' }, apontar
      ? h('label', { class: 'cd-op' }, h('input', { type: 'radio', name: id, value: String(i), onchange: () => som('clique') }), h('span', { class: 'cd-n', 'aria-hidden': 'true' }, i + 1), conteudo)
      : [h('span', { class: 'cd-n', 'aria-hidden': 'true' }, i + 1), conteudo]);
  });
  const lista = h('ol', { class: 'cd-lista', 'aria-label': L(`Código ${def.linguagem || ''}`.trim(), `${def.linguagem || ''} code`.trim()) }, linhas);
  const corpo = [h('p', { class: 'mini-tit' }, def.linguagem || L('Código', 'Code')), h('div', { class: 'cd-caixa', role: apontar ? 'radiogroup' : null, 'aria-label': apontar ? L('Escolha a linha', 'Choose the line') : null }, lista)];
  if (apontar) corpo.push(h('div', { class: 'acoes esq' }, h('button', { type: 'button', class: 'btn alt mini cd-apontar', onclick: () => {
    const v = lista.querySelector(`input[name="${id}"]:checked`)?.value;
    if (v == null) { limpar(ret).append(h('p', {}, L('Escolha uma linha primeiro.', 'Choose a line first.'))); return; }
    if (Number(v) === def.resposta) { limpar(ret).append(rico(def.fbCerto, 'p', { class: 'ok' })); if (!feita) { feita = true; ctx.aoMeta(); } return; }
    som('erro'); limpar(ret).append(rico(def.fbLinhas?.[v] || L('Essa linha faz o que promete. Leia de novo o que o pedido diz e procure a linha que faz outra coisa.', 'That line does what it promises. Reread what the request says and look for the line that does something else.'), 'p'));
    ctx.aoErro?.(`codigo:${v}`);
  } }, L('É esta linha', 'This is the line'))), ret);
  return { el: h('div', { class: 'bancada-codigo' }, ...corpo), pronta: () => feita };
}

const TIPOS = { tabela, classificar, ordenar, planilha, dinamica, grafico, consulta, avaliar, codigo };
export const tiposBancada = Object.keys(TIPOS);

export function criarBancada(def, ctx = {}) {
  const fn = TIPOS[def.tipo];
  if (!fn) throw new Error(`bancada desconhecida: ${def.tipo}`);
  const b = fn(def, { aoMeta: () => {}, ...ctx });
  b.el.classList.add('bancada-corpo');
  return b;
}

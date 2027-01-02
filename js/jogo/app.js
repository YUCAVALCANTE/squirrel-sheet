// Squirrel.sheet: entrada do jogo, no formato do Coral.py e do Silk.web.
// O endereço raiz abre o jogo: cena viva da Hazel, cartão "Começar a jornada", nível, XP e sequência, e o mapa
// com os 14 mundos (os que ainda não chegaram aparecem travados, com as aulas previstas).
// Telas: #/ (início e mapa), #/licao/<id>, #/revisao, #/caderno, #/colecao, #/diagnostico, #/certificado.
import { aindaFechada } from './cuidados.js';
import { t, tx, L, setLang, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico, hazelVivo, reagir, cadeado, cliqueSeparado } from './ui.js';
import { armazem } from './armazem.js';
import * as E from './estado.js';
import { abrirLicao, nomeNivel } from './licao.js';
import { nivelPorXP, calibracao } from './logica.js';
import { cartaoRevisao, telaRevisao, itensDevidos } from './revisao.js';
import { secaoConquistas, calcularConquistas } from './conquistas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';
import { iniciarMetricas } from './metricas.js';
import { telaCertificado, cursoCompleto } from './certificado.js';
import { som, ligarSom, somLigado } from './audio.js';
import { vozDoBicho, ligarVoz, vozLigada } from './voz.js';
import { andarNoMapa } from './caminho.js';

const raiz = document.getElementById('app');
const CHAVE_IDIOMA = 'code-fauna-idioma'; // a mesma da ementa e do hub: o idioma acompanha a pessoa
let C = null, encerrarTela = null;

async function carregarConteudo() {
  const base = new URL('../../conteudo/', import.meta.url);
  const pega = async u => { const r = await fetch(new URL(u, base)); if (!r.ok) throw new Error(u); return r.json(); };
  const j = await pega('mundos.json');
  const jogaveis = j.mundos.filter(m => m.jogavel);
  const ordem = jogaveis.flatMap(m => [...m.licoes, m.desafio]);
  const licoes = Object.fromEntries(await Promise.all(ordem.map(async id => [id, await pega(`licoes/${id}.json`)])));
  return { mundos: j.mundos, licoes, ordem };
}

document.addEventListener('click', e => { const b = e.target.closest?.('.hazel-vivo'); if (b) { reagir(b, 'feliz'); vozDoBicho(); } });
function aplicarAjustes() {
  const a = E.estado().ajustes;
  const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('alto-contraste', !!a.contraste);
  document.documentElement.classList.toggle('sem-movimento', a.animacoes === false || (a.animacoes == null && reduz));
  ligarSom(a.sons !== false);
  ligarVoz(a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
}

function idiomaInicial() {
  const url = new URLSearchParams(location.search).get('lang');
  if (url === 'pt' || url === 'en') return url;
  const a = E.estado().ajustes.idioma;
  if (a) return a;
  try { const v = localStorage.getItem(CHAVE_IDIOMA); if (v === 'pt' || v === 'en') return v; } catch { /* sem armazenamento */ }
  return /^pt/i.test(navigator.language || '') ? 'pt' : 'en';
}

function trocarIdioma(l) {
  setLang(l);
  E.ajustar('idioma', l);
  try { localStorage.setItem(CHAVE_IDIOMA, l); } catch { /* sem armazenamento */ }
  montarTopo();
  rota();
}

// ---------- estado derivado ----------
const feita = id => E.concluida(id);
const totalFeitas = () => C.ordem.filter(feita).length;
// Uma lição abre quando a anterior foi concluída (a primeira está sempre aberta)
const liberada = id => { const i = C.ordem.indexOf(id); return i <= 0 || feita(C.ordem[i - 1]); };
const proxima = () => C.ordem.find(id => !feita(id)) || null;
const ultimoJogavel = () => C.mundos.filter(m => m.jogavel).at(-1)?.numero || '01';
const mundoDe = id => C.mundos.find(m => m.jogavel && (m.licoes.includes(id) || m.desafio === id));
const rotuloMundo = m => `${t('mundo', { n: m.numero })} · ${tx(m.titulo)}`;

// ---------- topo ----------
const algumSom = () => somLigado() || vozLigada(); // o botão do topo cala tudo; na roda dentada cada um tem o seu
const ICONE_SOM = on => s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true', class: 'ic' },
  s('path', { d: 'M4 9h4l5-4v14l-5-4H4z', fill: 'currentColor' }),
  on ? s('path', { d: 'M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12', fill: 'none', stroke: 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round' })
    : s('path', { d: 'M16 9l5 6M21 9l-5 6', fill: 'none', stroke: 'currentColor', 'stroke-width': 2, 'stroke-linecap': 'round' }));
function montarTopo() {
  const topo = document.getElementById('topo');
  const st = E.estado();
  const btnSom = h('button', { class: 'botao-icone som-btn', type: 'button', 'aria-pressed': String(algumSom()), 'aria-label': t('sons'), title: t('sons'), onclick: () => {
    const v = !algumSom(); ligarSom(v); ligarVoz(v); E.ajustar('sons', v); E.ajustar('somBicho', v); btnSom.setAttribute('aria-pressed', String(v)); limpar(btnSom).append(ICONE_SOM(v)); if (v) som('ok');
  } }, ICONE_SOM(algumSom()));
  limpar(topo).append(h('div', { class: 'envelope topo-linha' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '<'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/', 'aria-label': 'Squirrel.sheet' }, s('svg', { viewBox: '0 0 64 64', class: 'marca-icone', 'aria-hidden': 'true' }, s('use', { href: '#icone-app' })), h('span', { class: 'marca-txt', 'aria-hidden': 'true' }, 'Squirrel', h('b', {}, '.sheet'))),
    h('span', { class: 'nome-arquivo', 'aria-hidden': 'true' }, L('Armazém da Hazel', 'Hazel\'s storehouse'), h('span', {}, '.xlsx')),
    h('div', { class: 'controles' },
      h('span', { class: 'pilula xp-pil', title: 'XP' }, h('b', {}, String(st.xp || 0)), ' XP'),
      h('span', { class: 'pilula seq-pil', title: L('Dias seguidos', 'Day streak') }, s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true', class: 'ic' }, s('path', { d: 'M12 2c1 4 5 6 5 11a5 5 0 0 1-10 0c0-2 1-4 2-5 0 2 1 3 2 3 0-4-1-6 1-9z', fill: 'currentColor' })),
        h('b', {}, String(E.sequencia())), h('span', { class: 'visualmente-oculto' }, L(' dias seguidos', ' day streak'))),
      btnSom,
      h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('ajustes'), title: t('ajustes'), onclick: abrirAjustes },
        s('svg', { viewBox: '0 0 24 24', 'aria-hidden': 'true', class: 'ic' }, s('path', { d: 'M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zM19.4 13a7.5 7.5 0 0 0 0-2l2-1.6-2-3.4-2.4 1a7.6 7.6 0 0 0-1.7-1L15 3.5h-4L10.7 6a7.6 7.6 0 0 0-1.7 1l-2.4-1-2 3.4L6.6 11a7.5 7.5 0 0 0 0 2l-2 1.6 2 3.4 2.4-1c.5.4 1.1.7 1.7 1l.3 2.5h4l.3-2.5c.6-.3 1.2-.6 1.7-1l2.4 1 2-3.4z', fill: 'none', stroke: 'currentColor', 'stroke-width': 1.8, 'stroke-linejoin': 'round' }))),
      botaoConta(),
      h('div', { class: 'idioma', role: 'group', 'aria-label': 'Idioma / Language' },
        ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => trocarIdioma(l) }, l.toUpperCase()))))),
    faixaGuias());
}

// Guias da faixa de opções: a navegação do jogo como as guias do Excel (Página Inicial, Revisão, Caderno...)
function faixaGuias() {
  const tela = ((location.hash || '').match(/^#\/([\w-]+)/) || [])[1] || '';
  const devidas = C ? itensDevidos(C).length : 0;
  const guias = [['', 'inicio', L('Página Inicial', 'Home')], ['revisao', 'revisao', L('Revisão', 'Review')], ['caderno', 'caderno', L('Caderno', 'Notebook')],
    ['colecao', 'colecao', L('Coleção', 'Collection')], ['diagnostico', 'diagnostico', L('Diagnóstico', 'Placement')], ['certificado', 'certificado', L('Certificado', 'Certificate')]];
  return h('nav', { class: 'guias', 'aria-label': L('Guias do jogo', 'Game tabs') }, h('ul', { class: 'envelope guias-lista' }, guias.map(([rota, ic, rot]) =>
    h('li', {}, h('a', { class: 'guia', href: `#/${rota}`, 'aria-current': tela === rota ? 'page' : null }, icone(ic), h('span', {}, rot),
      rota === 'revisao' && devidas ? h('span', { class: 'contagem' }, String(Math.min(devidas, 5)), h('span', { class: 'visualmente-oculto' }, L(' para hoje', ' due today'))) : null)))));
}

function abrirAjustes() {
  const a = E.estado().ajustes;
  const voltar = document.activeElement;
  const caixa = (rotulo, valor, aoMudar) => h('label', { class: 'ajuste' },
    h('input', { type: 'checkbox', checked: valor, onchange: e => { aoMudar(e.target.checked); aplicarAjustes(); montarTopo(); } }), h('span', {}, rotulo));
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { class: 'btn perigo mini', type: 'button', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); anunciar(t('apagado')); fechar(); montarTopo(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagarProgresso'));
  const fechar = () => { dlg.close(); dlg.remove(); if (voltar?.isConnected) voltar.focus?.(); };
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('fechar'), onclick: () => fechar() }, '✕')),
    caixa(L('Sons do jogo', 'Game sounds'), somLigado(), v => { E.ajustar('somBicho', vozLigada()); E.ajustar('sons', v); }),
    caixa(L('Som do bicho', 'Animal sounds'), vozLigada(), v => { E.ajustar('somBicho', v); if (v) { ligarVoz(true); vozDoBicho(); } }),
    caixa(t('textoMaior'), !!a.textoMaior, v => E.ajustar('textoMaior', v)),
    caixa(t('contraste'), !!a.contraste, v => E.ajustar('contraste', v)),
    caixa(t('animacoes'), !document.documentElement.classList.contains('sem-movimento'), v => E.ajustar('animacoes', v)),
    caixa(L('Métricas anônimas', 'Anonymous metrics'), a.metricas !== false, v => E.ajustar('metricas', v)),
    h('p', { class: 'small aj-nota' }, L('Contam, sem nome nem conta, em que passo as pessoas param e que erro mais confunde, para melhorar as lições. Nada do que você digita é enviado. Com “Não rastrear” ligado no navegador, nada sai.', 'They count, with no name or account, where people stop and which mistake confuses most, to improve the lessons. Nothing you type is sent. With “Do Not Track” on in your browser, nothing is sent.')),
    h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

// ---------- início: o jogo inteiro é uma pasta de trabalho do Excel ----------
// Faixa de opções com os grupos (Jornada, Progresso, Revisão, Meta), caixa de nome e barra de fórmulas com a fala da Hazel,
// uma aba por mundo no rodapé (a primeira é o Resumo) e a barra de status com contagem e soma, como no Excel.
// Os mundos que ainda não chegaram são abas protegidas: dá para abrir e ver o que vão ensinar.
const COLS = ['A', 'B', 'C', 'D', 'E'];
let abaAtual = null;

const minutosDe = id => C.licoes[id].minutos || 0;
const statusDe = (id, prox) => feita(id) ? 'feita' : id === prox ? 'proxima' : liberada(id) ? 'livre' : 'trancada';
const ROT_STATUS = { feita: ['✓ Concluída', '✓ Done'], proxima: ['▶ Próxima', '▶ Up next'], livre: ['Liberada', 'Unlocked'], trancada: ['Trancada', 'Locked'] };

// Barra de fórmulas: caixa de nome + fx + a fala da Hazel. O texto "digita" sozinho (fica parado com menos movimento).
function barraFormula() {
  const nome = h('output', { class: 'bf-nome', 'aria-label': L('Caixa de nome', 'Name box') }, 'A1');
  const vivo = h('span', { class: 'bf-txt', 'aria-hidden': 'true' });
  const leitor = h('span', { class: 'visualmente-oculto' });
  const mini = h('span', { class: 'bf-hazel', 'aria-hidden': 'true' }, hazelVivo('no-retrato'));
  mini.firstChild.setAttribute('viewBox', '102 -8 134 134');
  const bloco = h('div', { class: 'barra-formula' }, nome,
    h('span', { class: 'bf-fx', 'aria-hidden': 'true' }, 'fx'), mini,
    h('p', { class: 'bf-fala' }, h('span', { class: 'bf-quem' }, 'Hazel'), vivo, leitor));
  bloco.hazel = mini.firstChild;
  let timer = null;
  bloco.mostrar = (endereco, texto) => {
    nome.textContent = endereco;
    leitor.textContent = texto;
    clearInterval(timer);
    if (document.documentElement.classList.contains('sem-movimento')) { vivo.textContent = texto; return; }
    let i = 0; vivo.textContent = '';
    timer = setInterval(() => { i += 2; vivo.textContent = texto.slice(0, i); if (i >= texto.length) clearInterval(timer); }, 18);
  };
  return bloco;
}

function grupo(rotulo, classe, ...conteudo) {
  return h('section', { class: `fo-grupo ${classe}`, 'aria-label': rotulo }, h('div', { class: 'fo-corpo' }, ...conteudo), h('p', { class: 'fo-rot', 'aria-hidden': 'true' }, rotulo));
}

function faixaOpcoes(prox) {
  const st = E.estado();
  const def = prox ? C.licoes[prox] : null;
  const m = prox ? mundoDe(prox) : null;
  const nv = nivelPorXP(st.xp || 0);
  const feitas = totalFeitas();
  const comecou = feitas > 0 || Object.values(st.licoes).some(l => l.passo > 0);
  const devidas = itensDevidos(C).length;
  const jornada = grupo(L('Jornada', 'Journey'), 'cartao-jornada',
    def ? h('p', { class: 'kicker' }, `${rotuloMundo(m)} · ${def.tipo === 'desafio' ? L('Desafio', 'Challenge') : L(`uns ${def.minutos} min`, `about ${def.minutos} min`)}`) : h('p', { class: 'kicker' }, L(`Mundos 01 a ${ultimoJogavel()} concluídos`, `Worlds 01 to ${ultimoJogavel()} complete`)),
    h('h2', { id: 'jr-t' }, def ? tx(def.titulo) : L('Você chegou ao fim do que já está no ar!', 'You reached the end of what is live!')),
    def ? h('a', { class: 'btn primario', href: `#/licao/${prox}` }, comecou ? L('Continuar a jornada', 'Continue the journey') : L('Começar a jornada', 'Start the journey'))
      : h('a', { class: 'btn primario', href: '#/certificado' }, L('Ver o certificado', 'See the certificate')));
  const progresso = grupo(L('Progresso', 'Progress'), 'fo-progresso',
    h('p', { class: 'fo-nivel' }, h('b', {}, L(`Nível ${nv.nivel}`, `Level ${nv.nivel}`)), ' · ', nomeNivel(nv.nivel)),
    h('div', { class: 'barra-xp', role: 'progressbar', 'aria-label': L('XP até o próximo nível', 'XP to next level'), 'aria-valuemin': '0', 'aria-valuemax': String(nv.faixa), 'aria-valuenow': String(nv.dentro) }, h('i', { style: `width:${Math.round((nv.dentro / nv.faixa) * 100)}%` })),
    h('p', { class: 'small' }, L(`${nv.dentro}/${nv.faixa} XP · ${feitas}/${C.ordem.length} lições`, `${nv.dentro}/${nv.faixa} XP · ${feitas}/${C.ordem.length} lessons`)));
  const revisao = grupo(L('Revisão', 'Review'), 'fo-revisao',
    h('a', { class: 'fo-botao', href: '#/revisao' }, icone('revisao'), h('span', {}, L('Revisão do dia', 'Daily review'), h('small', {}, devidas ? L(`${Math.min(devidas, 5)} para hoje`, `${Math.min(devidas, 5)} due today`) : L('nada vence hoje', 'nothing due today')))),
    h('a', { class: 'fo-botao', href: '#/diagnostico' }, icone('diagnostico'), h('span', {}, L('Já sei um pouco', 'I know a bit'), h('small', {}, L('pular mundos', 'skip worlds')))));
  const meta = grupo(L('Meta', 'Goal'), 'fo-meta', seletorMeta());
  return h('div', { class: 'faixa-opcoes' }, jornada, progresso, revisao, meta);
}

function seletorMeta() {
  const st = E.estado();
  const atual = st.meta?.porSemana || 0;
  const feitos = E.diasNaSemana();
  const nota = h('p', { class: 'small', id: 'meta-nota' });
  const escrever = m => { nota.textContent = m ? L(`${Math.min(feitos, m)} de ${m} dias nesta semana`, `${Math.min(feitos, m)} of ${m} days this week`) : L('Opcional: ninguém cobra.', 'Optional: nobody is counting.'); };
  const sel = h('select', { id: 'meta-semana', 'aria-describedby': 'meta-nota' },
    [0, 1, 2, 3, 5].map(n => h('option', { value: n, selected: n === atual }, n ? L(`${n} ${n === 1 ? 'dia' : 'dias'} por semana`, `${n} ${n === 1 ? 'day' : 'days'} a week`) : L('Sem meta', 'No goal'))));
  sel.addEventListener('change', () => { const m = Number(sel.value); E.definirMeta(m); escrever(m); anunciar(nota.textContent); });
  escrever(atual);
  return h('div', { class: 'fo-meta-campo' }, h('label', { for: 'meta-semana' }, L('Meta semanal', 'Weekly goal')), sel, nota);
}

const ICONES = {
  revisao: 'M4 12a8 8 0 0 1 13.7-5.6L20 4v6h-6l2.3-2.3A6 6 0 1 0 18 12h2a8 8 0 0 1-16 0z',
  diagnostico: 'M5 4h14v2H5zM5 9h9v2H5zM5 14h14v2H5zM5 19h6v2H5zM17 8l2 2 3-4',
  inicio: 'M3 11l9-7 9 7v9h-6v-6H9v6H3z', caderno: 'M5 3h11l3 3v15H5zM8 8h8M8 12h8M8 16h5',
  colecao: 'M12 2l3 6 6 .9-4.5 4.3 1 6.3L12 16.6 6.5 19.5l1-6.3L3 8.9 9 8z', certificado: 'M4 4h16v12H4zM8 20l4-3 4 3M8 9h8M8 12h5',
};
const icone = k => s('svg', { viewBox: '0 0 24 24', class: 'ic', 'aria-hidden': 'true' }, s('path', { d: ICONES[k], fill: 'none', stroke: 'currentColor', 'stroke-width': 1.8, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }));

// Uma linha da planilha do mundo: A Lição · B Tipo · C Minutos · D Situação (formatação condicional) · E Sem erro
function linhaLicao(id, n, prox, bf, endereco) {
  const def = C.licoes[id];
  const est = statusDe(id, prox);
  const lic = E.estado().licoes[id] || {};
  const desafio = def.tipo === 'desafio';
  const titulo = est === 'trancada'
    ? h('span', { class: 'cel-trancada' }, cadeado(), tx(def.titulo), h('span', { class: 'visualmente-oculto' }, L(' (conclua a anterior para abrir)', ' (complete the previous one to unlock)')))
    : h('a', { href: `#/licao/${id}`, class: 'cel-link' }, desafio ? h('span', { class: 'tag-desafio' }, '★ ') : null, tx(def.titulo));
  const falar = () => bf.mostrar(endereco, est === 'trancada' ? L(`"${tx(def.titulo)}" abre quando você concluir a anterior.`, `"${tx(def.titulo)}" opens once you finish the previous one.`) : tx(def.diario));
  titulo.addEventListener?.('focus', falar);
  const tr = h('tr', { class: `lin-${est} ${desafio ? 'lin-desafio' : ''}`, 'data-licao': id },
    h('td', { class: 'num-lin', 'aria-hidden': 'true' }, String(n)),
    h('th', { scope: 'row', class: `cel-a ${est === 'proxima' ? 'celula-ativa' : ''}` }, titulo),
    h('td', { class: 'cel-b col-extra' }, desafio ? L('Desafio', 'Challenge') : L('Lição', 'Lesson')),
    h('td', { class: 'cel-c col-extra num' }, String(def.minutos)),
    h('td', { class: 'cel-d' }, h('span', { class: `fc fc-${est}` }, L(...ROT_STATUS[est]), est === 'feita' && lic.diagnostico ? h('span', { class: 'visualmente-oculto' }, L(' pelo diagnóstico', ' via placement test')) : null)),
    h('td', { class: 'cel-e col-extra' }, lic.concluida && lic.semErro ? h('span', { class: 'estrela', title: L('Sem nenhum erro', 'Not a single mistake') }, '★', h('span', { class: 'visualmente-oculto' }, L(' sem erro', ' no mistakes'))) : ''));
  tr.addEventListener('pointerenter', falar);
  return tr;
}

function cabecalhoColunas(n) {
  return h('tr', { class: 'letras', 'aria-hidden': 'true' }, h('td', { class: 'canto' }), ...COLS.slice(0, n).map((c, i) => h('td', { class: i > 0 && i !== 3 ? 'col-extra' : '' }, c)));
}

function folhaMundo(m, prox, bf) {
  const ids = [...m.licoes, m.desafio];
  const n = ids.filter(feita).length;
  const minutos = ids.reduce((a, id) => a + minutosDe(id), 0);
  const tabela = h('table', { class: 'tabfolha' },
    h('caption', { class: 'visualmente-oculto' }, L(`${rotuloMundo(m)}: lições e situação`, `${rotuloMundo(m)}: lessons and status`)),
    h('thead', {}, cabecalhoColunas(5),
      h('tr', {}, h('td', { class: 'num-lin', 'aria-hidden': 'true' }, '1'),
        h('th', { scope: 'col' }, L('Lição', 'Lesson')), h('th', { scope: 'col', class: 'col-extra' }, L('Tipo', 'Type')),
        h('th', { scope: 'col', class: 'col-extra' }, 'Min'), h('th', { scope: 'col' }, L('Situação', 'Status')), h('th', { scope: 'col', class: 'col-extra' }, L('Sem erro', 'No mistakes')))),
    h('tbody', {}, ids.map((id, k) => linhaLicao(id, k + 2, prox, bf, `A${k + 2}`))),
    h('tfoot', {}, h('tr', { class: 'lin-total' },
      h('td', { class: 'num-lin', 'aria-hidden': 'true' }, String(ids.length + 2)),
      h('th', { scope: 'row' }, L('Total', 'Total')),
      h('td', { class: 'col-extra' }),
      h('td', { class: 'col-extra num', title: `=${L('SOMA', 'SUM')}(C2:C${ids.length + 1})` }, String(minutos)),
      h('td', { title: `=${L('CONT.SE', 'COUNTIF')}(D2:D${ids.length + 1}${L(';', ',')}"✓")` }, L(`${n} de ${ids.length}`, `${n} of ${ids.length}`)),
      h('td', { class: 'col-extra' }))));
  return { corpo: h('div', { class: 'folha-mundo' }, h('p', { class: 'folha-abertura so-largo' }, tx(m.abertura)), tabela), contagem: n, total: ids.length, soma: minutos };
}

function folhaProtegida(m) {
  const tabela = h('table', { class: 'tabfolha protegida' },
    h('caption', { class: 'visualmente-oculto' }, L(`${t('mundo', { n: m.numero })} · ${m.nome}: aulas previstas`, `${t('mundo', { n: m.numero })} · ${m.nome}: planned lessons`)),
    h('thead', {}, cabecalhoColunas(1), h('tr', {}, h('td', { class: 'num-lin', 'aria-hidden': 'true' }, '1'), h('th', { scope: 'col' }, L('Aulas previstas', 'Planned lessons')))),
    h('tbody', {}, (m.aulas || []).map((a, k) => h('tr', {}, h('td', { class: 'num-lin', 'aria-hidden': 'true' }, String(k + 2)), h('td', {}, tx(a))))));
  return { corpo: h('div', { class: 'folha-mundo' },
    h('p', { class: 'aviso-protegida' }, cadeado(), h('b', {}, L('Planilha protegida.', 'Protected sheet.')), ' ', L('Este mundo chega aos poucos. Dá para ver o que ele vai ensinar:', 'This world arrives gradually. You can see what it will teach:')),
    h('p', { class: 'folha-abertura' }, tx(m.competencia)), tabela), contagem: 0, total: (m.aulas || []).length, soma: 0 };
}

function folhaResumo(prox, irPara) {
  const linhas = C.mundos.map((m, k) => {
    const ids = m.jogavel ? [...m.licoes, m.desafio] : [];
    const n = ids.filter(feita).length;
    const pct = ids.length ? Math.round((n / ids.length) * 100) : 0;
    const btn = h('button', { type: 'button', class: 'cel-link', onclick: () => irPara(k + 1, true) }, `${m.numero} · `, h('span', { lang: m.jogavel ? null : 'en' }, m.jogavel ? tx(m.titulo) : m.nome));
    return h('tr', { class: m.jogavel ? '' : 'lin-trancada' },
      h('td', { class: 'num-lin', 'aria-hidden': 'true' }, String(k + 2)),
      h('th', { scope: 'row', class: `cel-a ${prox && ids.includes(prox) ? 'celula-ativa' : ''}` }, btn),
      h('td', { class: 'cel-b' }, m.jogavel
        ? h('span', { class: 'barra-dados', style: `--p:${pct}%` }, h('span', {}, L(`${n} de ${ids.length}`, `${n} of ${ids.length}`)))
        : h('span', { class: 'fc fc-trancada' }, t('emBreve'))));
  });
  return { corpo: h('div', { class: 'folha-mundo' },
    h('p', { class: 'folha-abertura' }, C.mundos.every(m => m.jogavel) ? L('Os 14 mundos do armazém, todos no ar.', 'The storehouse\'s 14 worlds, all live.') : L(`Os 14 mundos do armazém. Do 01 ao ${ultimoJogavel()} já estão no ar; os outros são abas protegidas que abrem aos poucos.`, `The storehouse's 14 worlds. 01 to ${ultimoJogavel()} are live; the others are protected sheets that open gradually.`)),
    h('table', { class: 'tabfolha resumo' },
      h('caption', { class: 'visualmente-oculto' }, L('Resumo dos 14 mundos', 'Summary of the 14 worlds')),
      h('thead', {}, h('tr', { class: 'letras', 'aria-hidden': 'true' }, h('td', { class: 'canto' }), h('td', {}, 'A'), h('td', {}, 'B')),
        h('tr', {}, h('td', { class: 'num-lin', 'aria-hidden': 'true' }, '1'), h('th', { scope: 'col' }, L('Mundo', 'World')), h('th', { scope: 'col' }, L('Progresso', 'Progress')))),
      h('tbody', {}, linhas))), contagem: totalFeitas(), total: C.ordem.length, soma: 0 };
}

function telaInicio() {
  const prox = proxima();
  const bf = barraFormula();
  const cena = armazem(C.mundos, { atual: prox ? mundoDe(prox).numero : null, completa: m => m.jogavel && [...m.licoes, m.desafio].every(feita), abrir: k => { som('clique'); irPara(k + 1); painel.scrollIntoView({ behavior: document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth', block: 'nearest' }); } });
  const hazel = cena.hazel;
  const painel = h('div', { class: 'painel-folha', role: 'tabpanel', id: 'painel-folha' });
  const contagemEl = h('span'), somaEl = h('span');
  const abas = [{ rot: L('Resumo', 'Summary'), resumo: true }, ...C.mundos.map(m => ({ m, rot: m.jogavel ? tx(m.titulo) : m.nome }))];
  const botoes = abas.map((a, k) => h('button', {
    type: 'button', role: 'tab', id: `aba-${k}`, class: `aba ${a.m && !a.m.jogavel ? 'aba-protegida' : ''} ${a.m && a.m.jogavel && [...a.m.licoes, a.m.desafio].every(feita) ? 'aba-completa' : ''}`,
    'aria-controls': 'painel-folha', 'aria-selected': 'false', tabindex: '-1', 'data-mundo': a.m ? a.m.numero : '',
    style: a.m && a.m.jogavel ? `--cor-mundo:${a.m.cor}` : null,
  }, a.m ? h('span', { class: 'aba-n' }, a.m.numero) : null, a.m && !a.m.jogavel ? cadeado() : null, h('span', { class: 'aba-rot', lang: a.m && !a.m.jogavel ? 'en' : null }, a.rot),
    a.m && !a.m.jogavel ? h('span', { class: 'visualmente-oculto' }, L(', em breve', ', coming soon')) : null));
  const irPara = (k, focar = false) => {
    abaAtual = k;
    botoes.forEach((b, i) => { b.setAttribute('aria-selected', String(i === k)); b.tabIndex = i === k ? 0 : -1; });
    const a = abas[k];
    const f = a.resumo ? folhaResumo(prox, irPara) : a.m.jogavel ? folhaMundo(a.m, prox, bf) : folhaProtegida(a.m);
    painel.setAttribute('aria-labelledby', `aba-${k}`);
    painel.tabIndex = a.m && !a.m.jogavel ? 0 : -1;
    limpar(painel).append(f.corpo);
    painel.classList.remove('entra'); void painel.offsetWidth; painel.classList.add('entra');
    contagemEl.textContent = L(`Concluídas: ${f.contagem} de ${f.total}`, `Done: ${f.contagem} of ${f.total}`);
    somaEl.textContent = f.soma ? L(`Soma: ${f.soma} min`, `Sum: ${f.soma} min`) : '';
    const ativa = painel.querySelector('.celula-ativa');
    if (a.resumo) bf.mostrar('Resumo!A1', L('Este é o mapa do armazém. Cada aba lá embaixo é um mundo: clique num nome para abrir a planilha dele.', 'This is the storehouse map. Each tab down below is a world: click a name to open its sheet.'));
    else if (!a.m.jogavel) { bf.mostrar(`${a.m.numero}!A1`, L('Essa aba ainda está protegida. Ela abre quando o mundo chegar.', 'This sheet is still protected. It opens when the world arrives.')); reagir(hazel, 'pensa'); reagir(bf.hazel, 'pensa'); }
    else if (ativa) { const tr = ativa.closest('tr'); bf.mostrar(`${a.m.numero}!A${[...tr.parentNode.children].indexOf(tr) + 2}`, L(`Próxima parada: ${tx(C.licoes[tr.dataset.licao].titulo)}. ${tx(C.licoes[tr.dataset.licao].diario)}`, `Next stop: ${tx(C.licoes[tr.dataset.licao].titulo)}. ${tx(C.licoes[tr.dataset.licao].diario)}`)); reagir(hazel, 'feliz'); reagir(bf.hazel, 'feliz'); }
    else bf.mostrar(`${a.m.numero}!A1`, [...a.m.licoes, a.m.desafio].every(feita) ? L('Aba completa! Todas as lições deste mundo estão feitas.', 'Sheet complete! Every lesson in this world is done.') : tx(a.m.abertura));
    if (focar) botoes[k].focus();
    cena.marcar(k - 1);
    lista.scrollLeft = botoes[k].offsetLeft - lista.offsetLeft - 40;
  };
  botoes.forEach((b, k) => {
    b.addEventListener('click', () => { som('clique'); irPara(k); });
    b.addEventListener('keydown', e => {
      const n = botoes.length;
      const alvo = { ArrowRight: (k + 1) % n, ArrowLeft: (k - 1 + n) % n, Home: 0, End: n - 1 }[e.key];
      if (alvo != null) { e.preventDefault(); irPara(alvo, true); }
    });
  });
  const rolarAbas = d => lista.scrollBy({ left: d * 200, behavior: 'smooth' });
  const lista = h('div', { class: 'abas-lista', role: 'tablist', 'aria-label': L('Mundos (abas da pasta de trabalho)', 'Worlds (workbook sheets)') }, ...botoes);
  const status = h('div', { class: 'barra-status' },
    h('span', { class: 'st-pronto' }, h('i', { 'aria-hidden': 'true' }), L('Pronto', 'Ready')),
    h('span', { class: 'st-calc', 'aria-live': 'polite' }, contagemEl, somaEl),
    h('span', { class: 'st-zoom', role: 'group', 'aria-label': L('Zoom do texto', 'Text zoom') },
      ...[[false, '100%'], [true, '120%']].map(([maior, rot]) => h('button', { type: 'button', 'aria-pressed': String(!!E.estado().ajustes.textoMaior === maior), onclick: () => { E.ajustar('textoMaior', maior); aplicarAjustes(); rota(); } }, rot))));

  limpar(raiz).append(
    h('h1', { class: 'visualmente-oculto', tabindex: '-1' }, L('Squirrel.sheet: curso de Excel grátis', 'Squirrel.sheet: free Excel course')),
    cena.el,
    h('section', { class: 'pasta envelope', 'aria-label': L('Pasta de trabalho do armazém', 'Storehouse workbook') },
      faixaOpcoes(prox),
      cursoCompleto(C) ? h('a', { class: 'faixa-cert', href: '#/certificado' }, L('Você concluiu todos os mundos no ar! Ver e emitir o certificado', 'You completed every live world! View and issue the certificate')) : null,
      bf,
      h('div', { class: 'area-folha' }, painel),
      h('div', { class: 'abas' },
        h('button', { type: 'button', class: 'abas-rolar', 'aria-label': L('Abas anteriores', 'Previous sheets'), onclick: () => rolarAbas(-1) }, '◀'),
        h('button', { type: 'button', class: 'abas-rolar', 'aria-label': L('Próximas abas', 'Next sheets'), onclick: () => rolarAbas(1) }, '▶'),
        lista),
      status),
    rodape());
  const inicial = abaAtual ?? (prox ? C.mundos.indexOf(mundoDe(prox)) + 1 : 0);
  irPara(inicial);
  andarNoMapa(cena.anda, cena.lugares, prox && mundoDe(prox).numero);
}

const glifo = m => s('svg', { class: 'mundo-glifo', viewBox: '0 0 32 32', 'aria-hidden': 'true' }, s('use', { href: `#g${m.numero}` }));

function rodape() {
  return h('footer', { class: 'rodape-jogo envelope' },
    h('p', {}, L('Squirrel.sheet faz parte da Code Fauna: jogos gratuitos e open source para aprender tecnologia.', 'Squirrel.sheet is part of Code Fauna: free, open-source games to learn technology.')),
    h('p', { class: 'rodape-links' },
      h('a', { href: 'ementa/' }, L('Ementa completa', 'Full syllabus')), ' · ',
      h('a', { href: '/code-fauna/privacidade/' + L('', '#en') }, L('Privacidade', 'Privacy')), ' · ',
      h('a', { href: '/code-fauna/termos/' + L('', '#en') }, L('Termos de uso', 'Terms of use')), ' · ',
      h('a', { href: 'https://github.com/YUCAVALCANTE/squirrel-sheet' }, 'GitHub')));
}

// ---------- caderno de conceitos ----------
function telaCaderno() {
  const st = E.estado();
  const cal = calibracao(st.previsoes || []);
  const nomes = [t('certeza1'), t('certeza2'), t('certeza3')];
  const blocos = C.mundos.filter(m => m.jogavel).map(m => {
    const ids = [...m.licoes, m.desafio];
    const termos = ids.filter(feita).flatMap(id => (C.licoes[id].cartoes || []).filter(c => c.termo).map(c => c.termo));
    const regras = ids.filter(feita).map(id => C.licoes[id].diario).filter(Boolean);
    return h('section', { class: 'caderno-mundo', style: `--cor-mundo:${m.cor}` },
      h('h2', {}, glifo(m), rotuloMundo(m)),
      termos.length ? h('dl', { class: 'termos' }, termos.flatMap(tm => [h('dt', {}, tx(tm.termo)), h('dd', {}, tx(tm.def))]))
        : h('p', { class: 'vazio-txt' }, L('Página em branco: conclua uma lição deste mundo para as palavras aparecerem aqui.', 'Blank page: complete a lesson in this world for its words to show up here.')),
      regras.length ? h('ul', { class: 'regras' }, regras.map(r => rico(r, 'li'))) : null);
  });
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
    h('h1', { tabindex: '-1' }, L('Caderno de conceitos', 'Concept notebook')),
    h('p', { class: 'lead' }, L('As palavras e as regras de cada lição concluída, para consultar quando quiser.', 'The words and rules from each completed lesson, to look up whenever you like.')),
    ...blocos,
    h('section', { class: 'cartao calibracao', 'aria-labelledby': 'cal-t' },
      h('h2', { id: 'cal-t' }, L('Suas previsões', 'Your predictions')),
      cal.total ? h('table', { class: 'tab-dados tab-mini' },
        h('caption', {}, L('Acertos por grau de certeza', 'Hits by level of confidence')),
        h('thead', {}, h('tr', {}, [L('Certeza', 'Confidence'), L('Previsões', 'Predictions'), L('Certas', 'Right')].map(c => h('th', { scope: 'col' }, c)))),
        h('tbody', {}, cal.niveis.map((n, k) => h('tr', {}, h('th', { scope: 'row' }, nomes[k]), h('td', { class: 'num' }, n.total), h('td', { class: 'num' }, n.certas)))))
        : h('p', { class: 'vazio-txt' }, L('Antes de cada bancada você faz uma previsão. Aqui aparece o quanto a sua certeza combina com os acertos.', 'Before each bench you make a prediction. This is where you see how well your confidence matches your hits.')),
      cal.surpresas ? h('p', { class: 'small' }, L(`Surpresas que ensinaram (tinha certeza e não era): ${cal.surpresas}.`, `Surprises that taught you (sure, but it wasn't so): ${cal.surpresas}.`)) : null)));
}

function telaColecao() {
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
    h('h1', { tabindex: '-1' }, L('Coleção', 'Collection')),
    secaoConquistas(C, E.estado())));
}

// ---------- diagnóstico "Já sei um pouco" ----------
// Escolha até onde pular: duas perguntas de cada mundo anterior. Acertando 3 de cada 4, os mundos anteriores ficam concluídos.
function telaDiagnostico(alvo) {
  const jog = C.mundos.filter(m => m.jogavel);
  const k = jog.findIndex(m => m.numero === alvo);
  if (k <= 0) {
    limpar(raiz).append(h('article', { class: 'pagina envelope' },
      h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
      h('h1', { tabindex: '-1' }, L('Já sei um pouco', 'I know a bit')),
      h('p', { class: 'lead' }, L('Se você já usa planilhas, pode pular mundos. Responda duas perguntas de cada mundo anterior; acertando 3 de cada 4, eles ficam concluídos e você começa direto no mundo escolhido.', 'If you already use spreadsheets, you can skip worlds. Answer two questions from each earlier world; get 3 out of every 4 right and they are marked complete, so you start straight in the chosen world.')),
      h('ul', { class: 'diag-lista' }, jog.slice(1).map(m => h('li', {}, h('a', { class: 'diag-op', href: `#/diagnostico/${m.numero}` }, glifo(m),
        h('span', {}, h('b', {}, L(`Começar no ${rotuloMundo(m)}`, `Start at ${rotuloMundo(m)}`)), h('span', { class: 'small' }, L(`${(jog.indexOf(m)) * 2} perguntas`, `${jog.indexOf(m) * 2} questions`))))))),
      h('p', { class: 'small' }, L('Errou? Sem problema: nada se perde, e você começa do Mundo 01 com tudo liberado em ordem.', 'Missed some? No problem: nothing is lost, and you start from World 01 in order.'))));
    return null;
  }
  const exs = jog.slice(0, k).flatMap(m => m.licoes.slice(0, 2).map(id => {
    const d = C.licoes[id];
    const ex = (d.exercicios || []).find(e => ['escolha', 'numero'].includes(e.tipo));
    return ex ? { ...ex, _origem: d.titulo, quem: ex.quem || d.quem, pistas: [] } : null;
  })).filter(Boolean);
  let certas = 0;
  return abrirLicao({ id: 'diagnostico', tipo: 'revisao', titulo: { pt: 'Diagnóstico', en: 'Placement test' }, exercicios: exs }, raiz, {
    C, mundo: L('Diagnóstico', 'Placement test'), aoSair: () => { location.hash = '#/'; },
    revisao: {
      aoResponder: (ex, ok) => { if (ok) certas++; },
      aoFim: ({ palco, botao }) => {
        const passou = certas >= Math.ceil(exs.length * 0.75);
        if (passou) {
          const ids = jog.slice(0, k).flatMap(m => [...m.licoes, m.desafio]);
          E.liberarPorDiagnostico(ids, alvo);
          E.ganharXP(10);
        }
        limpar(palco).append(h('section', { class: 'fim-licao' },
          h('p', { class: 'kicker' }, L('Diagnóstico', 'Placement test')),
          h('h2', { tabindex: '-1' }, L(`Você acertou ${certas} de ${exs.length}`, `You got ${certas} of ${exs.length}`)),
          h('p', {}, passou ? L(`Mundos anteriores concluídos. Você começa no Mundo ${alvo}. Se quiser, as lições puladas continuam abertas para rever.`, `Earlier worlds marked complete. You start at World ${alvo}. The skipped lessons stay open if you want to revisit them.`)
            : L('Ainda não deu para pular, e tudo bem: começar do Mundo 01 vai ser rápido para você. As primeiras lições levam poucos minutos.', 'Not enough to skip yet, and that is fine: starting from World 01 will be quick for you. The first lessons take just a few minutes.'))));
        palco.querySelector('h2').focus();
        som(passou ? 'fim' : 'passo');
        botao(passou ? L('Ir para o mapa', 'Go to the map') : L('Começar do Mundo 01', 'Start from World 01'), () => { location.hash = passou ? '#/' : `#/licao/${C.ordem[0]}`; });
      },
    },
  });
}

// ---------- rotas ----------
function rota() {
  encerrarTela?.(); encerrarTela = null;
  document.body.classList.remove('em-foco');
  montarTopo();
  const [, tela, id] = (location.hash || '').match(/^#\/([\w-]+)(?:\/([\w-]+))?/) || [];
  document.title = t('titulo');
  const voltar = () => { location.hash = '#/'; };
  if (tela === 'licao' && C.licoes[id]) {
    if (!liberada(id)) { aindaFechada(); location.replace('#/'); return; }
    const def = C.licoes[id], m = mundoDe(id);
    const i = C.ordem.indexOf(id), prox = C.ordem[i + 1];
    document.title = `${tx(def.titulo)} · Squirrel.sheet`;
    encerrarTela = abrirLicao(def, raiz, { C, mundo: tx(m.titulo), numero: m.numero, aoSair: () => { montarTopo(); voltar(); }, proxima: prox ? () => { montarTopo(); location.hash = `#/licao/${prox}`; } : null });
  } else if (tela === 'revisao') {
    document.title = `${L('Revisão', 'Review')} · Squirrel.sheet`;
    encerrarTela = telaRevisao(C, raiz, { aoSair: () => { montarTopo(); voltar(); } });
  } else if (tela === 'diagnostico') {
    document.title = `${L('Diagnóstico', 'Placement test')} · Squirrel.sheet`;
    encerrarTela = telaDiagnostico(id);
  } else if (tela === 'caderno') {
    document.title = `${L('Caderno de conceitos', 'Concept notebook')} · Squirrel.sheet`;
    telaCaderno();
  } else if (tela === 'colecao') {
    document.title = `${L('Coleção', 'Collection')} · Squirrel.sheet`;
    telaColecao();
  } else if (tela === 'certificado') {
    document.title = `${L('Certificado', 'Certificate')} · Squirrel.sheet`;
    telaCertificado(C, raiz);
  } else telaInicio();
  const foco = raiz.querySelector('h1');
  if (foco) foco.focus({ preventScroll: true });
  scrollTo(0, 0);
}

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial());
  aplicarAjustes();
  montarTopo();
  try { C = await carregarConteudo(); }
  catch { limpar(raiz).append(h('div', { class: 'envelope vazio' }, h('p', {}, t('erroCarregar')), h('button', { class: 'btn primario', type: 'button', onclick: () => location.reload() }, L('Tentar de novo', 'Try again')))); return; }
  addEventListener('hashchange', rota);
  rota();
  iniciarMetricas();
  const aoMudarConta = () => {
    montarTopo();
    const tela = (location.hash.match(/^#\/([\w-]+)/) || [])[1];
    if (!['licao', 'revisao', 'diagnostico'].includes(tela)) rota();
  };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();

// Squirrel.sheet: o motor de fórmulas da planilha do jogo (sem DOM, roda no navegador e no Node).
// Uma planilha pequena de verdade: referências relativas e absolutas ($A$1), intervalos (A1:B3), operadores
// com a precedência do Excel e do Google Planilhas, e as funções dos mundos 01 a 04, com nome em português
// (SOMA, MÉDIA, SE) e em inglês (SUM, AVERAGE, IF). As duas formas valem nos dois idiomas.
// Separadores: em português, ";" separa argumentos e "," é a vírgula decimal; em inglês, "," ou ";" separam e "." é decimal.
// Não alega compatibilidade total: é um subconjunto pensado para ensinar.

export const ERROS = {
  div0: { pt: '#DIV/0!', en: '#DIV/0!' },
  nome: { pt: '#NOME?', en: '#NAME?' },
  valor: { pt: '#VALOR!', en: '#VALUE!' },
  ref: { pt: '#REF!', en: '#REF!' },
  na: { pt: '#N/D', en: '#N/A' },
};
const erro = tipo => ({ erro: tipo });
export const ehErro = v => v != null && typeof v === 'object' && 'erro' in v;

// ---------- endereços ----------
export const letra = c => { let s = ''; c++; while (c > 0) { const r = (c - 1) % 26; s = String.fromCharCode(65 + r) + s; c = Math.floor((c - 1) / 26); } return s; };
export const coluna = l => [...l.toUpperCase()].reduce((n, ch) => n * 26 + ch.charCodeAt(0) - 64, 0) - 1;
export function endereco(a) {
  const m = /^(\$?)([A-Za-z]{1,2})(\$?)(\d{1,3})$/.exec(a);
  if (!m) return null;
  return { c: coluna(m[2]), l: Number(m[4]) - 1, absC: !!m[1], absL: !!m[3] };
}
export const nomeCelula = (c, l) => `${letra(c)}${l + 1}`;
export function celulasDoIntervalo(intervalo) {
  const [a, b = a] = intervalo.split(':');
  const p = endereco(a), q = endereco(b);
  const out = [];
  for (let l = Math.min(p.l, q.l); l <= Math.max(p.l, q.l); l++) for (let c = Math.min(p.c, q.c); c <= Math.max(p.c, q.c); c++) out.push(nomeCelula(c, l));
  return out;
}

// ---------- funções: nome canônico (inglês) e apelidos em português ----------
const APELIDOS = {
  SOMA: 'SUM', 'MÉDIA': 'AVERAGE', MEDIA: 'AVERAGE', 'MÍNIMO': 'MIN', MINIMO: 'MIN', 'MÁXIMO': 'MAX', MAXIMO: 'MAX',
  'CONT.NÚM': 'COUNT', 'CONT.NUM': 'COUNT', 'CONT.VALORES': 'COUNTA', ARRED: 'ROUND', SE: 'IF', E: 'AND', OU: 'OR',
  'NÃO': 'NOT', NAO: 'NOT', SEERRO: 'IFERROR', VERDADEIRO: 'TRUE', FALSO: 'FALSE', MULT: 'PRODUCT',
};
const NOME_PT = { SUM: 'SOMA', AVERAGE: 'MÉDIA', MIN: 'MÍNIMO', MAX: 'MÁXIMO', COUNT: 'CONT.NÚM', COUNTA: 'CONT.VALORES', ROUND: 'ARRED', IF: 'SE', AND: 'E', OR: 'OU', NOT: 'NÃO', IFERROR: 'SEERRO', TRUE: 'VERDADEIRO', FALSE: 'FALSO', PRODUCT: 'MULT', ABS: 'ABS' };
export const canonico = nome => { const n = nome.toUpperCase(); return APELIDOS[n] || n; };
export const nomeFuncao = (canon, lang) => (lang === 'pt' ? NOME_PT[canon] || canon : canon);

// ---------- números ----------
export function lerNumero(txt, lang = 'pt') {
  let s = String(txt).trim();
  if (!s) return null;
  let pct = false;
  if (s.endsWith('%')) { pct = true; s = s.slice(0, -1).trim(); }
  s = s.replace(/^R\$\s?|^\$\s?/, '');
  if (lang === 'pt') { if (/^-?\d{1,3}(\.\d{3})+(,\d+)?$/.test(s)) s = s.replace(/\./g, ''); s = s.replace(',', '.'); }
  else if (/^-?\d{1,3}(,\d{3})+(\.\d+)?$/.test(s)) s = s.replace(/,/g, '');
  if (!/^-?(\d+\.?\d*|\.\d+)$/.test(s)) return null;
  const n = Number(s);
  return pct ? n / 100 : n;
}
export function fmtNumero(n, lang = 'pt') {
  if (!Number.isFinite(n)) return ERROS.valor[lang];
  let r = Math.abs(n) >= 1e15 || (Math.abs(n) < 1e-9 && n !== 0) ? n.toExponential(4) : String(Number(n.toPrecision(12)));
  if (lang === 'pt') r = r.replace('.', ',');
  return r;
}
export function mostrar(v, lang = 'pt') {
  if (v == null || v === '') return '';
  if (ehErro(v)) return ERROS[v.erro][lang];
  if (typeof v === 'boolean') return lang === 'pt' ? (v ? 'VERDADEIRO' : 'FALSO') : (v ? 'TRUE' : 'FALSE');
  if (typeof v === 'number') return fmtNumero(v, lang);
  return String(v);
}

// ---------- análise léxica ----------
// Tokens: num, str, ref (A1, $B$2), int (A1:B3), fn (nome seguido de "("), nome (palavra solta: VERDADEIRO), op, abre, fecha, sep
export function tokens(f, lang = 'pt') {
  const out = [];
  let i = 0;
  const s = f;
  while (i < s.length) {
    const ch = s[i];
    if (/\s/.test(ch)) { i++; continue; }
    if (ch === '"') {
      let j = i + 1, txt = '';
      while (j < s.length) { if (s[j] === '"') { if (s[j + 1] === '"') { txt += '"'; j += 2; continue; } break; } txt += s[j++]; }
      if (j >= s.length) throw new ErroSintaxe('aspas');
      out.push({ t: 'str', v: txt }); i = j + 1; continue;
    }
    const dec = lang === 'pt' ? ',' : '.';
    const reNum = lang === 'pt' ? /^\d+(,\d+)?|^,\d+/ : /^\d+(\.\d+)?|^\.\d+/;
    const mr = /^(\$?[A-Za-z]{1,2}\$?\d{1,3})(:(\$?[A-Za-z]{1,2}\$?\d{1,3}))?(?![A-Za-z0-9_.(])/.exec(s.slice(i));
    if (mr) {
      out.push(mr[2] ? { t: 'int', v: `${mr[1]}:${mr[3]}`.toUpperCase() } : { t: 'ref', v: mr[1].toUpperCase() });
      i += mr[0].length; continue;
    }
    const mn = reNum.exec(s.slice(i));
    if (mn && (/\d/.test(ch) || (ch === dec && /\d/.test(s[i + 1] || '')))) {
      out.push({ t: 'num', v: Number(mn[0].replace(',', '.')) }); i += mn[0].length; continue;
    }
    const mw = /^[A-Za-zÀ-ÿ_][A-Za-zÀ-ÿ0-9_.]*/.exec(s.slice(i));
    if (mw) {
      const j = i + mw[0].length;
      let k = j; while (/\s/.test(s[k] || '')) k++;
      out.push({ t: s[k] === '(' ? 'fn' : 'nome', v: mw[0] }); i = j; continue;
    }
    if (s.startsWith('#REF!', i)) { out.push({ t: 'refRuim' }); i += 5; continue; }
    const dois = s.slice(i, i + 2);
    if (['<>', '<=', '>='].includes(dois)) { out.push({ t: 'op', v: dois }); i += 2; continue; }
    if ('+-*/^&=<>%'.includes(ch)) { out.push({ t: 'op', v: ch }); i++; continue; }
    if (ch === '(') { out.push({ t: 'abre' }); i++; continue; }
    if (ch === ')') { out.push({ t: 'fecha' }); i++; continue; }
    if (ch === ';' || (ch === ',' && lang !== 'pt')) { out.push({ t: 'sep' }); i++; continue; }
    if (ch === ',' && lang === 'pt') throw new ErroSintaxe('virgula');
    throw new ErroSintaxe('caractere', ch);
  }
  return out;
}
export class ErroSintaxe extends Error { constructor(motivo, detalhe) { super(motivo); this.motivo = motivo; this.detalhe = detalhe; } }

// ---------- análise sintática (árvore) ----------
// comparação < concatenação (&) < soma/subtração < multiplicação/divisão < potência (^) < sinal (−) < porcentagem (%)
export function analisar(f, lang = 'pt') {
  const tk = tokens(f, lang);
  let p = 0;
  const olha = () => tk[p];
  const ehOp = (...ops) => olha()?.t === 'op' && ops.includes(olha().v);
  function binario(prox, ops) {
    return () => {
      let a = prox();
      while (ehOp(...ops)) { const op = tk[p++].v; a = { k: 'bin', op, a, b: prox() }; }
      return a;
    };
  }
  function unario() {
    if (ehOp('-', '+')) { const op = tk[p++].v; return { k: 'un', op, a: unario() }; }
    return pct();
  }
  function pct() {
    let a = atomo();
    while (ehOp('%')) { p++; a = { k: 'pct', a }; }
    return a;
  }
  const pot = () => { let a = unario(); while (ehOp('^')) { p++; a = { k: 'bin', op: '^', a, b: unario() }; } return a; };
  const mult = binario(pot, ['*', '/']);
  const soma = binario(mult, ['+', '-']);
  const conc = binario(soma, ['&']);
  const comp = binario(conc, ['=', '<>', '<', '>', '<=', '>=']);
  function atomo() {
    const x = tk[p++];
    if (!x) throw new ErroSintaxe('fim');
    if (x.t === 'num') return { k: 'num', v: x.v };
    if (x.t === 'str') return { k: 'str', v: x.v };
    if (x.t === 'ref') return { k: 'ref', v: x.v };
    if (x.t === 'int') return { k: 'int', v: x.v };
    if (x.t === 'refRuim') return { k: 'refRuim' };
    if (x.t === 'nome') {
      const c = canonico(x.v);
      if (c === 'TRUE') return { k: 'bool', v: true };
      if (c === 'FALSE') return { k: 'bool', v: false };
      return { k: 'nomeRuim', v: x.v };
    }
    if (x.t === 'abre') { const e = comp(); if (olha()?.t !== 'fecha') throw new ErroSintaxe('parenteses'); p++; return e; }
    if (x.t === 'fn') {
      p++; // "("
      const args = [];
      if (olha()?.t === 'fecha') { p++; return { k: 'fn', nome: x.v, args }; }
      for (;;) {
        args.push(olha()?.t === 'sep' || olha()?.t === 'fecha' ? { k: 'vazio' } : comp());
        if (olha()?.t === 'sep') { p++; continue; }
        if (olha()?.t === 'fecha') { p++; break; }
        throw new ErroSintaxe('parenteses');
      }
      return { k: 'fn', nome: x.v, args };
    }
    throw new ErroSintaxe('inesperado', x.v || x.t);
  }
  if (!tk.length) throw new ErroSintaxe('vazia');
  const arv = comp();
  if (p < tk.length) throw new ErroSintaxe(tk[p].t === 'fecha' ? 'parenteses' : 'sobra');
  return arv;
}

// ---------- avaliação ----------
const paraNumero = v => {
  if (ehErro(v)) return v;
  if (v == null || v === '') return 0;
  if (typeof v === 'number') return v;
  if (typeof v === 'boolean') return v ? 1 : 0;
  const n = lerNumero(v, 'pt') ?? lerNumero(v, 'en');
  return n == null ? erro('valor') : n;
};
const paraTexto = (v, lang) => (v == null ? '' : typeof v === 'number' ? fmtNumero(v, lang) : typeof v === 'boolean' ? mostrar(v, lang) : String(v));
const paraBool = v => {
  if (ehErro(v)) return v;
  if (typeof v === 'boolean') return v;
  if (v == null || v === '') return false;
  if (typeof v === 'number') return v !== 0;
  const c = canonico(String(v));
  if (c === 'TRUE') return true;
  if (c === 'FALSE') return false;
  return erro('valor');
};
function comparar(a, b) {
  const tipo = v => (typeof v === 'number' ? 0 : typeof v === 'string' ? 1 : 2);
  if (a == null || a === '') a = typeof b === 'string' ? '' : 0;
  if (b == null || b === '') b = typeof a === 'string' ? '' : 0;
  if (tipo(a) !== tipo(b)) return tipo(a) - tipo(b);
  if (typeof a === 'string') { const x = a.toLowerCase(), y = b.toLowerCase(); return x < y ? -1 : x > y ? 1 : 0; }
  return a < b ? -1 : a > b ? 1 : 0;
}

// Achata os argumentos de SOMA, MÉDIA etc.: intervalos ignoram texto, vazio e lógicos (como no Excel)
function numerosDe(args, ctx) {
  const out = [];
  for (const a of args) {
    if (a.k === 'int' || a.k === 'ref') {
      const vs = a.k === 'int' ? celulasDoIntervalo(a.v).map(c => ctx.valor(c)) : [ctx.valor(a.v)];
      for (const v of vs) { if (ehErro(v)) return v; if (typeof v === 'number') out.push(v); }
    } else {
      const v = paraNumero(av(a, ctx));
      if (ehErro(v)) return v;
      out.push(v);
    }
  }
  return out;
}
const FUNCOES = {
  SUM: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.reduce((s, x) => s + x, 0); },
  PRODUCT: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.reduce((s, x) => s * x, 1); },
  AVERAGE: (args, ctx) => { const n = numerosDe(args, ctx); if (ehErro(n)) return n; return n.length ? n.reduce((s, x) => s + x, 0) / n.length : erro('div0'); },
  MIN: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.length ? Math.min(...n) : 0; },
  MAX: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.length ? Math.max(...n) : 0; },
  COUNT: (args, ctx) => args.reduce((s, a) => s + (a.k === 'int' ? celulasDoIntervalo(a.v).map(c => ctx.valor(c)) : [a.k === 'ref' ? ctx.valor(a.v) : av(a, ctx)]).filter(v => typeof v === 'number').length, 0),
  COUNTA: (args, ctx) => args.reduce((s, a) => s + (a.k === 'int' ? celulasDoIntervalo(a.v).map(c => ctx.valor(c)) : [a.k === 'ref' ? ctx.valor(a.v) : av(a, ctx)]).filter(v => v != null && v !== '').length, 0),
  ABS: (args, ctx) => { if (args.length !== 1) return erro('valor'); const n = paraNumero(av(args[0], ctx)); return ehErro(n) ? n : Math.abs(n); },
  ROUND: (args, ctx) => {
    if (args.length !== 2) return erro('valor');
    const n = paraNumero(av(args[0], ctx)), d = paraNumero(av(args[1], ctx));
    if (ehErro(n)) return n; if (ehErro(d)) return d;
    const f = 10 ** Math.trunc(d);
    return Math.sign(n) * Math.round(Math.abs(n) * f + 1e-9) / f;
  },
  IF: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const c = paraBool(av(args[0], ctx));
    if (ehErro(c)) return c;
    if (c) return args[1].k === 'vazio' ? 0 : av(args[1], ctx);
    return args.length === 3 ? (args[2].k === 'vazio' ? 0 : av(args[2], ctx)) : false;
  },
  AND: (args, ctx) => { if (!args.length) return erro('valor'); let r = true; for (const a of args) { const b = paraBool(av(a, ctx)); if (ehErro(b)) return b; r = r && b; } return r; },
  OR: (args, ctx) => { if (!args.length) return erro('valor'); let r = false; for (const a of args) { const b = paraBool(av(a, ctx)); if (ehErro(b)) return b; r = r || b; } return r; },
  NOT: (args, ctx) => { if (args.length !== 1) return erro('valor'); const b = paraBool(av(args[0], ctx)); return ehErro(b) ? b : !b; },
  IFERROR: (args, ctx) => { if (args.length !== 2) return erro('valor'); const v = av(args[0], ctx); return ehErro(v) ? av(args[1], ctx) : v; },
  TRUE: () => true,
  FALSE: () => false,
};
export const funcoesConhecidas = Object.keys(FUNCOES);

function av(n, ctx) {
  switch (n.k) {
    case 'num': return n.v;
    case 'str': return n.v;
    case 'bool': return n.v;
    case 'vazio': return '';
    case 'nomeRuim': return erro('nome');
    case 'refRuim': return erro('ref');
    case 'ref': { const e = endereco(n.v); if (!e || e.c >= ctx.cols || e.l >= ctx.linhas) return erro('ref'); const v = ctx.valor(n.v.replace(/\$/g, '')); return v === '' || v == null ? 0 : v; }
    case 'int': return erro('valor');
    case 'pct': { const v = paraNumero(av(n.a, ctx)); return ehErro(v) ? v : v / 100; }
    case 'un': { const v = paraNumero(av(n.a, ctx)); return ehErro(v) ? v : n.op === '-' ? -v : v; }
    case 'fn': {
      const fn = FUNCOES[canonico(n.nome)];
      if (!fn) return erro('nome');
      const args = n.args.map(a => (a.k === 'ref' ? { ...a, v: a.v.replace(/\$/g, '') } : a.k === 'int' ? { ...a, v: a.v.replace(/\$/g, '') } : a));
      return fn(args, ctx);
    }
    case 'bin': {
      const a = av(n.a, ctx), b = av(n.b, ctx);
      if (ehErro(a)) return a; if (ehErro(b)) return b;
      if (n.op === '&') return paraTexto(a, ctx.lang) + paraTexto(b, ctx.lang);
      if (['=', '<>', '<', '>', '<=', '>='].includes(n.op)) {
        const c = comparar(a, b);
        return { '=': c === 0, '<>': c !== 0, '<': c < 0, '>': c > 0, '<=': c <= 0, '>=': c >= 0 }[n.op];
      }
      const x = paraNumero(a), y = paraNumero(b);
      if (ehErro(x)) return x; if (ehErro(y)) return y;
      if (n.op === '+') return x + y;
      if (n.op === '-') return x - y;
      if (n.op === '*') return x * y;
      if (n.op === '/') return y === 0 ? erro('div0') : x / y;
      if (n.op === '^') return x ** y;
      return erro('valor');
    }
    default: return erro('valor');
  }
}

// ---------- a planilha ----------
// celulas: { A1: 'texto ou número ou =fórmula' }. Fórmulas sempre gravadas no formato português (canônico do conteúdo).
export function lerLiteral(bruto, lang = 'pt') {
  if (bruto == null) return '';
  if (typeof bruto === 'number' || typeof bruto === 'boolean') return bruto;
  const s = String(bruto);
  if (!s.trim()) return '';
  const n = lerNumero(s, lang);
  if (n != null) return n;
  const c = canonico(s.trim());
  if (c === 'TRUE') return true;
  if (c === 'FALSE') return false;
  return s;
}

export function calcular(celulas, { cols = 26, linhas = 99, lang = 'pt' } = {}) {
  const memo = {}, pilha = new Set();
  const ctx = {
    cols, linhas, lang,
    valor(nome) {
      if (nome in memo) return memo[nome];
      const bruto = celulas[nome];
      if (typeof bruto === 'string' && bruto.trim().startsWith('=')) {
        if (pilha.has(nome)) return erro('ref'); // referência circular
        pilha.add(nome);
        let v;
        try { v = av(analisar(bruto.trim().slice(1), 'pt'), ctx); } catch { v = erro('nome'); }
        if (typeof v === 'number' && !Number.isFinite(v)) v = erro('valor');
        pilha.delete(nome);
        return (memo[nome] = v);
      }
      return (memo[nome] = lerLiteral(bruto, 'pt'));
    },
  };
  const out = {};
  for (let l = 0; l < linhas; l++) for (let c = 0; c < cols; c++) { const k = nomeCelula(c, l); if (k in celulas) out[k] = ctx.valor(k); }
  out.__valor = k => ctx.valor(k);
  return out;
}

// ---------- tradução de fórmulas entre os idiomas ----------
function emitir(tk, lang, compacto = false) {
  const txt = tk.map((x, i) => {
    const ant = tk[i - 1];
    switch (x.t) {
      case 'num': return lang === 'pt' ? String(x.v).replace('.', ',') : String(x.v);
      case 'str': return `"${x.v.replace(/"/g, '""')}"`;
      case 'fn': case 'nome': { const c = canonico(x.v); return (FUNCOES[c] || NOME_PT[c]) ? nomeFuncao(c, lang) : x.v; }
      case 'sep': return compacto ? ';' : lang === 'pt' ? '; ' : ', ';
      case 'abre': return '(';
      case 'fecha': return ')';
      case 'refRuim': return '#REF!';
      case 'op': return !compacto && x.v === '&' && ant ? ' & ' : x.v;
      default: return x.v;
    }
  }).join('');
  return txt;
}
// Fórmula gravada (português) → como a pessoa vê no idioma atual
export function traduzir(formula, lang) {
  if (typeof formula !== 'string' || !formula.trim().startsWith('=')) return formula;
  try { return '=' + emitir(tokens(formula.trim().slice(1), 'pt'), lang); } catch { return formula; }
}
// O que a pessoa digitou (no idioma atual) → formato gravado (português). Lança ErroSintaxe se não der para ler.
export function normalizar(digitado, lang) {
  const s = String(digitado).trim();
  if (!s.startsWith('=')) return s;
  const corpo = s.slice(1);
  const tk = tokens(corpo, lang);
  const pt = emitir(tk, 'pt', true);
  analisar(pt, 'pt'); // confere a sintaxe
  return '=' + pt;
}

// ---------- copiar e colar: as referências relativas andam junto, as com $ ficam ----------
export function deslocar(formula, dl, dc, { cols = 26, linhas = 99 } = {}) {
  if (typeof formula !== 'string' || !formula.trim().startsWith('=')) return formula;
  const mover = a => {
    const e = endereco(a);
    const c = e.absC ? e.c : e.c + dc, l = e.absL ? e.l : e.l + dl;
    if (c < 0 || l < 0 || c >= cols || l >= linhas) return null;
    return `${e.absC ? '$' : ''}${letra(c)}${e.absL ? '$' : ''}${l + 1}`;
  };
  const tk = tokens(formula.trim().slice(1), 'pt');
  for (const x of tk) {
    if (x.t === 'ref') { const r = mover(x.v); if (r) x.v = r; else x.t = 'refRuim'; }
    if (x.t === 'int') { const [a, b] = x.v.split(':').map(mover); if (a && b) x.v = `${a}:${b}`; else x.t = 'refRuim'; }
  }
  return '=' + emitir(tk, 'pt', true);
}

// ---------- o que a fórmula usa (para conferir e dar retorno) ----------
export function inspecionar(formula) {
  const info = { formula: false, funcoes: [], numeros: [], refs: [], absolutas: 0 };
  if (typeof formula !== 'string' || !formula.trim().startsWith('=')) return info;
  info.formula = true;
  try {
    for (const x of tokens(formula.trim().slice(1), 'pt')) {
      if (x.t === 'fn') info.funcoes.push(canonico(x.v));
      if (x.t === 'num') info.numeros.push(x.v);
      if (x.t === 'ref' || x.t === 'int') { info.refs.push(x.v); info.absolutas += (x.v.match(/\$/g) || []).length; }
    }
  } catch { /* fórmula inválida: o chamador já trata */ }
  return info;
}

export function explicarSintaxe(e, L) {
  const m = e?.motivo;
  if (m === 'aspas') return L('Faltou fechar as aspas de um texto.', 'A text is missing its closing quote.');
  if (m === 'parenteses') return L('Os parênteses não fecham: confira se cada “(” tem o seu “)”.', 'The parentheses don\'t match: check that every “(” has its “)”.');
  if (m === 'virgula') return L('Em português, a vírgula é decimal. Para separar os argumentos de uma função, use ponto e vírgula: =SOMA(B2;B3).', 'In Portuguese mode the comma is the decimal mark. To separate function arguments, use a semicolon: =SUM(B2;B3).');
  if (m === 'fim' || m === 'vazia') return L('A fórmula acabou no meio: falta um valor depois do último sinal.', 'The formula ended halfway: a value is missing after the last sign.');
  if (m === 'caractere') return L(`O caractere “${e.detalhe}” não vale numa fórmula.`, `The character “${e.detalhe}” isn't allowed in a formula.`);
  return L('Não consegui ler essa fórmula. Confira os sinais e os parênteses.', 'I couldn\'t read that formula. Check the signs and the parentheses.');
}

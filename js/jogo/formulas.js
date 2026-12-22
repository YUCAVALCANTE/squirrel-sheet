// Squirrel.sheet: o motor de fórmulas da planilha do jogo (sem DOM, roda no navegador e no Node).
// Uma planilha pequena de verdade: referências relativas e absolutas ($A$1), intervalos (A1:B3), operadores
// com a precedência do Excel e do Google Planilhas, e as funções dos 14 mundos, com nome em português
// (SOMA, MÉDIA, SE, PROCX) e em inglês (SUM, AVERAGE, IF, XLOOKUP). As duas formas valem nos dois idiomas.
// Datas são números de série, como no Excel (1 = 31/12/1899; 46000 ≈ 2025). Intervalos dentro de contas viram
// matrizes, e uma fórmula que devolve vários valores "despeja" nas células vizinhas (matrizes dinâmicas).
// Separadores: em português, ";" separa argumentos e "," é a vírgula decimal; em inglês, "," ou ";" separam e "." é decimal.
// Não alega compatibilidade total: é um subconjunto pensado para ensinar.

export const ERROS = {
  div0: { pt: '#DIV/0!', en: '#DIV/0!' },
  nome: { pt: '#NOME?', en: '#NAME?' },
  valor: { pt: '#VALOR!', en: '#VALUE!' },
  ref: { pt: '#REF!', en: '#REF!' },
  na: { pt: '#N/D', en: '#N/A' },
  despejar: { pt: '#DESPEJAR!', en: '#SPILL!' },
  calc: { pt: '#CALC!', en: '#CALC!' },
  num: { pt: '#NÚM!', en: '#NUM!' },
};
const erro = tipo => ({ erro: tipo });
export const ehErro = v => v != null && typeof v === 'object' && 'erro' in v;
// Matriz: { arr: [[linha 1], [linha 2], …] }
export const ehMatriz = v => v != null && typeof v === 'object' && Array.isArray(v.arr);
const matriz = arr => ({ arr });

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
// [português, inglês]. Os nomes sem acento (MEDIA, MAXIMO) também valem.
const NOMES = [
  ['SOMA', 'SUM'], ['MÉDIA', 'AVERAGE'], ['MÍNIMO', 'MIN'], ['MÁXIMO', 'MAX'], ['CONT.NÚM', 'COUNT'], ['CONT.VALORES', 'COUNTA'],
  ['CONTAR.VAZIO', 'COUNTBLANK'], ['ARRED', 'ROUND'], ['SE', 'IF'], ['E', 'AND'], ['OU', 'OR'], ['NÃO', 'NOT'], ['SEERRO', 'IFERROR'],
  ['SENÃODISP', 'IFNA'], ['VERDADEIRO', 'TRUE'], ['FALSO', 'FALSE'], ['MULT', 'PRODUCT'], ['ABS', 'ABS'], ['SES', 'IFS'],
  // texto
  ['CONCAT', 'CONCAT'], ['CONCATENAR', 'CONCATENATE'], ['UNIRTEXTO', 'TEXTJOIN'], ['ESQUERDA', 'LEFT'], ['DIREITA', 'RIGHT'],
  ['EXT.TEXTO', 'MID'], ['NÚM.CARACT', 'LEN'], ['MAIÚSCULA', 'UPPER'], ['MINÚSCULA', 'LOWER'], ['PRI.MAIÚSCULA', 'PROPER'],
  ['ARRUMAR', 'TRIM'], ['SUBSTITUIR', 'SUBSTITUTE'], ['PROCURAR', 'FIND'], ['LOCALIZAR', 'SEARCH'], ['VALOR', 'VALUE'], ['TEXTO', 'TEXT'],
  ['ÉNÚM', 'ISNUMBER'], ['ÉTEXTO', 'ISTEXT'], ['ÉCÉL.VAZIA', 'ISBLANK'], ['É.NÃO.DISP', 'ISNA'], ['ÉERROS', 'ISERROR'],
  // datas
  ['DATA', 'DATE'], ['ANO', 'YEAR'], ['MÊS', 'MONTH'], ['DIA', 'DAY'], ['HOJE', 'TODAY'], ['DIAS', 'DAYS'], ['DATAM', 'EDATE'],
  ['FIMMÊS', 'EOMONTH'], ['DIA.DA.SEMANA', 'WEEKDAY'], ['DIATRABALHOTOTAL', 'NETWORKDAYS'], ['DIATRABALHO', 'WORKDAY'],
  // critérios
  ['CONT.SE', 'COUNTIF'], ['CONT.SES', 'COUNTIFS'], ['SOMASE', 'SUMIF'], ['SOMASES', 'SUMIFS'], ['MÉDIASE', 'AVERAGEIF'],
  ['MÉDIASES', 'AVERAGEIFS'], ['MÁXIMOSES', 'MAXIFS'], ['MÍNIMOSES', 'MINIFS'], ['SOMARPRODUTO', 'SUMPRODUCT'],
  // busca
  ['PROCX', 'XLOOKUP'], ['PROCV', 'VLOOKUP'], ['PROCH', 'HLOOKUP'], ['ÍNDICE', 'INDEX'], ['CORRESP', 'MATCH'], ['CORRESPX', 'XMATCH'], ['NÃO.DISP', 'NA'],
  // matrizes dinâmicas
  ['ÚNICO', 'UNIQUE'], ['CLASSIFICAR', 'SORT'], ['CLASSIFICARPOR', 'SORTBY'], ['FILTRO', 'FILTER'], ['SEQUÊNCIA', 'SEQUENCE'],
];
const semAcento = x => x.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const APELIDOS = {}, NOME_PT = {};
for (const [pt, en] of NOMES) { APELIDOS[pt] = en; APELIDOS[semAcento(pt)] = en; NOME_PT[en] = pt; }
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
  if (ehMatriz(v)) return paraNumero(v.arr[0]?.[0]);
  if (v == null || v === '') return 0;
  if (typeof v === 'number') return v;
  if (typeof v === 'boolean') return v ? 1 : 0;
  const n = lerNumero(v, 'pt') ?? lerNumero(v, 'en') ?? lerData(v);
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

// ---------- datas: número de série do Excel (dias desde 30/12/1899) ----------
const BASE_DATA = Date.UTC(1899, 11, 30);
const DIA_MS = 86400000;
export const serialDe = (a, m, d) => Math.round((Date.UTC(a, m - 1, d) - BASE_DATA) / DIA_MS);
export const partesData = n => { const d = new Date(BASE_DATA + Math.floor(n) * DIA_MS); return { a: d.getUTCFullYear(), m: d.getUTCMonth() + 1, d: d.getUTCDate(), sem: d.getUTCDay() }; };
// "2026-03-05" (como o conteúdo grava) e "05/03/2026" (como se digita em português) viram data
export function lerData(txt, lang = 'pt') {
  const s = String(txt).trim();
  let m = /^(\d{4})-(\d{1,2})-(\d{1,2})$/.exec(s);
  if (m) return serialDe(+m[1], +m[2], +m[3]);
  m = /^(\d{1,2})\/(\d{1,2})\/(\d{4})$/.exec(s);
  if (m) return lang === 'pt' ? serialDe(+m[3], +m[2], +m[1]) : serialDe(+m[3], +m[1], +m[2]);
  return null;
}
const MESES = { pt: ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez'], en: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'] };
const DIAS_SEMANA = { pt: ['dom', 'seg', 'ter', 'qua', 'qui', 'sex', 'sáb'], en: ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'] };
export function mostrarData(n, lang = 'pt') {
  const { a, m, d } = partesData(n);
  return lang === 'pt' ? `${String(d).padStart(2, '0')}/${String(m).padStart(2, '0')}/${a}` : `${MESES.en[m - 1]} ${d}, ${a}`;
}
const fimDeSemana = n => { const s = partesData(n).sem; return s === 0 || s === 6; };

// ---------- matrizes ----------
// Valores de um argumento como matriz 2D (intervalo, célula, matriz calculada ou valor solto)
function matrizDe(a, ctx) {
  if (a.k === 'int') {
    const [p, q] = a.v.split(':').map(endereco);
    const out = [];
    for (let l = Math.min(p.l, q.l); l <= Math.max(p.l, q.l); l++) {
      const linha = [];
      for (let c = Math.min(p.c, q.c); c <= Math.max(p.c, q.c); c++) linha.push(c >= ctx.cols || l >= ctx.linhas ? erro('ref') : ctx.valor(nomeCelula(c, l)));
      out.push(linha);
    }
    return out;
  }
  if (a.k === 'ref') return [[ctx.valor(a.v)]];
  const v = av(a, ctx);
  return ehMatriz(v) ? v.arr : [[v]];
}
const achatar = arr => arr.flat();
// Valor "cru" de um argumento: referência vazia fica vazia (e não zero), como as funções de texto esperam
function cru(a, ctx) {
  if (a.k === 'ref') { const e = endereco(a.v); if (!e || e.c >= ctx.cols || e.l >= ctx.linhas) return erro('ref'); return ctx.valor(a.v); }
  if (a.k === 'vazio') return '';
  return av(a, ctx);
}
// Aplica uma função de valores soltos célula a célula quando algum argumento é matriz (como o Excel faz)
function elementar(vals, fn) {
  const ms = vals.filter(ehMatriz);
  if (!ms.length) return fn(...vals);
  const L = Math.max(...ms.map(m => m.arr.length)), C = Math.max(...ms.map(m => m.arr[0]?.length || 0));
  const pega = (v, l, c) => { if (!ehMatriz(v)) return v; const a = v.arr; const ll = a.length === 1 ? 0 : l, cc = a[0].length === 1 ? 0 : c; return a[ll]?.[cc] ?? erro('na'); };
  const out = [];
  for (let l = 0; l < L; l++) { const linha = []; for (let c = 0; c < C; c++) linha.push(fn(...vals.map(v => pega(v, l, c)))); out.push(linha); }
  return matriz(out);
}
// Função de valores soltos: avalia os argumentos (crus) e aplica, elemento a elemento se vier matriz
const solta = (fn, min = 1, max = min) => (args, ctx) => {
  if (args.length < min || args.length > max) return erro('valor');
  const vals = args.map(a => cru(a, ctx));
  while (vals.length < max) vals.push(undefined);
  return elementar(vals, (...vs) => { const e = vs.find(ehErro); return e || fn(...vs, ctx); });
};
const num_ = v => { const n = paraNumero(v); return n; };
const txt_ = (v, ctx) => paraTexto(v, ctx.lang);
const comNumeros = fn => (...vs) => { const ctx = vs.pop(); const ns = vs.map(v => (v === undefined ? undefined : num_(v))); const e = ns.find(ehErro); return e || fn(...ns, ctx); };

// Achata os argumentos de SOMA, MÉDIA etc.: intervalos ignoram texto, vazio e lógicos (como no Excel)
function numerosDe(args, ctx) {
  const out = [];
  for (const a of args) {
    if (a.k === 'int' || a.k === 'ref') {
      for (const v of achatar(matrizDe(a, ctx))) { if (ehErro(v)) return v; if (typeof v === 'number') out.push(v); }
    } else {
      const v = av(a, ctx);
      if (ehMatriz(v)) { for (const x of achatar(v.arr)) { if (ehErro(x)) return x; if (typeof x === 'number') out.push(x); } continue; }
      const n = paraNumero(v);
      if (ehErro(n)) return n;
      out.push(n);
    }
  }
  return out;
}
const valoresDe = (args, ctx) => args.flatMap(a => (a.k === 'vazio' ? [] : achatar(matrizDe(a, ctx))));

// ---------- critérios (CONT.SE, SOMASES…): ">10", "<>Nozes", "Noz*", "=" ----------
const reCuringa = t => new RegExp('^' + t.replace(/~([*?~])|([.+^${}()|[\]\\])|(\*)|(\?)/g, (m, til, esp, ast, int) => (til ? '\\' + til : esp ? '\\' + esp : ast ? '.*' : '.')) + '$', 'is');
export function criterio(c) {
  if (ehErro(c)) return () => false;
  if (typeof c === 'number') return v => typeof v === 'number' && v === c;
  if (typeof c === 'boolean') return v => v === c;
  const s = String(c ?? '');
  const m = /^(<=|>=|<>|<|>|=)?(.*)$/s.exec(s);
  const op = m[1] || '=', resto = m[2];
  const n = resto === '' ? null : lerNumero(resto, 'pt') ?? lerNumero(resto, 'en') ?? lerData(resto);
  if (n != null) {
    const t = { '=': (a, b) => a === b, '<>': (a, b) => a !== b, '<': (a, b) => a < b, '>': (a, b) => a > b, '<=': (a, b) => a <= b, '>=': (a, b) => a >= b }[op];
    return v => (typeof v === 'number' ? t(v, n) : op === '<>');
  }
  if (resto === '') return op === '<>' ? v => v !== '' && v != null : v => v === '' || v == null;
  if (op === '=' || op === '<>') {
    const re = reCuringa(resto);
    const ok = v => typeof v === 'string' && re.test(v);
    return op === '=' ? ok : v => !ok(v);
  }
  return v => { if (typeof v !== 'string') return false; const r = comparar(v, resto); return { '<': r < 0, '>': r > 0, '<=': r <= 0, '>=': r >= 0 }[op]; };
}
// pares (intervalo; critério) → lista de verdadeiro/falso por posição, ou erro se os tamanhos não batem
function filtroCriterios(pares, ctx) {
  let ok = null, n = null;
  for (let i = 0; i < pares.length; i += 2) {
    const vals = achatar(matrizDe(pares[i], ctx));
    if (n != null && vals.length !== n) return erro('valor');
    n = vals.length;
    const c = cru(pares[i + 1], ctx);
    if (ehMatriz(c)) return erro('valor');
    const t = criterio(c);
    const r = vals.map(t);
    ok = ok ? ok.map((x, k) => x && r[k]) : r;
  }
  return ok;
}
// critério pode ser uma matriz (CONT.SE(A2:A9; A2:A9)): devolve uma matriz de resultados
function porCriterio(args, ctx, fn) {
  const crit = cru(args[1], ctx);
  if (!ehMatriz(crit)) return fn(args, ctx);
  return elementar([crit], c => fn([args[0], { k: 'const', v: c }, ...args.slice(2)], ctx));
}

// ---------- busca ----------
function posicao(valor, lista, modo = 0) {
  // modo 0 exato (texto aceita * e ?), -1 exato ou o próximo menor, 1 exato ou o próximo maior
  if (ehErro(valor)) return valor;
  const t = typeof valor === 'string' ? criterio('=' + valor) : v => comparar(v, valor) === 0 && typeof v === typeof valor;
  const k = lista.findIndex(v => t(v));
  if (k >= 0 || modo === 0) return k >= 0 ? k : -1;
  let melhor = -1;
  lista.forEach((v, i) => {
    if (typeof v !== typeof valor) return;
    const c = comparar(v, valor);
    if (modo === -1 && c < 0 && (melhor < 0 || comparar(v, lista[melhor]) > 0)) melhor = i;
    if (modo === 1 && c > 0 && (melhor < 0 || comparar(v, lista[melhor]) < 0)) melhor = i;
  });
  return melhor;
}
// Busca aproximada do PROCV e do CORRESP tipo 1: anda enquanto o valor for menor ou igual (supõe lista ordenada)
function aproximada(valor, lista) {
  let k = -1;
  for (let i = 0; i < lista.length; i++) { const v = lista[i]; if (v === '' || v == null) continue; if (typeof v !== typeof valor) continue; if (comparar(v, valor) <= 0) k = i; else break; }
  return k;
}
const umaLinhaOuColuna = arr => (arr.length === 1 ? arr[0] : arr.every(l => l.length === 1) ? arr.map(l => l[0]) : null);

// ---------- matrizes dinâmicas ----------
const chaveLinha = l => JSON.stringify(l.map(v => (typeof v === 'string' ? v.toLowerCase() : v)));
function ordenarLinhas(linhas, col, ordem) {
  return linhas.map((l, i) => ({ l, i })).sort((x, y) => {
    const a = x.l[col], b = y.l[col];
    const va = a === '' || a == null, vb = b === '' || b == null;
    if (va !== vb) return va ? 1 : -1;
    return ordem * comparar(a, b) || x.i - y.i;
  }).map(x => x.l);
}

const FUNCOES = {
  SUM: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.reduce((s, x) => s + x, 0); },
  PRODUCT: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.reduce((s, x) => s * x, 1); },
  AVERAGE: (args, ctx) => { const n = numerosDe(args, ctx); if (ehErro(n)) return n; return n.length ? n.reduce((s, x) => s + x, 0) / n.length : erro('div0'); },
  MIN: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.length ? Math.min(...n) : 0; },
  MAX: (args, ctx) => { const n = numerosDe(args, ctx); return ehErro(n) ? n : n.length ? Math.max(...n) : 0; },
  COUNT: (args, ctx) => valoresDe(args, ctx).filter(v => typeof v === 'number').length,
  COUNTA: (args, ctx) => valoresDe(args, ctx).filter(v => v != null && v !== '').length,
  COUNTBLANK: (args, ctx) => valoresDe(args, ctx).filter(v => v == null || v === '').length,
  ABS: solta(comNumeros(n => Math.abs(n))),
  ROUND: solta(comNumeros((n, d) => { const f = 10 ** Math.trunc(d); return Math.sign(n) * Math.round(Math.abs(n) * f + 1e-9) / f; }), 2),
  IF: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const c0 = av(args[0], ctx);
    const ramo = i => (args[i] ? (args[i].k === 'vazio' ? 0 : av(args[i], ctx)) : false);
    if (ehMatriz(c0)) { const sim = ramo(1), nao = ramo(2); return elementar([c0, sim, nao], (c, s, n) => { const b = paraBool(c); return ehErro(b) ? b : b ? s : n; }); }
    const c = paraBool(c0);
    if (ehErro(c)) return c;
    return c ? ramo(1) : ramo(2);
  },
  IFS: (args, ctx) => {
    if (args.length < 2 || args.length % 2) return erro('valor');
    for (let i = 0; i < args.length; i += 2) { const c = paraBool(av(args[i], ctx)); if (ehErro(c)) return c; if (c) return av(args[i + 1], ctx); }
    return erro('na');
  },
  AND: (args, ctx) => { if (!args.length) return erro('valor'); let r = true; for (const v of valoresDe(args, ctx)) { if (v === '' && args.length) continue; const b = paraBool(v); if (ehErro(b)) return b; r = r && b; } return r; },
  OR: (args, ctx) => { if (!args.length) return erro('valor'); let r = false; for (const v of valoresDe(args, ctx)) { if (v === '') continue; const b = paraBool(v); if (ehErro(b)) return b; r = r || b; } return r; },
  NOT: solta(v => { const b = paraBool(v); return ehErro(b) ? b : !b; }),
  IFERROR: (args, ctx) => { if (args.length !== 2) return erro('valor'); const v = av(args[0], ctx); if (ehMatriz(v)) { const alt = av(args[1], ctx); return elementar([v, alt], (x, y) => (ehErro(x) ? y : x)); } return ehErro(v) ? av(args[1], ctx) : v; },
  IFNA: (args, ctx) => { if (args.length !== 2) return erro('valor'); const v = av(args[0], ctx); if (ehMatriz(v)) { const alt = av(args[1], ctx); return elementar([v, alt], (x, y) => (ehErro(x) && x.erro === 'na' ? y : x)); } return ehErro(v) && v.erro === 'na' ? av(args[1], ctx) : v; },
  TRUE: () => true,
  FALSE: () => false,

  // ---------- texto ----------
  CONCAT: (args, ctx) => { const vs = valoresDe(args, ctx); const e = vs.find(ehErro); return e || vs.map(v => paraTexto(v, ctx.lang)).join(''); },
  CONCATENATE: (args, ctx) => FUNCOES.CONCAT(args, ctx),
  TEXTJOIN: (args, ctx) => {
    if (args.length < 3) return erro('valor');
    const sep = paraTexto(cru(args[0], ctx), ctx.lang), pula = paraBool(cru(args[1], ctx));
    const vs = valoresDe(args.slice(2), ctx); const e = vs.find(ehErro); if (e) return e;
    return vs.filter(v => !(pula && (v === '' || v == null))).map(v => paraTexto(v, ctx.lang)).join(sep);
  },
  LEFT: solta((t, n, ctx) => { n = n === undefined ? 1 : num_(n); if (ehErro(n)) return n; return n < 0 ? erro('valor') : txt_(t, ctx).slice(0, n); }, 1, 2),
  RIGHT: solta((t, n, ctx) => { n = n === undefined ? 1 : num_(n); if (ehErro(n)) return n; const s = txt_(t, ctx); return n < 0 ? erro('valor') : n === 0 ? '' : s.slice(-n); }, 1, 2),
  MID: solta((t, i, n, ctx) => { i = num_(i); n = num_(n); if (ehErro(i)) return i; if (ehErro(n)) return n; return i < 1 || n < 0 ? erro('valor') : txt_(t, ctx).substr(i - 1, n); }, 3),
  LEN: solta((t, ctx) => txt_(t, ctx).length),
  UPPER: solta((t, ctx) => txt_(t, ctx).toUpperCase()),
  LOWER: solta((t, ctx) => txt_(t, ctx).toLowerCase()),
  PROPER: solta((t, ctx) => txt_(t, ctx).toLowerCase().replace(/(^|[^\p{L}])(\p{L})/gu, (m, a, b) => a + b.toUpperCase())),
  TRIM: solta((t, ctx) => txt_(t, ctx).replace(/ +/g, ' ').trim()),
  SUBSTITUTE: solta((t, velho, novo, ctx) => { const s = txt_(t, ctx), v = txt_(velho, ctx); return v ? s.split(v).join(txt_(novo, ctx)) : s; }, 3),
  FIND: solta((q, t, i, ctx) => { i = i === undefined ? 1 : num_(i); const k = txt_(t, ctx).indexOf(txt_(q, ctx), i - 1); return k < 0 ? erro('valor') : k + 1; }, 2, 3),
  SEARCH: solta((q, t, i, ctx) => { i = i === undefined ? 1 : num_(i); const k = txt_(t, ctx).toLowerCase().indexOf(txt_(q, ctx).toLowerCase(), i - 1); return k < 0 ? erro('valor') : k + 1; }, 2, 3),
  VALUE: solta(v => { if (typeof v === 'number') return v; if (v === '' || v == null) return 0; const s = String(v).trim(); const n = lerNumero(s, 'pt') ?? lerNumero(s, 'en') ?? lerData(s); return n == null ? erro('valor') : n; }),
  TEXT: solta((v, f, ctx) => {
    const n = num_(v); if (ehErro(n)) return n;
    const fmt = txt_(f, ctx), lang = ctx.lang;
    if (/[dmya]/i.test(fmt) && !/^[0#.,%]+$/.test(fmt)) {
      const { a, m, d, sem } = partesData(n), L = /[a]/i.test(fmt) ? 'pt' : lang;
      return fmt.replace(/dddd|ddd|dd|d|mmmm|mmm|mm|m|aaaa|yyyy|aa|yy/gi, x => {
        const k = x.toLowerCase();
        if (k === 'dddd' || k === 'ddd') return DIAS_SEMANA[L][sem];
        if (k === 'dd') return String(d).padStart(2, '0'); if (k === 'd') return String(d);
        if (k === 'mmmm' || k === 'mmm') return MESES[L][m - 1];
        if (k === 'mm') return String(m).padStart(2, '0'); if (k === 'm') return String(m);
        if (k === 'aaaa' || k === 'yyyy') return String(a); return String(a).slice(-2);
      });
    }
    const pct = fmt.endsWith('%'), corpo = fmt.replace('%', '');
    const casas = (corpo.split(/[.,]/)[1] || '').length;
    const x = (pct ? n * 100 : n).toLocaleString(lang === 'pt' ? 'pt-BR' : 'en-US', { minimumFractionDigits: casas, maximumFractionDigits: casas, useGrouping: false });
    return x + (pct ? '%' : '');
  }, 2),
  ISNUMBER: solta(v => typeof v === 'number'),
  ISTEXT: solta(v => typeof v === 'string' && v !== ''),
  ISBLANK: (args, ctx) => elementar([cru(args[0], ctx)], v => v === '' || v == null),
  ISNA: (args, ctx) => elementar([cru(args[0], ctx)], v => ehErro(v) && v.erro === 'na'),
  ISERROR: (args, ctx) => elementar([cru(args[0], ctx)], v => ehErro(v)),

  // ---------- datas ----------
  DATE: solta(comNumeros((a, m, d) => serialDe(Math.trunc(a), Math.trunc(m), Math.trunc(d))), 3),
  YEAR: solta(comNumeros(n => partesData(n).a)),
  MONTH: solta(comNumeros(n => partesData(n).m)),
  DAY: solta(comNumeros(n => partesData(n).d)),
  WEEKDAY: solta(comNumeros((n, t) => { const s = partesData(n).sem; t = t ?? 1; return t === 2 ? ((s + 6) % 7) + 1 : t === 3 ? (s + 6) % 7 : s + 1; }), 1, 2),
  TODAY: () => { const d = new Date(); return serialDe(d.getFullYear(), d.getMonth() + 1, d.getDate()); },
  DAYS: solta(comNumeros((fim, ini) => Math.trunc(fim) - Math.trunc(ini)), 2),
  EDATE: solta(comNumeros((n, k) => { const { a, m, d } = partesData(n); const alvo = new Date(Date.UTC(a, m - 1 + Math.trunc(k), 1)); const ult = new Date(Date.UTC(alvo.getUTCFullYear(), alvo.getUTCMonth() + 1, 0)).getUTCDate(); return serialDe(alvo.getUTCFullYear(), alvo.getUTCMonth() + 1, Math.min(d, ult)); }), 2),
  EOMONTH: solta(comNumeros((n, k) => { const { a, m } = partesData(n); const d = new Date(Date.UTC(a, m + Math.trunc(k), 0)); return serialDe(d.getUTCFullYear(), d.getUTCMonth() + 1, d.getUTCDate()); }), 2),
  NETWORKDAYS: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const a = paraNumero(cru(args[0], ctx)), b = paraNumero(cru(args[1], ctx));
    if (ehErro(a)) return a; if (ehErro(b)) return b;
    const fer = new Set(args[2] ? achatar(matrizDe(args[2], ctx)).filter(v => typeof v === 'number').map(Math.trunc) : []);
    const [i, f, s] = a <= b ? [a, b, 1] : [b, a, -1];
    let n = 0; for (let d = Math.trunc(i); d <= Math.trunc(f); d++) if (!fimDeSemana(d) && !fer.has(d)) n++;
    return s * n;
  },
  WORKDAY: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const a = paraNumero(cru(args[0], ctx)), k = paraNumero(cru(args[1], ctx));
    if (ehErro(a)) return a; if (ehErro(k)) return k;
    const fer = new Set(args[2] ? achatar(matrizDe(args[2], ctx)).filter(v => typeof v === 'number').map(Math.trunc) : []);
    let d = Math.trunc(a), falta = Math.abs(Math.trunc(k)); const p = k < 0 ? -1 : 1;
    while (falta > 0) { d += p; if (!fimDeSemana(d) && !fer.has(d)) falta--; }
    return d;
  },

  // ---------- critérios ----------
  COUNTIF: (args, ctx) => (args.length !== 2 ? erro('valor') : porCriterio(args, ctx, (a, c) => { const ok = filtroCriterios(a, c); return ehErro(ok) ? ok : ok.filter(Boolean).length; })),
  COUNTIFS: (args, ctx) => { if (!args.length || args.length % 2) return erro('valor'); const ok = filtroCriterios(args, ctx); return ehErro(ok) ? ok : ok.filter(Boolean).length; },
  SUMIF: (args, ctx) => (args.length < 2 || args.length > 3 ? erro('valor') : porCriterio(args, ctx, (a, c) => {
    const ok = filtroCriterios(a.slice(0, 2), c); if (ehErro(ok)) return ok;
    const vals = achatar(matrizDe(a[2] || a[0], c));
    let s = 0; for (let i = 0; i < ok.length; i++) if (ok[i]) { if (ehErro(vals[i])) return vals[i]; if (typeof vals[i] === 'number') s += vals[i]; }
    return s;
  })),
  AVERAGEIF: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const ok = filtroCriterios(args.slice(0, 2), ctx); if (ehErro(ok)) return ok;
    const vals = achatar(matrizDe(args[2] || args[0], ctx)).filter((v, i) => ok[i] && typeof v === 'number');
    return vals.length ? vals.reduce((s, x) => s + x, 0) / vals.length : erro('div0');
  },
  ...Object.fromEntries([['SUMIFS', v => v.reduce((s, x) => s + x, 0)], ['AVERAGEIFS', v => (v.length ? v.reduce((s, x) => s + x, 0) / v.length : erro('div0'))],
    ['MAXIFS', v => (v.length ? Math.max(...v) : 0)], ['MINIFS', v => (v.length ? Math.min(...v) : 0)]].map(([nome, f]) => [nome, (args, ctx) => {
    if (args.length < 3 || args.length % 2 === 0) return erro('valor');
    const ok = filtroCriterios(args.slice(1), ctx); if (ehErro(ok)) return ok;
    const vals = achatar(matrizDe(args[0], ctx));
    if (vals.length !== ok.length) return erro('valor');
    const usados = []; for (let i = 0; i < ok.length; i++) if (ok[i]) { if (ehErro(vals[i])) return vals[i]; if (typeof vals[i] === 'number') usados.push(vals[i]); }
    return f(usados);
  }])),
  SUMPRODUCT: (args, ctx) => {
    const ms = args.map(a => matrizDe(a, ctx));
    const n = achatar(ms[0]).length;
    if (ms.some(m => achatar(m).length !== n)) return erro('valor');
    let s = 0;
    for (let i = 0; i < n; i++) { let p = 1; for (const m of ms) { const v = achatar(m)[i]; if (ehErro(v)) return v; p *= typeof v === 'number' ? v : typeof v === 'boolean' ? +v : 0; } s += p; }
    return s;
  },

  // ---------- busca ----------
  XLOOKUP: (args, ctx) => {
    if (args.length < 3 || args.length > 6) return erro('valor');
    const valor = cru(args[0], ctx);
    const onde = umaLinhaOuColuna(matrizDe(args[1], ctx)), volta = matrizDe(args[2], ctx);
    if (!onde) return erro('valor');
    const modo = args[4] && args[4].k !== 'vazio' ? paraNumero(cru(args[4], ctx)) : 0;
    const vertical = matrizDe(args[1], ctx).length > 1 || onde.length === 1;
    const achar = v => {
      const k = modo === 2 ? onde.findIndex(criterio('=' + paraTexto(v, ctx.lang))) : posicao(v, onde, modo);
      if (ehErro(k)) return k;
      if (k < 0) return args[3] && args[3].k !== 'vazio' ? av(args[3], ctx) : erro('na');
      if (vertical) { const linha = volta[k]; if (!linha) return erro('valor'); return linha.length === 1 ? linha[0] : matriz([linha]); }
      const col = volta.map(l => l[k]); return col.length === 1 ? col[0] : matriz(col.map(x => [x]));
    };
    if (ehMatriz(valor)) return elementar([valor], v => { const r = achar(v); return ehMatriz(r) ? r.arr[0][0] : r; });
    return achar(valor);
  },
  VLOOKUP: (args, ctx) => {
    if (args.length < 3 || args.length > 4) return erro('valor');
    const valor = cru(args[0], ctx), tab = matrizDe(args[1], ctx), col = paraNumero(cru(args[2], ctx));
    if (ehErro(valor)) return valor; if (ehErro(col)) return col;
    if (col < 1) return erro('valor');
    if (col > (tab[0]?.length || 0)) return erro('ref');
    const aprox = args[3] && args[3].k !== 'vazio' ? paraBool(cru(args[3], ctx)) : true;
    const primeira = tab.map(l => l[0]);
    const k = aprox ? aproximada(valor, primeira) : posicao(valor, primeira, 0);
    return k < 0 ? erro('na') : tab[k][Math.trunc(col) - 1];
  },
  HLOOKUP: (args, ctx) => {
    if (args.length < 3 || args.length > 4) return erro('valor');
    const valor = cru(args[0], ctx), tab = matrizDe(args[1], ctx), lin = paraNumero(cru(args[2], ctx));
    if (ehErro(lin)) return lin;
    if (lin > tab.length) return erro('ref');
    const aprox = args[3] && args[3].k !== 'vazio' ? paraBool(cru(args[3], ctx)) : true;
    const k = aprox ? aproximada(valor, tab[0]) : posicao(valor, tab[0], 0);
    return k < 0 ? erro('na') : tab[Math.trunc(lin) - 1][k];
  },
  INDEX: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const tab = matrizDe(args[0], ctx);
    let l = paraNumero(cru(args[1], ctx)), c = args[2] ? paraNumero(cru(args[2], ctx)) : 1;
    if (ehErro(l)) return l; if (ehErro(c)) return c;
    if (tab.length === 1 && args.length === 2) { c = l; l = 1; }
    if (l === 0) return matriz(tab.map(x => [x[c - 1]]));
    if (l < 1 || c < 1 || l > tab.length || c > tab[0].length) return erro('ref');
    return tab[Math.trunc(l) - 1][Math.trunc(c) - 1];
  },
  MATCH: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const valor = cru(args[0], ctx), lista = umaLinhaOuColuna(matrizDe(args[1], ctx));
    if (!lista) return erro('na');
    const tipo = args[2] && args[2].k !== 'vazio' ? paraNumero(cru(args[2], ctx)) : 1;
    const um = v => { const k = tipo === 0 ? posicao(v, lista, 0) : tipo === 1 ? aproximada(v, lista) : posicao(v, lista, 1); return ehErro(k) ? k : k < 0 ? erro('na') : k + 1; };
    return ehMatriz(valor) ? elementar([valor], um) : um(valor);
  },
  XMATCH: (args, ctx) => {
    if (args.length < 2 || args.length > 4) return erro('valor');
    const valor = cru(args[0], ctx), lista = umaLinhaOuColuna(matrizDe(args[1], ctx));
    if (!lista) return erro('na');
    const modo = args[2] && args[2].k !== 'vazio' ? paraNumero(cru(args[2], ctx)) : 0;
    const um = v => { const k = posicao(v, lista, modo); return ehErro(k) ? k : k < 0 ? erro('na') : k + 1; };
    return ehMatriz(valor) ? elementar([valor], um) : um(valor);
  },
  NA: () => erro('na'),

  // ---------- matrizes dinâmicas ----------
  UNIQUE: (args, ctx) => {
    if (!args.length || args.length > 3) return erro('valor');
    const tab = matrizDe(args[0], ctx);
    const soUmaVez = args[2] ? paraBool(cru(args[2], ctx)) === true : false;
    const conta = new Map();
    for (const l of tab) { const k = chaveLinha(l); conta.set(k, (conta.get(k) || 0) + 1); }
    const vistos = new Set(), out = [];
    for (const l of tab) { const k = chaveLinha(l); if (vistos.has(k)) continue; vistos.add(k); if (!soUmaVez || conta.get(k) === 1) out.push(l); }
    return out.length ? matriz(out) : erro('calc');
  },
  SORT: (args, ctx) => {
    if (!args.length || args.length > 4) return erro('valor');
    const tab = matrizDe(args[0], ctx);
    const col = args[1] && args[1].k !== 'vazio' ? paraNumero(cru(args[1], ctx)) : 1;
    const ordem = args[2] && args[2].k !== 'vazio' ? paraNumero(cru(args[2], ctx)) : 1;
    if (ehErro(col)) return col; if (ehErro(ordem)) return ordem;
    if (col < 1 || col > tab[0].length || ![1, -1].includes(ordem)) return erro('valor');
    return matriz(ordenarLinhas(tab, col - 1, ordem));
  },
  SORTBY: (args, ctx) => {
    if (args.length < 2) return erro('valor');
    const tab = matrizDe(args[0], ctx), por = achatar(matrizDe(args[1], ctx));
    if (por.length !== tab.length) return erro('valor');
    const ordem = args[2] ? paraNumero(cru(args[2], ctx)) : 1;
    return matriz(ordenarLinhas(tab.map((l, i) => [por[i], ...l]), 0, ordem).map(l => l.slice(1)));
  },
  FILTER: (args, ctx) => {
    if (args.length < 2 || args.length > 3) return erro('valor');
    const tab = matrizDe(args[0], ctx);
    const inc = av(args[1], ctx);
    if (ehErro(inc)) return inc;
    const ok = ehMatriz(inc) ? achatar(inc.arr) : [inc];
    if (ok.length !== tab.length) return erro('valor');
    const out = [];
    for (let i = 0; i < ok.length; i++) { const b = paraBool(ok[i]); if (ehErro(b)) return b; if (b) out.push(tab[i]); }
    if (out.length) return matriz(out);
    return args[2] ? av(args[2], ctx) : erro('calc');
  },
  SEQUENCE: (args, ctx) => {
    const [l, c = 1, ini = 1, passo = 1] = args.map(a => paraNumero(cru(a, ctx)));
    if ([l, c, ini, passo].some(ehErro)) return erro('valor');
    if (l < 1 || c < 1 || l * c > 2000) return erro('valor');
    return matriz(Array.from({ length: l }, (_, i) => Array.from({ length: c }, (_, j) => ini + (i * c + j) * passo)));
  },
};
export const funcoesConhecidas = Object.keys(FUNCOES);

// operação entre dois valores soltos
function binario(op, a, b, lang) {
  if (ehErro(a)) return a; if (ehErro(b)) return b;
  if (op === '&') return paraTexto(a, lang) + paraTexto(b, lang);
  if (['=', '<>', '<', '>', '<=', '>='].includes(op)) {
    const c = comparar(a, b);
    return { '=': c === 0, '<>': c !== 0, '<': c < 0, '>': c > 0, '<=': c <= 0, '>=': c >= 0 }[op];
  }
  const x = paraNumero(a), y = paraNumero(b);
  if (ehErro(x)) return x; if (ehErro(y)) return y;
  if (op === '+') return x + y;
  if (op === '-') return x - y;
  if (op === '*') return x * y;
  if (op === '/') return y === 0 ? erro('div0') : x / y;
  if (op === '^') return x ** y;
  return erro('valor');
}

function av(n, ctx) {
  switch (n.k) {
    case 'num': return n.v;
    case 'str': return n.v;
    case 'bool': return n.v;
    case 'const': return n.v;
    case 'vazio': return '';
    case 'nomeRuim': return erro('nome');
    case 'refRuim': return erro('ref');
    case 'ref': { const e = endereco(n.v); if (!e || e.c >= ctx.cols || e.l >= ctx.linhas) return erro('ref'); const v = ctx.valor(n.v.replace(/\$/g, '')); return v === '' || v == null ? 0 : v; }
    case 'int': { const m = matrizDe({ k: 'int', v: n.v.replace(/\$/g, '') }, ctx); return matriz(m.map(l => l.map(v => (v === '' || v == null ? 0 : v)))); }
    case 'pct': return elementar([av(n.a, ctx)], x => { const v = paraNumero(x); return ehErro(v) ? v : v / 100; });
    case 'un': return elementar([av(n.a, ctx)], x => { const v = paraNumero(x); return ehErro(v) ? v : n.op === '-' ? -v : v; });
    case 'fn': {
      const fn = FUNCOES[canonico(n.nome)];
      if (!fn) return erro('nome');
      const args = n.args.map(a => (a.k === 'ref' || a.k === 'int' ? { ...a, v: a.v.replace(/\$/g, '') } : a));
      return fn(args, ctx);
    }
    case 'bin': return elementar([av(n.a, ctx), av(n.b, ctx)], (a, b) => binario(n.op, a, b, ctx.lang));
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
  if (s.startsWith("'")) return s.slice(1); // apóstrofo no começo: texto, mesmo que pareça número (como no Excel)
  const n = lerNumero(s, lang);
  if (n != null) return n;
  const d = lerData(s, lang);
  if (d != null) return d;
  const c = canonico(s.trim());
  if (c === 'TRUE') return true;
  if (c === 'FALSE') return false;
  return s;
}

// Calcula a planilha. Fórmulas que devolvem vários valores despejam nas células vizinhas; se alguma delas já tem
// conteúdo, a fórmula mostra #DESPEJAR!. Como uma fórmula pode ler células despejadas por outra, o cálculo se
// repete até o mapa de despejo parar de mudar (em planilhas pequenas, duas ou três voltas).
export function calcular(celulas, { cols = 26, linhas = 99, lang = 'pt' } = {}) {
  let despejo = {}; // célula → valor despejado
  let origemDe = {}; // célula → célula da fórmula que despejou
  let memo, pilha, novo, novaOrigem;
  const ehFormula = b => typeof b === 'string' && b.trim().startsWith('=');
  const ctx = {
    cols, linhas, lang,
    valor(nome) {
      if (nome in memo) return memo[nome];
      const bruto = celulas[nome];
      if (ehFormula(bruto)) {
        if (pilha.has(nome)) return erro('ref'); // referência circular
        pilha.add(nome);
        let v;
        try { v = av(analisar(bruto.trim().slice(1), 'pt'), ctx); } catch { v = erro('nome'); }
        if (ehMatriz(v)) v = despejar(nome, v);
        if (typeof v === 'number' && !Number.isFinite(v)) v = erro('valor');
        pilha.delete(nome);
        return (memo[nome] = v);
      }
      if (bruto == null && nome in despejo) return (memo[nome] = despejo[nome]);
      return (memo[nome] = lerLiteral(bruto, 'pt'));
    },
  };
  function despejar(nome, m) {
    const arr = m.arr;
    if (arr.length === 1 && arr[0].length === 1) return arr[0][0];
    const o = endereco(nome);
    const alvo = [];
    for (let l = 0; l < arr.length; l++) for (let c = 0; c < arr[l].length; c++) {
      if (!l && !c) continue;
      const k = nomeCelula(o.c + c, o.l + l);
      if (o.c + c >= cols || o.l + l >= linhas) return erro('despejar');
      const b = celulas[k];
      if ((b != null && b !== '') || (novaOrigem[k] && novaOrigem[k] !== nome)) return erro('despejar');
      alvo.push([k, arr[l][c]]);
    }
    for (const [k, v] of alvo) { novo[k] = v === '' || v == null ? 0 : v; novaOrigem[k] = nome; }
    const v0 = arr[0][0];
    return v0 === '' || v0 == null ? 0 : v0;
  }
  const formulas = Object.keys(celulas).filter(k => ehFormula(celulas[k]));
  for (let volta = 0; volta < 4; volta++) {
    memo = {}; pilha = new Set(); novo = {}; novaOrigem = {};
    for (const k of formulas) ctx.valor(k);
    const igual = JSON.stringify(novo) === JSON.stringify(despejo);
    despejo = novo; origemDe = novaOrigem;
    if (igual) break;
  }
  const out = {};
  for (let l = 0; l < linhas; l++) for (let c = 0; c < cols; c++) { const k = nomeCelula(c, l); if (k in celulas || k in despejo) out[k] = ctx.valor(k); }
  Object.defineProperty(out, '__valor', { value: k => ctx.valor(k), enumerable: false });
  Object.defineProperty(out, '__despejo', { value: origemDe, enumerable: false });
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

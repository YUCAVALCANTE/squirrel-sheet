// Squirrel.sheet: confere as planilhas do conteúdo com o motor de fórmulas do jogo, nos dois idiomas.
// - a solução de cada exercício calcula sem erro (com os dados de hoje e com as variações);
// - os valores digitados à mão pela Tâmia (o número pronto) NÃO passam nas variações quando a lição exige isso;
// - a resposta de cada "apontar" existe na grade.
// Uso: node testes/conteudo.test.mjs
import { readFileSync, readdirSync } from 'node:fs';
import * as F from '../js/jogo/formulas.js';

// i18n.js mexe no document: um mínimo para rodar no Node
globalThis.document = { documentElement: { lang: 'pt', classList: { contains: () => false } } };
const I = await import('../js/jogo/i18n.js');
const { solucaoExpandida } = await import('../js/jogo/planilha.js').catch(() => ({}));

const pasta = new URL('../conteudo/licoes/', import.meta.url);
let falhas = 0, planilhas = 0;
const falha = (...m) => { falhas++; console.error('✗', ...m); };
const tx = (v, l) => (v && typeof v === 'object' && !('erro' in v) ? v[l] ?? v.pt : v);

for (const arq of readdirSync(pasta)) {
  const u = JSON.parse(readFileSync(new URL(arq, pasta)));
  for (const ex of u.exercicios) {
    const defs = [ex.bancada, ex.ver].filter(b => b?.tipo === 'planilha');
    for (const b of defs) {
      planilhas++;
      for (const l of ['pt', 'en']) {
        I.setLang(l);
        const base = Object.fromEntries(Object.entries(b.celulas).map(([k, v]) => [k, tx(v, l)]));
        const opts = { cols: b.cols, linhas: b.linhas, lang: l };
        // nenhuma célula fora da grade
        for (const k of Object.keys(base)) { const e = F.endereco(k); if (e.c >= b.cols || e.l >= b.linhas) falha(ex.id, `${k} fora da grade ${b.cols}x${b.linhas}`); }
        if (b.modo === 'apontar') { if (!F.endereco(b.resposta) || F.endereco(b.resposta).c >= b.cols) falha(ex.id, 'resposta fora da grade'); continue; }
        if (b.modo !== 'editar') { const v = F.calcular(base, opts); for (const k of Object.keys(base)) if (F.ehErro(v[k]) && !(b.destaque || []).includes(k)) falha(ex.id, l, `${k} mostra ${F.mostrar(v[k], l)} na planilha de exemplo`); continue; }
        const sol = solucaoExpandida(b, b.cols, b.linhas);
        const alvos = [].concat(b.alvos || b.editaveis).flatMap(x => (x.includes(':') ? F.celulasDoIntervalo(x) : [x]));
        for (const k of alvos) if (sol[k] == null) falha(ex.id, `alvo ${k} sem solução`);
        // células conferidas só pelo valor (despejo de matriz dinâmica): precisam ter valor com a solução
        const conf = [].concat(b.confere || []).flatMap(x => (x.includes(':') ? F.celulasDoIntervalo(x) : [x]));
        { const v = F.calcular({ ...base, ...sol }, opts); for (const k of conf) if (F.ehErro(v[k]) || v[k] === '' || v[k] == null) falha(ex.id, l, `${k} (conferida pelo despejo) dá ${F.mostrar(v[k], l)}`); }
        for (const varia of [{}, ...(b.variacoes || [])]) {
          const v = F.calcular({ ...base, ...Object.fromEntries(Object.entries(varia).map(([k, x]) => [k, tx(x, l)])), ...sol }, opts);
          for (const k of alvos) if (F.ehErro(v[k]) || v[k] === '' || v[k] == null) falha(ex.id, l, `solução de ${k} dá ${F.mostrar(v[k], l)} com`, JSON.stringify(varia));
        }
        // a solução precisa ser legível no idioma (traduzir e normalizar de volta dá a mesma fórmula)
        for (const [k, f] of Object.entries(sol)) {
          const visto = F.traduzir(f, l);
          let volta; try { volta = F.normalizar(visto, l); } catch (e) { falha(ex.id, l, k, 'não normaliza', visto, e.motivo); continue; }
          if (volta !== F.normalizar(f, 'pt')) falha(ex.id, l, k, 'ida e volta mudou', f, visto, volta);
        }
        // o valor pronto digitado (sem fórmula) precisa ser pego: nas variações ou pela exigência de fórmula
        const prontos = F.calcular({ ...base, ...sol }, opts);
        const digitado = { ...base, ...Object.fromEntries(alvos.map(k => [k, prontos[k]])) };
        const pego = (b.exige?.formula !== false) || (b.variacoes || []).some(varia => alvos.some(k => {
          const a = F.calcular({ ...digitado, ...varia }, opts)[k], s = F.calcular({ ...base, ...varia, ...sol }, opts)[k];
          return String(a) !== String(s);
        }));
        if (!pego) falha(ex.id, 'um valor digitado à mão passaria na conferência');
        // as variações precisam mudar algum alvo (senão não provam nada)
        for (const varia of b.variacoes || []) {
          const a = F.calcular({ ...base, ...sol }, opts), s = F.calcular({ ...base, ...varia, ...sol }, opts);
          if (![...alvos, ...conf].some(k => String(a[k]) !== String(s[k]))) falha(ex.id, 'variação não muda nenhum alvo', JSON.stringify(varia));
        }
      }
    }
  }
}
console.log(`${planilhas} planilhas conferidas nos dois idiomas, ${falhas} problema(s)`);
process.exit(falhas ? 1 : 0);

/* Squirrel.sheet · página da ementa
   Idioma (PT/EN), animações pausáveis (respeitando "reduzir movimento"), revelação ao rolar e menu ativo.
   Outros scripts escutam o evento "squirrel:idioma" e "squirrel:movimento". */
(function () {
  'use strict';

  var CHAVE_IDIOMA = 'code-fauna-idioma';   // a mesma chave do hub: o idioma acompanha a pessoa
  var CHAVE_MOVIMENTO = 'squirrel-sheet-movimento';
  var doc = document.documentElement;
  doc.classList.add('js');

  var OA = window.OA = { idioma: 'pt', parado: false };

  var TEXTOS = {
    pt: {
      titulo: 'Ementa do Squirrel.sheet · curso de Excel grátis do zero',
      descricao: 'Curso de Excel e planilhas grátis, do zero e jogando: fórmulas, referências com $, SOMA, MÉDIA, SE e erros, numa planilha de verdade. Funciona para Excel e Google Planilhas.',
      trocaIdioma: 'EN, switch to English', rotuloIdioma: 'EN',
      pausar: 'Pausar animações', retomar: 'Retomar animações'
    },
    en: {
      titulo: 'Squirrel.sheet syllabus · free Excel course from zero',
      descricao: 'A free Excel and spreadsheet course, from zero and by playing: formulas, $ references, SUM, AVERAGE, IF and errors, in a real spreadsheet. Works for Excel and Google Sheets.',
      trocaIdioma: 'PT, mudar para português', rotuloIdioma: 'PT',
      pausar: 'Pause animations', retomar: 'Resume animations'
    }
  };

  function guardar(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* modo privado */ } }
  function ler(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function avisar(nome) { document.dispatchEvent(new CustomEvent(nome)); }

  /* ---------- idioma ---------- */
  var bIdioma = document.getElementById('b-idioma');
  var bMov = document.getElementById('b-movimento');
  var rotMov = document.getElementById('movimento-rotulo');

  function rotuloMovimento() {
    var T = TEXTOS[OA.idioma];
    var txt = OA.parado ? T.retomar : T.pausar;
    rotMov.textContent = txt;
    bMov.setAttribute('title', txt);
    bMov.setAttribute('aria-pressed', OA.parado ? 'true' : 'false');
  }

  OA.aplicarIdioma = function (lang) {
    OA.idioma = lang;
    var T = TEXTOS[lang];
    doc.lang = lang === 'en' ? 'en' : 'pt-BR';
    document.querySelectorAll('[data-' + lang + ']').forEach(function (el) { el.textContent = el.getAttribute('data-' + lang); });
    document.querySelectorAll('[data-' + lang + '-aria-label]').forEach(function (el) { el.setAttribute('aria-label', el.getAttribute('data-' + lang + '-aria-label')); });
    document.title = T.titulo;
    var md = document.querySelector('meta[name="description"]');
    if (md) md.setAttribute('content', T.descricao);
    bIdioma.textContent = T.rotuloIdioma;
    bIdioma.setAttribute('aria-label', T.trocaIdioma);
    bIdioma.setAttribute('lang', lang === 'en' ? 'pt-BR' : 'en');
    rotuloMovimento();
    avisar('squirrel:idioma');
  };

  bIdioma.addEventListener('click', function () {
    var novo = OA.idioma === 'en' ? 'pt' : 'en';
    guardar(CHAVE_IDIOMA, novo);
    OA.aplicarIdioma(novo);
  });

  /* ---------- movimento ---------- */
  var mq = window.matchMedia ? window.matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };
  function definirParado(v) {
    OA.parado = v;
    doc.classList.toggle('parado', v);
    rotuloMovimento();
    avisar('squirrel:movimento');
  }
  bMov.addEventListener('click', function () {
    var v = !OA.parado;
    guardar(CHAVE_MOVIMENTO, v ? 'parado' : 'livre');
    definirParado(v);
  });
  if (mq.addEventListener) mq.addEventListener('change', function (ev) { if (!ler(CHAVE_MOVIMENTO)) definirParado(ev.matches); });

  /* ---------- revelação ao rolar ---------- */
  var revelar = document.querySelectorAll('.revela, .rubrica');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('visivel'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    revelar.forEach(function (el) { io.observe(el); });
  } else {
    revelar.forEach(function (el) { el.classList.add('visivel'); });
  }

  /* ---------- menu ativo ---------- */
  var links = Array.prototype.slice.call(document.querySelectorAll('.menu a'));
  if ('IntersectionObserver' in window && links.length) {
    var mapa = {};
    links.forEach(function (a) { mapa[a.getAttribute('href').slice(1)] = a; });
    var ioMenu = new IntersectionObserver(function (entradas) {
      entradas.forEach(function (en) {
        if (en.isIntersecting && mapa[en.target.id]) {
          links.forEach(function (a) { a.classList.remove('ativo'); a.removeAttribute('aria-current'); });
          mapa[en.target.id].classList.add('ativo');
          mapa[en.target.id].setAttribute('aria-current', 'true');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(mapa).forEach(function (id) { var s = document.getElementById(id); if (s) ioMenu.observe(s); });
  }

  /* ---------- início ---------- */
  var salvoMov = ler(CHAVE_MOVIMENTO);
  definirParado(salvoMov ? salvoMov === 'parado' : !!mq.matches);

  var pedido = new URLSearchParams(location.search).get('lang');
  var salvo = ler(CHAVE_IDIOMA);
  var navegador = (navigator.language || 'pt').toLowerCase();
  var inicial = pedido === 'en' || pedido === 'pt' ? pedido : (salvo === 'en' || salvo === 'pt' ? salvo : (navegador.indexOf('pt') === 0 ? 'pt' : 'en'));
  OA.aplicarIdioma(inicial);
})();

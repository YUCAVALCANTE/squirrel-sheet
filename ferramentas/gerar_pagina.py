#!/usr/bin/env python3
"""Gera index.html (o jogo, no endereço raiz, como no Coral.py e no Silk.web), ementa/index.html (a ementa completa)
e as imagens vetoriais img/icone.svg e img/glifos.svg do Squirrel.sheet.

Uso:
  python3 ferramentas/gerar_pagina.py             # regrava os arquivos
  python3 ferramentas/gerar_pagina.py --conferir  # falha se algum estiver desatualizado (CI)
"""
import html, json, math, os, random, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from conteudo import ATOS, CICLO, MISSOES, PERSONAGENS, RUBRICA, FRONTEIRAS, REFERENCIAS  # noqa: E402
import arte  # noqa: E402

RAIZ = os.path.dirname(AQUI)
URL = "https://yucavalcante.com/squirrel-sheet/"
# último mundo jogável (lido do conteúdo gerado): os textos "mundos 01 a XX" acompanham sozinhos
_MUNDOS = json.load(open(os.path.join(RAIZ, "conteudo", "mundos.json"), encoding="utf-8"))["mundos"]
ULT = [m for m in _MUNDOS if m.get("jogavel")][-1]["numero"]
TITULO = "Curso de Excel grátis do zero · Squirrel.sheet"
DESC = ("Curso de Excel e planilhas grátis, do zero e jogando: fórmulas, referências com $, SOMA, MÉDIA, SE e erros, "
        "numa planilha de verdade. Funciona para Excel e Google Planilhas.")
OG_ALT = "A esquilo Hazel segurando uma prancheta de planilha sobre papel quadriculado verde, com o nome Squirrel.sheet."
SUPABASE = "https://mssudkzjvzbbdnlwnxso.supabase.co"


def e(s):
    return html.escape(s, quote=True)


def T(pt, en, tag="span", cls="", attrs=""):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}{attrs} data-pt="{e(pt)}" data-en="{e(en)}">{e(pt)}</{tag}>'


def P(par, tag="span", cls="", attrs=""):
    return T(par[0], par[1], tag, cls, attrs)


# ---------- papel quadriculado do herói: uma planilha gigante ao fundo, com algumas células preenchidas ----------
def quadriculado(cols=22, linhas=14, semente=29):
    rnd = random.Random(semente)
    w, hgt = 1120 / cols, 760 / linhas
    linhas_v = "".join(f'<path class="q-l" d="M{x * w:.1f} 0V760"/>' for x in range(1, cols))
    linhas_h = "".join(f'<path class="q-l" d="M0 {y * hgt:.1f}H1120"/>' for y in range(1, linhas))
    celulas = []
    for k in range(26):
        c, l = rnd.randrange(cols), rnd.randrange(linhas)
        celulas.append(f'<rect class="q-c c{k % 4}" x="{c * w + 2:.1f}" y="{l * hgt + 2:.1f}" width="{w - 4:.1f}" height="{hgt - 4:.1f}" rx="2"/>')
    # uma "seleção" que anda pela grade (animada no CSS)
    return linhas_v + linhas_h + "".join(celulas) + f'<rect class="q-sel" x="{14 * w:.1f}" y="{4 * hgt:.1f}" width="{w:.1f}" height="{hgt:.1f}"/>'


def json_ld():
    secoes = []
    for ato in ATOS:
        for no, nome, cont, _m, aulas in ato["mundos"]:
            secoes.append({"@type": "Syllabus", "name": f"Mundo {no}: {nome}", "description": cont[0]})
    dado = {
        "@context": "https://schema.org",
        "@type": "Course",
        "name": "Curso de Excel grátis do zero · Squirrel.sheet",
        "description": "Aprenda Excel e planilhas do zero jogando numa planilha de verdade: células, fórmulas, referências relativas e absolutas, SOMA, MÉDIA, SE, E/OU e erros, até PROCX, tabelas dinâmicas e gráficos. 14 mundos, funciona para Excel e Google Planilhas.",
        "url": URL,
        "inLanguage": ["pt-BR", "en"],
        "isAccessibleForFree": True,
        "educationalLevel": "Iniciante",
        "teaches": ["Excel", "Planilhas", "Fórmulas de Excel", "Referência absoluta e relativa", "Função SOMA", "Função MÉDIA",
                    "Função SE", "Funções E e OU", "Erros de fórmula", "SOMASES", "PROCX", "Tabela dinâmica", "Gráficos"],
        "image": URL + "img/og.png",
        "provider": {"@type": "Organization", "name": "Code Fauna", "url": "https://yucavalcante.com/code-fauna/"},
        "author": {"@type": "Person", "name": "Yury Cavalcante", "url": "https://yucavalcante.com/"},
        "offers": {"@type": "Offer", "price": 0, "priceCurrency": "BRL", "category": "Free"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT40H"},
        "license": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
        "syllabusSections": secoes,
    }
    return json.dumps(dado, ensure_ascii=False, indent=1)


def aulas_html():
    mundos = json.load(open(os.path.join(RAIZ, "conteudo", "mundos.json"), encoding="utf-8"))["mundos"]
    itens = []
    for m in mundos:
        for mid in m.get("licoes", []):
            seo = json.load(open(os.path.join(RAIZ, "conteudo", "licoes", mid + ".json"), encoding="utf-8"))["seo"]
            pt = seo["titulo"]["pt"].split(":")[0]
            en = seo["titulo"]["en"].split(":")[0]
            itens.append(f'          <li><span class="aula-no">{m["numero"]}</span> <a href="aulas/{seo["slug"]}/">{T(pt, en)}</a></li>')
    return ('      <div class="aulas-abertas revela">\n'
            f'        <h3>{T(f"Aulas abertas dos mundos 01 a {ULT}", f"Open lessons from worlds 01 to {ULT}")}</h3>\n'
            f'        <p>{T("Cada aula explica a ideia com exemplos e leva direto para a lição jogável.", "Each lesson explains the idea with examples and takes you straight to the playable lesson.")}</p>\n'
            '        <ul>\n' + "\n".join(itens) + '\n        </ul>\n      </div>')


def mundo_html(no, nome, cont, missao, aulas, jogavel):
    selo = T("Jogável", "Playable", "span", "jogavel") if jogavel else T("Em breve", "Coming soon", "span", "embreve")
    lista = "".join(f'<li>{P(a)}</li>' for a in aulas)
    return f'''          <li class="mundo revela{' jogavel-m' if jogavel else ''}">
            <div class="mundo-topo"><svg class="glifo" aria-hidden="true"><use href="img/glifos.svg#g{no}"/></svg><span class="mundo-no">{no}</span>{selo}</div>
            <h4 lang="en">{e(nome)}</h4>
            {P(cont, "p", "comp")}
            <p class="aulas-rot">{T("Aulas", "Lessons")}</p>
            <ol class="aulas">{lista}</ol>
            <p class="dominio">{T("Missão de domínio", "Mastery mission", "span", "dom-rot")}{P(missao, "span", "dom-txt")}</p>
          </li>'''


def ato_html(k, ato):
    mundos = "\n".join(mundo_html(no, nome, cont, m, aulas, int(no) <= int(ULT)) for no, nome, cont, m, aulas in ato["mundos"])
    if ato.get("mitos"):
        itens = "".join(f"<li>{P(m)}</li>" for m in ato["mitos"])
        mitos = f'''<div class="mitos">{T("Equívocos que o ato desmonta", "Misconceptions this act takes apart", "p", "mini-tit")}<ul>{itens}</ul></div>'''
    else:
        mitos = f'''<div class="mitos">{T("Extensões opcionais", "Optional extensions", "p", "mini-tit")}{P(ato["extensoes"], "p")}</div>'''
    return f'''      <article class="ato" id="ato-{k + 1}" aria-labelledby="ato-{k + 1}-tit">
        <header class="ato-cab revela">
          {P(ato["no"], "span", "ato-no")}
          <h3 id="ato-{k + 1}-tit" lang="en">{ato["nome"]}</h3>
          {P(ato["sub"], "p", "ato-sub")}
          {P(ato["meta"], "p", "ato-meta")}
        </header>
        <ol class="mundos">
{mundos}
        </ol>
        <div class="ato-pe revela">
          <div class="checkpoint">{T("Checkpoint do ato", "Act checkpoint", "p", "mini-tit")}{P(ato["checkpoint"], "p")}</div>
          {mitos}
        </div>
      </article>'''


def cabeca_comum(prefixo=""):
    return f'''<link rel="icon" href="{prefixo}img/icone.svg" type="image/svg+xml">
<link rel="icon" href="{prefixo}img/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="{prefixo}img/apple-touch-icon.png">
<link rel="manifest" href="{prefixo}manifest.webmanifest">'''


def pagina():
    atos = "\n".join(ato_html(k, a) for k, a in enumerate(ATOS))
    aulas = aulas_html()
    ciclo = "\n".join(f'''        <li class="etapa revela"><span class="etapa-no">{k + 1}</span>{P(n, "h3")}{P(a, "p", "acao")}<p class="retorno">{P(r, "span", "ret-txt")}</p></li>'''
                      for k, (n, a, r) in enumerate(CICLO))
    missoes = "\n".join(f'''        <article class="missao revela">
          <p class="missao-topo"><span class="missao-letra">{l}</span>{T(f"Mundo {m}", f"World {m}", "span", "missao-mundo")}</p>
          {P(t, "h3")}
          {P(d, "p")}
          <p class="criterio">{T("Critério", "Criterion", "span", "crit-rot")}{P(c, "span", "crit-txt")}</p>
        </article>''' for l, m, t, d, c in MISSOES)
    pers = "\n".join(f'''        <li class="pers revela pers-{s}">
          <svg class="retrato-p" viewBox="0 0 120 120" aria-hidden="true"><use href="#retrato-{s}"/></svg>
          <h3>{n}</h3>
          {P(papel, "p", "papel")}
          {P(d, "p")}
        </li>''' for s, n, papel, d in PERSONAGENS)
    rub = "\n".join(f'''            <li><div class="rub-cab">{P(n, "span", "rub-nome")}<span class="rub-peso">{w}%</span></div><div class="rub-barra" aria-hidden="true"><span class="w{w}"></span></div>{P(d, "p", "rub-desc")}</li>'''
                    for w, n, d in RUBRICA)
    front = "\n".join(f'''          <li><a href="/{s}/">{n}</a>{P(d, "span")}</li>''' for s, n, d in FRONTEIRAS)
    refs = "\n".join(f'          <li><a href="{u}" rel="noopener">{e(n)}</a></li>' for u, n in REFERENCIAS)

    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; connect-src 'self' https://*.goatcounter.com; manifest-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{TITULO}</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#2F5D46">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
{cabeca_comum()}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="Squirrel.sheet · Organize. Calculate. Discover.">
<meta property="og:description" content="Curso de Excel grátis, do zero e jogando numa planilha de verdade: 14 mundos, de células a tabelas dinâmicas. Open source e bilíngue.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fontes/fraunces-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/squirrel.css?v=2">
<script type="application/ld+json">
{json_ld()}
</script>
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#principal" data-pt="Pular para o conteúdo" data-en="Skip to content">Pular para o conteúdo</a>
<svg class="simbolos" width="0" height="0" aria-hidden="true" focusable="false"><defs>
    {arte.simbolos()}
</defs></svg>

<header class="topo" id="topo">
  <div class="topo-in">
    <a class="voltar-cf" href="/code-fauna/"><span aria-hidden="true">&lt;</span><span class="vt"> Code Fauna</span><span class="so-leitor" data-pt=" (voltar ao ecossistema)" data-en=" (back to the ecosystem)"> (voltar ao ecossistema)</span></a>
    <a class="marca-topo" href="#inicio"><img src="img/icone.svg" alt="" width="34" height="34"><span>Squirrel<em>.sheet</em></span></a>
    <nav class="menu" aria-label="Seções" data-pt-aria-label="Seções" data-en-aria-label="Sections">
      <a href="jogar/" data-pt="Jogar" data-en="Play">Jogar</a>
      <a href="#bancada" data-pt="Experimente" data-en="Try it">Experimente</a>
      <a href="#ementa" data-pt="Ementa" data-en="Syllabus">Ementa</a>
      <a href="#ciclo" data-pt="Como funciona" data-en="How it works">Como funciona</a>
      <a href="#personagens" data-pt="Personagens" data-en="Characters">Personagens</a>
      <a href="#projeto" data-pt="Projeto final" data-en="Final project">Projeto final</a>
    </nav>
    <div class="acoes-topo">
      <button type="button" class="b-topo" id="b-movimento" aria-pressed="false"><span class="ico-mov" aria-hidden="true"></span><span class="so-leitor" id="movimento-rotulo">Pausar animações</span></button>
      <button type="button" class="b-topo b-idioma" id="b-idioma" lang="en" aria-label="EN, switch to English">EN</button>
    </div>
  </div>
</header>

<main id="principal">
  <section class="heroi" id="inicio" aria-labelledby="titulo">
    <svg class="quadriculado" viewBox="0 0 1120 760" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{quadriculado()}</svg>
    <div class="heroi-in">
      <div class="heroi-texto">
        <p class="sobretitulo"><span>Code Fauna</span><span>Nº 29</span><span>Studio</span><span data-pt="Planilhas" data-en="Spreadsheets">Planilhas</span></p>
        <h1 id="titulo"><span class="marca">Squirrel<em>.sheet</em></span> <span class="h1-busca" data-pt="Curso de Excel grátis do zero" data-en="A free Excel course from zero">Curso de Excel grátis do zero</span></h1>
        <p class="lema" lang="en">Organize. Calculate. Discover.</p>
        <p class="lead" data-pt="O armazém da Hazel perdeu o controle do estoque e do orçamento. Ao lado da esquilo, você constrói planilhas que respondem problemas reais: fórmulas que se atualizam sozinhas, o cifrão que segura uma célula, SOMA, MÉDIA, SE e os erros que a planilha usa para avisar. Tudo numa planilha de verdade, que serve para o Excel e para o Google Planilhas." data-en="Hazel's warehouse has lost control of its stock and budget. Alongside the squirrel, you build spreadsheets that answer real problems: formulas that update themselves, the dollar sign that holds a cell, SUM, AVERAGE, IF and the errors a spreadsheet uses to warn you. All in a real spreadsheet, for Excel and Google Sheets alike.">O armazém da Hazel perdeu o controle do estoque e do orçamento. Ao lado da esquilo, você constrói planilhas que respondem problemas reais: fórmulas que se atualizam sozinhas, o cifrão que segura uma célula, SOMA, MÉDIA, SE e os erros que a planilha usa para avisar. Tudo numa planilha de verdade, que serve para o Excel e para o Google Planilhas.</p>
        <div class="heroi-acoes">
          <a class="cta" href="jogar/"><span data-pt="Jogar os mundos 01 a {ULT}" data-en="Play worlds 01 to {ULT}">Jogar os mundos 01 a {ULT}</span> <span aria-hidden="true">→</span></a>
          <a class="cta fantasma" href="#ementa"><span data-pt="Ver a ementa" data-en="See the syllabus">Ver a ementa</span> <span aria-hidden="true">↓</span></a>
        </div>
        <p class="selo"><span class="ponto" aria-hidden="true"></span><span data-pt="Mundos 01 a {ULT} jogáveis · gratuito, open source, em português e inglês" data-en="Worlds 01 to {ULT} playable · free, open source, in Portuguese and English">Mundos 01 a {ULT} jogáveis · gratuito, open source, em português e inglês</span></p>
      </div>
      <figure class="heroi-arte">
        <svg class="hazel-heroi" viewBox="0 0 240 240" role="img" aria-labelledby="hazel-tit">
          <title id="hazel-tit" data-pt="Hazel, a esquilo dona do armazém, segurando uma prancheta com uma planilha" data-en="Hazel, the squirrel who runs the warehouse, holding a clipboard with a spreadsheet">Hazel, a esquilo dona do armazém, segurando uma prancheta com uma planilha</title>
          {arte.hazel("hazel animado", pose="prancheta")}
        </svg>
        <div class="folhas" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>
      </figure>
    </div>
  </section>

  <section class="faixa-numeros" aria-label="O jogo em números" data-pt-aria-label="O jogo em números" data-en-aria-label="The game in numbers">
    <ul>
      <li class="revela"><strong>14</strong><span data-pt="mundos" data-en="worlds">mundos</span></li>
      <li class="revela"><strong>56</strong><span data-pt="aulas" data-en="lessons">aulas</span></li>
      <li class="revela"><strong>4</strong><span data-pt="atos" data-en="acts">atos</span></li>
      <li class="revela"><strong>2</strong><span data-pt="idiomas de fórmula (SOMA e SUM)" data-en="formula languages (SOMA and SUM)">idiomas de fórmula (SOMA e SUM)</span></li>
      <li class="revela"><strong>R$ 0</strong><span data-pt="para sempre" data-en="forever">para sempre</span></li>
    </ul>
  </section>

  <section class="bancada" id="bancada" aria-labelledby="bancada-tit">
    <div class="wrap">
      <div class="bancada-cab">
        <p class="rotulo" data-pt="Experimente · Mundo 02" data-en="Try it · World 02">Experimente · Mundo 02</p>
        <h2 id="bancada-tit" data-pt="O reajuste que fugiu" data-en="The price rise that ran away">O reajuste que fugiu</h2>
        <p data-pt="O reajuste de 10% está em B1. Escolha uma fórmula para C4 e copie para baixo. Sem o cifrão, a referência ao reajuste anda junto e os outros preços não sobem. Com $B$1, todos acompanham. Depois mude o reajuste." data-en="The 10% price rise is in B1. Choose a formula for C4 and copy it down. Without the dollar sign, the reference to the rise moves along and the other prices don't go up. With $B$1, they all follow. Then change the rise.">O reajuste de 10% está em B1. Escolha uma fórmula para C4 e copie para baixo. Sem o cifrão, a referência ao reajuste anda junto e os outros preços não sobem. Com $B$1, todos acompanham. Depois mude o reajuste.</p>
      </div>
      <div class="bancada-corpo" id="demo-planilha">
        <div class="painel">
          <div class="demo-grade-rol" tabindex="0" role="region" aria-label="Planilha de exemplo" data-pt-aria-label="Planilha de exemplo" data-en-aria-label="Sample spreadsheet"><table class="demo-grade" id="demo-grade"></table></div>
          <p class="demo-msg" id="demo-msg" aria-live="polite"></p>
        </div>
        <div class="controles">
          <fieldset class="demo-op">
            <legend data-pt="Fórmula em C4" data-en="Formula in C4">Fórmula em C4</legend>
            <label><input type="radio" name="demo-f" value="rel" checked> <code>=B4*(1+B1)</code></label>
            <label><input type="radio" name="demo-f" value="abs"> <code>=B4*(1+$B$1)</code></label>
          </fieldset>
          <p class="demo-campo"><label for="demo-reaj" data-pt="Reajuste em B1 (%)" data-en="Price rise in B1 (%)">Reajuste em B1 (%)</label> <input id="demo-reaj" type="number" min="0" max="100" step="1" value="10" inputmode="numeric"></p>
          <div class="botoes">
            <button type="button" class="b" id="demo-copiar" data-pt="Copiar C4 para baixo" data-en="Copy C4 down">Copiar C4 para baixo</button>
            <button type="button" class="b fantasma" id="demo-formulas" aria-pressed="false" data-pt="Mostrar fórmulas" data-en="Show formulas">Mostrar fórmulas</button>
          </div>
          <p class="nota-sim" data-pt="O $ prende o endereço: copiado para baixo, $B$1 continua $B$1." data-en="The $ locks the address: copied down, $B$1 stays $B$1.">O $ prende o endereço: copiado para baixo, $B$1 continua $B$1.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="ementa" id="ementa" aria-labelledby="ementa-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="Ementa" data-en="Syllabus">Ementa</p>
        <h2 id="ementa-tit" data-pt="Catorze mundos, cinquenta e seis aulas" data-en="Fourteen worlds, fifty-six lessons">Catorze mundos, cinquenta e seis aulas</h2>
        <p data-pt="Da primeira célula à planilha que outra pessoa consegue auditar. Cada mundo tem conceitos curtos, exemplos resolvidos, prática numa planilha de verdade e um desafio de transferência. O começo é fácil de propósito: a primeira lição leva dois minutos. A revisão espaçada traz de volta os erros que você já cometeu, sem punir ausências." data-en="From the first cell to a spreadsheet someone else can audit. Each world has short concepts, worked examples, practice in a real spreadsheet and a transfer challenge. The start is easy on purpose: the first lesson takes two minutes. Spaced review brings back the mistakes you've already made, without punishing absences.">Da primeira célula à planilha que outra pessoa consegue auditar. Cada mundo tem conceitos curtos, exemplos resolvidos, prática numa planilha de verdade e um desafio de transferência. O começo é fácil de propósito: a primeira lição leva dois minutos. A revisão espaçada traz de volta os erros que você já cometeu, sem punir ausências.</p>
      </div>
{atos}
{aulas}
    </div>
  </section>

  <section class="ciclo" id="ciclo" aria-labelledby="ciclo-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="Como funciona" data-en="How it works">Como funciona</p>
        <h2 id="ciclo-tit" data-pt="Uma missão em cinco etapas" data-en="A mission in five steps">Uma missão em cinco etapas</h2>
        <p data-pt="O ciclo do GDD: observar, prever, experimentar, interpretar e transferir. Antes de copiar uma fórmula, você diz o que espera; depois o jogo testa a sua fórmula com outros números, porque resultado certo hoje não prova que a planilha está certa. XP registra prática, mas não substitui domínio, e não há cronômetro." data-en="The GDD's cycle: observe, predict, experiment, interpret and transfer. Before copying a formula, you say what you expect; then the game tests your formula with other numbers, because a right result today doesn't prove the spreadsheet is right. XP records practice but doesn't replace mastery, and there's no timer.">O ciclo do GDD: observar, prever, experimentar, interpretar e transferir. Antes de copiar uma fórmula, você diz o que espera; depois o jogo testa a sua fórmula com outros números, porque resultado certo hoje não prova que a planilha está certa. XP registra prática, mas não substitui domínio, e não há cronômetro.</p>
      </div>
      <ol class="etapas">
{ciclo}
      </ol>
      <div class="secao-cab sub">
        <h2 class="h2-menor" data-pt="Missões de exemplo" data-en="Sample missions">Missões de exemplo</h2>
      </div>
      <div class="missoes">
{missoes}
      </div>
    </div>
  </section>

  <section class="personagens" id="personagens" aria-labelledby="pers-tit">
    <div class="wrap">
      <div class="secao-cab">
        <p class="rotulo" data-pt="Personagens" data-en="Characters">Personagens</p>
        <h2 id="pers-tit" data-pt="Sem vilão. Só um armazém bagunçado." data-en="No villain. Just a messy warehouse.">Sem vilão. Só um armazém bagunçado.</h2>
        <p data-pt="A Hazel guia, mas não resolve. A Tâmia erra do jeito que todo iniciante erra: digita o número dentro da fórmula e esquece o cifrão. Errar é parte do caminho: cada resposta errada vem explicada e você tenta de novo." data-en="Hazel guides, but doesn't solve. Tâmia makes the mistakes every beginner makes: she types numbers inside formulas and forgets the dollar sign. Getting it wrong is part of the way: every wrong answer is explained and you try again.">A Hazel guia, mas não resolve. A Tâmia erra do jeito que todo iniciante erra: digita o número dentro da fórmula e esquece o cifrão. Errar é parte do caminho: cada resposta errada vem explicada e você tenta de novo.</p>
      </div>
      <ul class="lista-pers">
{pers}
      </ul>
    </div>
  </section>

  <section class="projeto" id="projeto" aria-labelledby="projeto-tit">
    <div class="wrap projeto-in">
      <div>
        <p class="rotulo" data-pt="Projeto final" data-en="Final project">Projeto final</p>
        <h2 id="projeto-tit" data-pt="O orçamento do armazém" data-en="The warehouse budget">O orçamento do armazém</h2>
        <p data-pt="O projeto final do GDD: construir uma planilha de orçamento e acompanhamento de vendas, com fórmulas auditáveis, resumo e visualização, e explicar pelo menos uma limitação da solução." data-en="The GDD's final project: build a budget and sales-tracking spreadsheet, with auditable formulas, a summary and a chart, and explain at least one limitation of the solution.">O projeto final do GDD: construir uma planilha de orçamento e acompanhamento de vendas, com fórmulas auditáveis, resumo e visualização, e explicar pelo menos uma limitação da solução.</p>
        <p class="conclusao" data-pt="A aprovação exige os critérios essenciais. Erros críticos, como número digitado dentro de fórmula ou soma que conta a mesma venda duas vezes, não são compensados por XP nem por outros acertos. Dá para refazer quantas vezes quiser." data-en="Passing requires the essential criteria. Critical errors, such as a number typed inside a formula or a sum that counts the same sale twice, aren't offset by XP or other correct answers. You can redo it as many times as you like.">A aprovação exige os critérios essenciais. Erros críticos, como número digitado dentro de fórmula ou soma que conta a mesma venda duas vezes, não são compensados por XP nem por outros acertos. Dá para refazer quantas vezes quiser.</p>
        <p class="nota" data-pt="Certificado de conclusão de curso livre; não equivale a uma qualificação profissional regulamentada." data-en="A non-formal course completion certificate; it isn't equivalent to a regulated professional qualification.">Certificado de conclusão de curso livre; não equivale a uma qualificação profissional regulamentada.</p>
      </div>
      <figure class="rubrica">
        <figcaption data-pt="Rubrica (peso de cada dimensão, total 100%)" data-en="Rubric (weight of each dimension, 100% total)">Rubrica (peso de cada dimensão, total 100%)</figcaption>
        <ul>
{rub}
        </ul>
      </figure>
    </div>
  </section>

  <section class="publico" aria-labelledby="publico-tit">
    <div class="wrap publico-in">
      <div>
        <p class="rotulo" data-pt="Para quem é" data-en="Who it is for">Para quem é</p>
        <h2 id="publico-tit" data-pt="Não precisa saber nada antes" data-en="You don't need to know anything first">Não precisa saber nada antes</h2>
        <p data-pt="Para quem nunca abriu uma planilha, para quem usa Excel só para fazer lista e para quem quer parar de fazer conta na calculadora e digitar o resultado. Útil no trabalho, nos estudos e para organizar as próprias contas. As fórmulas aparecem em português (SOMA, SE) ou em inglês (SUM, IF), conforme o idioma escolhido." data-en="For anyone who has never opened a spreadsheet, who uses Excel just to make lists, or who wants to stop working things out on a calculator and typing in the result. Useful at work, in your studies and for organising your own finances. Formulas appear in Portuguese (SOMA, SE) or English (SUM, IF), depending on the language you choose.">Para quem nunca abriu uma planilha, para quem usa Excel só para fazer lista e para quem quer parar de fazer conta na calculadora e digitar o resultado. Útil no trabalho, nos estudos e para organizar as próprias contas. As fórmulas aparecem em português (SOMA, SE) ou em inglês (SUM, IF), conforme o idioma escolhido.</p>
        <p data-pt="Acessível por princípio: a planilha funciona inteira pelo teclado (setas, Enter, Esc), tem foco visível, texto alternativo, contraste adequado e nenhum cronômetro. A planilha do jogo é um subconjunto pensado para ensinar: não alegamos compatibilidade total com o Excel ou o Google Planilhas." data-en="Accessible by principle: the spreadsheet works entirely from the keyboard (arrows, Enter, Esc), with visible focus, text alternatives, adequate contrast and no timers. The game's spreadsheet is a subset designed for teaching: we don't claim full compatibility with Excel or Google Sheets.">Acessível por princípio: a planilha funciona inteira pelo teclado (setas, Enter, Esc), tem foco visível, texto alternativo, contraste adequado e nenhum cronômetro. A planilha do jogo é um subconjunto pensado para ensinar: não alegamos compatibilidade total com o Excel ou o Google Planilhas.</p>
      </div>
      <div>
        <h3 data-pt="Como ele conversa com os outros jogos" data-en="How it fits with the other games">Como ele conversa com os outros jogos</h3>
        <ul class="fronteiras">
{front}
        </ul>
        <p class="nota" data-pt="Studio Experience Nº 29 da Code Fauna: experiência profissional especial, fora das trilhas obrigatórias e sem pré-requisito." data-en="Code Fauna Studio Experience No. 29: a special professional experience, outside the required tracks and with no prerequisites.">Studio Experience Nº 29 da Code Fauna: experiência profissional especial, fora das trilhas obrigatórias e sem pré-requisito.</p>
      </div>
    </div>
  </section>
</main>

<footer class="rodape">
  <div class="wrap rodape-in">
    <div>
      <p class="marca-rodape"><img src="img/icone.svg" alt="" width="40" height="40"><span>Squirrel<em>.sheet</em></span></p>
      <p data-pt="Um jogo da Code Fauna, coleção gratuita e open source de jogos para aprender tecnologia. Projeto de Yury Cavalcante." data-en="A Code Fauna game, a free and open source collection of games to learn tech. A project by Yury Cavalcante.">Um jogo da Code Fauna, coleção gratuita e open source de jogos para aprender tecnologia. Projeto de Yury Cavalcante.</p>
      <p class="links-rodape"><a href="/code-fauna/" data-pt="Todos os jogos" data-en="All games">Todos os jogos</a> <a href="https://github.com/YUCAVALCANTE/squirrel-sheet">GitHub</a> <a href="/code-fauna/privacidade/" data-pt="Privacidade" data-en="Privacy">Privacidade</a> <a href="/code-fauna/termos/" data-pt="Termos de uso" data-en="Terms of use">Termos de uso</a></p>
    </div>
    <div>
      <p class="mini-tit" data-pt="Referências do currículo" data-en="Curriculum references">Referências do currículo</p>
      <ul class="refs">
{refs}
      </ul>
    </div>
    <div>
      <p class="mini-tit" data-pt="Licenças" data-en="Licenses">Licenças</p>
      <p data-pt="Código sob AGPL-3.0. Textos e arte sob CC BY-NC-SA 4.0: use em aulas e projetos sem fins lucrativos, citando a fonte, mas não venda. Fontes sob SIL OFL." data-en="Code under AGPL-3.0. Text and art under CC BY-NC-SA 4.0: use it in classes and non-profit projects with credit, but do not sell it. Fonts under SIL OFL.">Código sob AGPL-3.0. Textos e arte sob CC BY-NC-SA 4.0: use em aulas e projetos sem fins lucrativos, citando a fonte, mas não venda. Fontes sob SIL OFL.</p>
      <p class="lema-rodape" lang="en">Different worlds. Different languages. One journey.</p>
    </div>
  </div>
</footer>

<script src="js/squirrel.js"></script>
<script type="module" src="js/bancada.js"></script>
</body>
</html>
'''


def prefixar(pagina_html, prefixo="../"):
    """A ementa mora em /ementa/: endereços relativos ganham ../ (o jogo é a raiz)."""
    pagina_html = pagina_html.replace('href="jogar/"', 'href="../"')
    return re.sub(r'(href|src)="(?!https?:|/|#|data:|mailto:|\.\./)([^"]+)"', lambda m: f'{m.group(1)}="{prefixo}{m.group(2)}"', pagina_html)


def ementa():
    pg = prefixar(pagina())
    pg = pg.replace(f'<link rel="canonical" href="{URL}">', f'<link rel="canonical" href="{URL}ementa/">')
    pg = pg.replace(f'<link rel="alternate" hreflang="pt-BR" href="{URL}">', f'<link rel="alternate" hreflang="pt-BR" href="{URL}ementa/">')
    pg = pg.replace(f'<meta property="og:url" content="{URL}">', f'<meta property="og:url" content="{URL}ementa/">')
    pg = pg.replace(f"<title>{TITULO}</title>", "<title>Ementa do Squirrel.sheet · curso de Excel grátis do zero</title>")
    return pg


def jogo():
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: https://*.goatcounter.com; font-src 'self'; connect-src 'self' {SUPABASE} https://*.goatcounter.com; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{TITULO}</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#2F5D46">
<meta name="color-scheme" content="light">
<link rel="canonical" href="{URL}">
<link rel="alternate" hreflang="pt-BR" href="{URL}">
{cabeca_comum()}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Code Fauna">
<meta property="og:title" content="Squirrel.sheet · curso de Excel grátis, jogando">
<meta property="og:description" content="Excel e planilhas do zero, jogando numa planilha de verdade: fórmulas, cifrão, SOMA, MÉDIA, SE e erros. Grátis, open source e bilíngue.">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{URL}img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fontes/fraunces-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fontes/atkinson-hyperlegible-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/jogo.css?v=2">
<link rel="stylesheet" href="css/armazem.css?v=1">
<link rel="modulepreload" href="js/jogo/app.js">
<script type="application/ld+json">
{json_ld()}
</script>
<script src="/code-fauna/js/medicao.js" defer></script>
</head>
<body>
<a class="pular" href="#app">Pular para o conteúdo / Skip to content</a>
<svg class="simbolos" width="0" height="0" aria-hidden="true" focusable="false"><defs>
    {arte.simbolos()}
    {arte.glifos_simbolos()}
    {arte.icone_simbolo()}
</defs></svg>
<template id="tpl-hazel"><svg viewBox="0 0 240 240">{arte.hazel("hazel", "v")}</svg></template>
<header id="topo" class="topo"></header>
<main id="app" tabindex="-1">
  <div class="envelope carregando">
{bloco_seo()}
  </div>
</main>
<div id="anuncio" class="visualmente-oculto" aria-live="polite"></div>
<script type="module" src="js/jogo/app.js"></script>
</body>
</html>
'''


def bloco_seo():
    """Texto de verdade no HTML do jogo, antes do JavaScript (para quem busca e para quem está sem JavaScript).
    Gerado do conteúdo: os 14 mundos e as aulas abertas dos mundos jogáveis."""
    mundos = json.load(open(os.path.join(RAIZ, "conteudo", "mundos.json"), encoding="utf-8"))["mundos"]
    itens = []
    for m in mundos:
        if m.get("jogavel"):
            itens.append(f'      <li><strong>Mundo {m["numero"]} · {e(m["titulo"]["pt"])}</strong>: {e(m["competencia"]["pt"])}</li>')
        else:
            itens.append(f'      <li>Mundo {m["numero"]} · {e(m["nome"])} (em breve): {e(m["competencia"]["pt"])}</li>')
    aulas = []
    for m in mundos:
        for mid in m.get("licoes", []):
            seo = json.load(open(os.path.join(RAIZ, "conteudo", "licoes", mid + ".json"), encoding="utf-8"))["seo"]
            aulas.append(f'      <li><a href="aulas/{seo["slug"]}/">{e(seo["titulo"]["pt"].split(":")[0])}</a></li>')
    return f'''    <h1>Squirrel.sheet: curso de Excel grátis do zero, jogando</h1>
    <p>Aprenda Excel e planilhas do zero no armazém da esquilo Hazel, numa planilha de verdade: células e endereços, a primeira fórmula, copiar para baixo, o cifrão ($B$1), SOMA, MÉDIA, MÍNIMO, MÁXIMO, porcentagem, SE, E, OU e os erros #DIV/0!, #NOME? e #REF!. Gratuito, open source, em português e inglês, e serve para o Excel e para o Google Planilhas. Abrindo o armazém…</p>
    <h2>Para quem é</h2>
    <p>Para quem nunca abriu uma planilha ou só usa para fazer listas. A primeira lição leva dois minutos e não pede nenhum conhecimento antes.</p>
    <h2>Os 14 mundos</h2>
    <ol>
{chr(10).join(itens)}
    </ol>
    <h2>Aulas abertas</h2>
    <ul>
{chr(10).join(aulas)}
    </ul>
    <p><a href="ementa/">Ver a ementa completa / See the full syllabus</a></p>
    <noscript><p>O jogo precisa de JavaScript ligado. / The game needs JavaScript enabled.</p></noscript>'''


def main():
    alvos = {
        "index.html": jogo(),
        os.path.join("ementa", "index.html"): ementa(),
        os.path.join("img", "icone.svg"): arte.ICONE,
        os.path.join("img", "glifos.svg"): arte.glifos_svg(),
    }
    conferir = "--conferir" in sys.argv
    falhou = False
    for rel, saida in alvos.items():
        alvo = os.path.join(RAIZ, rel)
        if conferir:
            atual = open(alvo, encoding="utf-8").read() if os.path.exists(alvo) else ""
            if atual != saida:
                print(f"{rel} está desatualizado: rode python3 ferramentas/gerar_pagina.py")
                falhou = True
            continue
        os.makedirs(os.path.dirname(alvo), exist_ok=True)
        with open(alvo, "w", encoding="utf-8") as f:
            f.write(saida)
        print(f"{rel} gerado")
    if conferir:
        if falhou:
            sys.exit(1)
        print("página, jogo e imagens em dia")


if __name__ == "__main__":
    main()

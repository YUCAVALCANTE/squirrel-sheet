"""Arte do Squirrel.sheet em SVG, desenhada à mão em código (sem imagens externas).

Hazel (esquilo-vermelho, dona do armazém e guia) e Tâmia (tâmia aprendiz), na paleta do jogo:
verde-floresta #2F5D46, verde #3E7D5A, areia #F3E9D2, areia escura #E2D2AE, ruivo #C8693A e âmbar #C98B2B.
Estética do GDD: papel quadriculado e interfaces editoriais, verde e areia.
Usado por gerar_pagina.py (ementa e jogo) e gerar_aulas.py.
"""

TINTA = "#1F2A24"
VERDE_ESC = "#2F5D46"
VERDE = "#3E7D5A"
VERDE_CLARO = "#A8CFAE"
AREIA = "#F3E9D2"
AREIA_ESC = "#E2D2AE"
RUIVO = "#C8693A"
RUIVO_SOMBRA = "#9E4B26"
RUIVO_CLARO = "#E3925E"
CREME = "#F8E7CB"
ROSA = "#E7A08C"


def hazel(classe="hazel", com_id=""):
    """A esquilo inteira (viewBox 0 0 240 240), sentada, segurando uma prancheta de planilha.
    Partes animáveis: .cauda, .corpo-hazel, .cabeca, .orelha (o1, o2), .pupilas, .palp, .braco (prancheta)."""
    ident = f' id="{com_id}"' if com_id else ""
    return f'''<g class="{classe}"{ident}>
  <ellipse class="sombra-chao" cx="122" cy="226" rx="74" ry="7" fill="{TINTA}" opacity=".12"/>
  <g class="cauda">
    <path d="M146 216C196 220 232 182 226 128C221 82 190 46 152 52C124 57 120 92 146 100C166 106 180 120 178 142C176 168 160 186 136 194Z" fill="{RUIVO}"/>
    <path d="M196 70C214 88 224 112 222 140C219 176 196 204 160 212C188 196 204 172 206 142C208 112 200 88 196 70Z" fill="{RUIVO_SOMBRA}" opacity=".45"/>
    <path d="M156 62C176 58 196 72 206 94M150 80C168 76 186 88 194 106M172 120C182 138 182 160 170 178" stroke="{RUIVO_CLARO}" stroke-width="5" stroke-linecap="round" fill="none" opacity=".75"/>
  </g>
  <g class="corpo-hazel">
    <path d="M86 216C74 182 80 142 120 132C160 142 166 182 154 216Z" fill="{RUIVO}"/>
    <ellipse cx="120" cy="184" rx="24" ry="30" fill="{CREME}"/>
    <ellipse cx="100" cy="217" rx="16" ry="7.5" fill="{RUIVO_SOMBRA}"/><ellipse cx="141" cy="217" rx="16" ry="7.5" fill="{RUIVO_SOMBRA}"/>
    <g class="braco">
      <g transform="rotate(-7 120 168)">
        <rect x="96" y="148" width="48" height="40" rx="4" fill="#FFFDF6" stroke="{VERDE_ESC}" stroke-width="2.5"/>
        <path d="M96 161h48M96 174h48M112 148v40M128 148v40" stroke="{VERDE_CLARO}" stroke-width="1.6"/>
        <rect x="113.5" y="162.5" width="13" height="10" fill="{VERDE}" opacity=".85"/>
        <rect x="111" y="143" width="18" height="8" rx="2.5" fill="{VERDE_ESC}"/>
      </g>
      <ellipse cx="94" cy="170" rx="9" ry="11" fill="{RUIVO_SOMBRA}"/><ellipse cx="147" cy="164" rx="9" ry="11" fill="{RUIVO_SOMBRA}"/>
    </g>
  </g>
  <g class="cabeca">
    <g class="orelha o1"><path d="M84 82L88 40L114 70Z" fill="{RUIVO}"/><path d="M90 74L92 52L106 70Z" fill="{ROSA}"/><path d="M88 42L84 30M88 42L93 31" stroke="{RUIVO_SOMBRA}" stroke-width="3.5" stroke-linecap="round"/></g>
    <g class="orelha o2"><path d="M156 82L152 40L126 70Z" fill="{RUIVO}"/><path d="M150 74L148 52L134 70Z" fill="{ROSA}"/><path d="M152 42L156 30M152 42L147 31" stroke="{RUIVO_SOMBRA}" stroke-width="3.5" stroke-linecap="round"/></g>
    <path d="M78 104C78 76 96 60 120 60S162 76 162 104C162 128 144 142 120 142S78 128 78 104Z" fill="{RUIVO}"/>
    <path d="M150 70C160 80 164 92 162 106C160 124 150 136 134 140C148 128 154 112 152 96C151 86 151 78 150 70Z" fill="{RUIVO_SOMBRA}" opacity=".35"/>
    <path d="M94 72C102 66 110 63 118 63" stroke="#fff" stroke-width="4.5" stroke-linecap="round" fill="none" opacity=".4"/>
    <ellipse cx="120" cy="120" rx="30" ry="20" fill="{CREME}"/>
    <g class="olhos">
      <ellipse cx="104" cy="100" rx="10.5" ry="11.5" fill="#fff"/><ellipse cx="136" cy="100" rx="10.5" ry="11.5" fill="#fff"/>
      <g class="pupilas"><circle cx="105" cy="102" r="7" fill="{TINTA}"/><circle cx="137" cy="102" r="7" fill="{TINTA}"/>
      <circle cx="107.5" cy="98.5" r="2.4" fill="#fff"/><circle cx="139.5" cy="98.5" r="2.4" fill="#fff"/></g>
      <g class="palpebras" fill="{RUIVO}"><rect x="92" y="87" width="25" height="0" class="palp"/><rect x="124" y="87" width="25" height="0" class="palp"/></g>
    </g>
    <path d="M93 86Q104 81 113 87M127 87Q136 81 147 86" stroke="{RUIVO_SOMBRA}" stroke-width="3" stroke-linecap="round" fill="none"/>
    <path d="M115 113Q120 109 125 113Q122 118 120 118Q118 118 115 113Z" fill="{TINTA}"/>
    <path d="M120 118V123M120 123Q114 128 109 124M120 123Q126 128 131 124" stroke="{TINTA}" stroke-width="2.2" stroke-linecap="round" fill="none"/>
    <rect x="117" y="124" width="6" height="5" rx="1.2" fill="#fff" stroke="{TINTA}" stroke-width="1"/>
    <ellipse cx="94" cy="118" rx="6" ry="3.6" fill="{ROSA}" opacity=".7"/><ellipse cx="146" cy="118" rx="6" ry="3.6" fill="{ROSA}" opacity=".7"/>
    <path d="M86 118l-12-3M86 122l-12 2M154 118l12-3M154 122l12 2" stroke="{RUIVO_SOMBRA}" stroke-width="1.6" stroke-linecap="round" opacity=".6"/>
  </g>
</g>'''


def tamia():
    """Tâmia aprendiz (viewBox 0 0 120 120): listras na cabeça, bochechas cheias e um lápis atrás da orelha."""
    return f'''<g class="tamia">
  <path d="M30 120C28 96 40 84 60 82C80 84 92 96 90 120Z" fill="#B07A48"/>
  <ellipse cx="60" cy="106" rx="14" ry="14" fill="{CREME}"/>
  <path d="M34 40L38 18L52 34Z" fill="#B07A48"/><path d="M38 34L40 24L48 33Z" fill="{ROSA}"/>
  <path d="M86 40L82 18L68 34Z" fill="#B07A48"/><path d="M82 34L80 24L72 33Z" fill="{ROSA}"/>
  <path d="M74 20L96 4" stroke="{VERDE}" stroke-width="5" stroke-linecap="round"/><path d="M96 4L99 2" stroke="#F4C77A" stroke-width="5" stroke-linecap="round"/>
  <path d="M26 58C26 36 42 26 60 26S94 36 94 58C94 76 80 88 60 88S26 76 26 58Z" fill="#B07A48"/>
  <path d="M60 27V48M50 29C48 38 49 46 52 52M70 29C72 38 71 46 68 52" stroke="#5A3A22" stroke-width="3.4" stroke-linecap="round" fill="none"/>
  <path d="M30 60C32 50 40 46 46 50M90 60C88 50 80 46 74 50" stroke="{CREME}" stroke-width="5" stroke-linecap="round" fill="none"/>
  <ellipse cx="38" cy="72" rx="11" ry="9" fill="{CREME}"/><ellipse cx="82" cy="72" rx="11" ry="9" fill="{CREME}"/>
  <ellipse cx="49" cy="58" rx="6.5" ry="7.5" fill="#fff"/><ellipse cx="71" cy="58" rx="6.5" ry="7.5" fill="#fff"/>
  <circle cx="50" cy="60" r="4.4" fill="{TINTA}"/><circle cx="72" cy="60" r="4.4" fill="{TINTA}"/>
  <circle cx="51.6" cy="57.8" r="1.5" fill="#fff"/><circle cx="73.6" cy="57.8" r="1.5" fill="#fff"/>
  <path d="M57 68Q60 66 63 68Q61.5 71 60 71Q58.5 71 57 68Z" fill="{TINTA}"/>
  <path d="M60 71V74M60 74Q56 77 53 75M60 74Q64 77 67 75" stroke="{TINTA}" stroke-width="1.6" stroke-linecap="round" fill="none"/>
</g>'''


def simbolos():
    """Símbolos <symbol> para reutilizar com <use>: a Hazel inteira e os retratos redondos das duas."""
    return f'''<symbol id="hazel" viewBox="0 0 240 240">{hazel()}</symbol>
    <symbol id="retrato-hazel" viewBox="0 0 120 120"><circle cx="60" cy="60" r="57" fill="{AREIA}" stroke="{VERDE_ESC}" stroke-width="2.5"/><clipPath id="corte-retrato-hazel"><circle cx="60" cy="60" r="55.5"/></clipPath><g clip-path="url(#corte-retrato-hazel)"><svg x="2" y="4" width="116" height="116" viewBox="50 26 140 140"><use href="#hazel" x="0" y="0" width="240" height="240"/></svg></g></symbol>
    <symbol id="retrato-tamia" viewBox="0 0 120 120"><circle cx="60" cy="60" r="57" fill="#EDF3E6" stroke="{VERDE}" stroke-width="2.5"/><clipPath id="corte-retrato-tamia"><circle cx="60" cy="60" r="55.5"/></clipPath><g clip-path="url(#corte-retrato-tamia)"><svg x="6" y="10" width="108" height="108" viewBox="0 0 120 120">{tamia()}</svg></g></symbol>'''


# Ícone do app: o rosto da Hazel sobre papel quadriculado verde, com uma célula selecionada
ICONE = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="{VERDE_ESC}"/>
<path d="M0 16H64M0 32H64M0 48H64M16 0V64M32 0V64M48 0V64" stroke="{VERDE}" stroke-width="1.4"/>
<rect x="44" y="44" width="16" height="16" fill="none" stroke="#F4C77A" stroke-width="2.4" rx="1"/>
<path d="M17 26L19 9L29 21Z" fill="{RUIVO}"/><path d="M47 26L45 9L35 21Z" fill="{RUIVO}"/>
<path d="M20 22L21 14L26 20Z" fill="{ROSA}"/><path d="M44 22L43 14L38 20Z" fill="{ROSA}"/>
<path d="M14 34C14 23 22 17 32 17S50 23 50 34C50 44 42 50 32 50S14 44 14 34Z" fill="{RUIVO}"/>
<ellipse cx="32" cy="41" rx="11" ry="7.5" fill="{CREME}"/>
<ellipse cx="25.5" cy="32" rx="4.4" ry="4.8" fill="#fff"/><ellipse cx="38.5" cy="32" rx="4.4" ry="4.8" fill="#fff"/>
<circle cx="26" cy="33" r="2.8" fill="{TINTA}"/><circle cx="39" cy="33" r="2.8" fill="{TINTA}"/>
<path d="M30 38.5Q32 37 34 38.5Q33 40.5 32 40.5Q31 40.5 30 38.5Z" fill="{TINTA}"/>
</svg>
'''

# Glifos dos 14 mundos (traço, 32×32) e emblemas das personagens
GLIFOS = {
    "01": '<rect x="4" y="4" width="24" height="24" rx="2"/><path d="M12 4v24M20 4v24M4 12h24M4 20h24"/><rect x="12" y="12" width="8" height="8" fill="currentColor" stroke="none" opacity=".55"/>',
    "02": '<rect x="4" y="4" width="10" height="10" rx="1.5"/><rect x="18" y="18" width="10" height="10" rx="1.5"/><path d="M14 9h6a3 3 0 0 1 3 3v6"/><path d="M20 15l3 3 3-3"/>',
    "03": '<path d="M24 6H8l9 10-9 10h16"/>',
    "04": '<circle cx="6" cy="16" r="2.4"/><path d="M8.4 16H14l6-8h6M14 16l6 8h6"/><path d="M23 5l3 3-3 3M23 21l3 3-3 3"/>',
    "05": '<path d="M4 26L11 6l7 20M7 19h8"/><path d="M24 6v20M21 6h6M21 26h6"/>',
    "06": '<path d="M4 6h24l-9 11v8l-6 3V17z"/>',
    "07": '<path d="M4 7h12M4 13h8M4 19h6"/><circle cx="20" cy="19" r="6"/><path d="M24.5 23.5L29 28"/>',
    "08": '<rect x="4" y="4" width="9" height="9" rx="1.5"/><path d="M13 8.5h15M8.5 13v15"/><rect x="17" y="17" width="11" height="11" rx="1.5" opacity=".55"/>',
    "09": '<path d="M21 3l-7 13"/><path d="M8 15l9 4-3 9H4l1-8z"/><path d="M25 12v5M22.5 14.5h5"/>',
    "10": '<rect x="4" y="4" width="10" height="10" rx="1.5"/><path d="M19 7h6v6M25 7l-7 7"/><path d="M4 19v7h7"/><rect x="17" y="17" width="11" height="11" rx="1.5" opacity=".55"/>',
    "11": '<path d="M4 28h24"/><rect x="6" y="17" width="5" height="11"/><rect x="14" y="10" width="5" height="18"/><rect x="22" y="5" width="5" height="23"/>',
    "12": '<rect x="3" y="11" width="8" height="10" rx="1.5"/><rect x="21" y="11" width="8" height="10" rx="1.5"/><path d="M11 16h10M17 12l4 4-4 4"/>',
    "13": '<circle cx="14" cy="14" r="9"/><path d="M10 14l3 3 5-6"/><path d="M21 21l7 7"/>',
    "14": '<path d="M18 3L7 18h8l-2 11 12-16h-8z"/>',
}
EMBLEMAS = {
    "hazel": '<path d="M9 13L10 4l6 6M23 13l-1-9-6 6"/><path d="M7 17c0-6 4-9 9-9s9 3 9 9-4 9-9 9-9-3-9-9z"/><circle cx="13" cy="16" r="1.2"/><circle cx="19" cy="16" r="1.2"/><path d="M26 22c3-2 4-8 1-12"/>',
    "tamia": '<path d="M8 18c0-7 4-11 8-11s8 4 8 11-4 9-8 9-8-2-8-9z"/><path d="M16 8v7M12.5 9c-1 3-1 5 0 7M19.5 9c1 3 1 5 0 7"/><circle cx="13" cy="19" r="1.1"/><circle cx="19" cy="19" r="1.1"/>',
}


def glifos_simbolos():
    return "".join(f'<symbol id="g{k}" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</g></symbol>'
                   for k, v in GLIFOS.items())


def icone_simbolo():
    """O ícone do app como símbolo (#icone-app) para o topo do jogo."""
    corpo = ICONE.split(">", 1)[1].rsplit("</svg>", 1)[0]
    return f'<symbol id="icone-app" viewBox="0 0 64 64">{corpo}</symbol>'


def glifos_svg():
    simb = [f'<symbol id="g{k}" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</g></symbol>'
            for k, v in GLIFOS.items()]
    simb += [f'<symbol id="e-{k}" viewBox="0 0 32 32"><g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{v}</g></symbol>'
             for k, v in EMBLEMAS.items()]
    return ('<svg xmlns="http://www.w3.org/2000/svg">\n<!-- Squirrel.sheet: glifos dos 14 mundos e emblemas das personagens (CC BY-NC-SA 4.0) -->\n'
            + "\n".join(simb) + "\n</svg>\n")

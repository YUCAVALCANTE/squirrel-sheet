"""Arte do Squirrel.sheet em SVG, desenhada à mão em código (camadas gravadas por armazem.py).

Hazel (esquilo-vermelho, dona do armazém e guia) e Tâmia (tâmia aprendiz), na paleta do jogo:
verde-floresta #2F5D46, verde #3E7D5A, areia #F3E9D2, areia escura #E2D2AE, ruivo #C8693A e âmbar #C98B2B.
Estética do GDD: papel quadriculado e interfaces editoriais, verde e areia. As duas são recortes de papel (papel.py).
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


def hazel(classe="hazel", com_id="", pose="noz"):
    """A esquilo inteira (viewBox 0 0 240 240), de perfil, em papel recortado (papel.py, imagens de armazem.py).
    As camadas são imagens prontas, então a cauda, a cabeça e os olhos se mexem sem custo. Partes: .cauda, .corpo-hazel, .cabeca, .pupilas, .palp."""
    ident = f' id="{com_id}"' if com_id else ""

    def camada(nome):
        return f'<image href="img/armazem/hazel-{nome}.webp" x="0" y="-16" width="240" height="256"/>'
    return f'''<g class="{classe}"{ident}>
  <ellipse class="sombra-chao" cx="112" cy="236" rx="86" ry="6" fill="{TINTA}" opacity=".14"/>
  <g class="cauda">{camada("cauda")}</g>
  <g class="corpo-hazel">{camada(pose)}</g>
  <g class="cabeca">{camada("cabeca")}
    <g class="olhos"><g class="pupilas"><circle cx="179" cy="80" r="7.4" fill="{TINTA}"/><circle cx="181.8" cy="77" r="2.5" fill="#fff"/><circle cx="176.6" cy="83" r="1.2" fill="#fff" opacity=".7"/></g>
      <g fill="#C9632F"><rect x="167" y="69" width="23" height="0" class="palp"/></g></g>
  </g>
</g>'''


def tamia():
    """Tâmia aprendiz (viewBox 0 0 120 120), de perfil, com as listras das costas."""
    return '<image class="tamia" href="img/armazem/tamia.webp" x="0" y="0" width="120" height="120"/>'


def simbolos():
    """Símbolos <symbol> para reutilizar com <use>: a Hazel inteira e os retratos redondos das duas."""
    return f'''<symbol id="hazel" viewBox="0 0 240 240">{hazel()}</symbol>
    <symbol id="retrato-hazel" viewBox="0 0 120 120"><circle cx="60" cy="60" r="57" fill="{AREIA}" stroke="{VERDE_ESC}" stroke-width="2.5"/><clipPath id="corte-retrato-hazel"><circle cx="60" cy="60" r="55.5"/></clipPath><g clip-path="url(#corte-retrato-hazel)"><svg x="2" y="4" width="116" height="116" viewBox="102 -8 134 134"><use href="#hazel" x="0" y="0" width="240" height="240"/></svg></g></symbol>
    <symbol id="retrato-tamia" viewBox="0 0 120 120"><circle cx="60" cy="60" r="57" fill="#EDF3E6" stroke="{VERDE}" stroke-width="2.5"/><clipPath id="corte-retrato-tamia"><circle cx="60" cy="60" r="55.5"/></clipPath><g clip-path="url(#corte-retrato-tamia)"><svg x="6" y="10" width="108" height="108" viewBox="0 0 120 120">{tamia()}</svg></g></symbol>'''


# Ícone do app: o rosto da Hazel sobre papel quadriculado verde, com uma célula selecionada
ICONE = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<clipPath id="ic-corte"><rect width="64" height="64" rx="14"/></clipPath><g clip-path="url(#ic-corte)"><rect width="64" height="64" fill="{VERDE_ESC}"/>
<path d="M0 16H64M0 32H64M0 48H64M16 0V64M32 0V64M48 0V64" stroke="{VERDE}" stroke-width="1.4"/>
<path d="M4 66C4 50 10 42 20 41L42 50C46 56 46 62 45 66Z" fill="#C9632F" stroke="{CREME}" stroke-width="1"/><path d="M34 49C42 51 46 58 45 66H33C31 58 31 53 34 49Z" fill="{CREME}"/>
<path d="M33 20C32 13 33 8 34 1L38 6L41 2C42 9 42 15 40 20Z" fill="#A44A20" stroke="{CREME}" stroke-width=".8"/>
<path d="M12 39C8 27 17 17 31 17C41 17 47 24 52 29.500C55 33.500 53 37 49 38C43 42 36 47 27 47C19 47 14 45 12 39Z" fill="#C9632F" stroke="{CREME}" stroke-width="1"/>
<path d="M31 41C37 36 45 34 51 36.500C48 41 40 46 28 46.500Z" fill="{CREME}"/>
<path d="M18 23C14 13 17 6 21 3C27 7 29 15 27 22Z" fill="#C9632F" stroke="{CREME}" stroke-width=".9"/><path d="M21 20C19 14 20 10 22 8C25 11 26 16 25 20Z" fill="{CREME}"/>
<circle cx="35.500" cy="29.500" r="4.600" fill="{CREME}"/><circle cx="36" cy="29.500" r="3.500" fill="{TINTA}"/><circle cx="37.200" cy="28.200" r="1.200" fill="#fff"/>
<path d="M49.500 29.500C52.500 28.500 55 31 54 33.500C52 34.500 49.500 32.500 49.500 29.500Z" fill="{TINTA}"/></g>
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

"""Papel quadriculado recortado: a técnica da arte do Squirrel.sheet.

Cada peça é um pedaço de papel de caderno colorido: a pauta quadriculada aparece na cor, a borda mostra o miolo claro
do papel cortado à tesoura e uma sombra curta separa as camadas. DEFS precisa estar na página (ou no SVG) uma vez.
"""
import math

CORES = dict(mata='#2F5D46', verde='#4F8A63', folha='#8DB57E', claro='#BFD6A8', areia='#EBDCB6', palha='#D9C08A', madeira='#96683F',
             casca='#6B4A30', oco='#3A2A20', ruivo='#C9632F', ruivo2='#A44A20', creme='#F9EBD2', ambar='#DD9E3A', noz='#A86B35',
             papel='#FFFDF6', azul='#5E8FA3', vermelho='#B8432F', tinta='#1F2A24')
CLARAS = {'folha', 'claro', 'areia', 'palha', 'creme', 'papel', 'ambar'}


def _pauta(nome, cor, ang):
    return (f'<pattern id="pq-{nome}{ang}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate({ang})">'
            f'<path d="M0 .5H9M.5 0V9" stroke="{cor}" stroke-width="1" fill="none"/></pattern>')


ANG = (0, 8, 30, 71)
DEFS = ('<filter id="corte" x="-12%" y="-12%" width="124%" height="130%" color-interpolation-filters="sRGB">'
        '<feTurbulence type="fractalNoise" baseFrequency=".055" numOctaves="2" seed="7" result="r"/>'
        '<feDisplacementMap in="SourceGraphic" in2="r" scale="2.4" xChannelSelector="R" yChannelSelector="G" result="p"/>'
        '<feMorphology in="p" operator="dilate" radius=".9" result="g"/><feComponentTransfer in="g" result="alfa"><feFuncR type="linear" slope="0" intercept="1"/><feFuncG type="linear" slope="0" intercept=".985"/><feFuncB type="linear" slope="0" intercept=".94"/></feComponentTransfer>'
        '<feGaussianBlur in="alfa" stdDeviation="1.9" result="b"/><feOffset in="b" dx="1.300" dy="2.800" result="o"/>'
        '<feColorMatrix in="o" type="matrix" values="0 0 0 0 .10  0 0 0 0 .08  0 0 0 0 .05  0 0 0 .42 0" result="s"/>'
        '<feMerge><feMergeNode in="s"/><feMergeNode in="alfa"/><feMergeNode in="p"/></feMerge></filter>'
        + ''.join(_pauta('c', 'rgba(31,42,36,.13)', a) + _pauta('e', 'rgba(255,255,255,.17)', a) for a in ANG))


def peca(d, cor, ang=0, extra=''):
    """Um pedaço de papel. `d` é um caminho SVG; `cor`, um nome de CORES; `ang`, o giro da pauta."""
    pauta = 'c' if cor in CLARAS else 'e'
    return f'<g filter="url(#corte)"{extra}><path d="{d}" fill="{CORES.get(cor, cor)}"/><path d="{d}" fill="url(#pq-{pauta}{ang})"/></g>'


def lapis(d, cor='#1F2A24', w=1.6, op=.8):
    return f'<path d="{d}" fill="none" stroke="{CORES.get(cor, cor)}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="round" stroke-linejoin="round"/>'


def g(t, *c):
    return f'<g transform="{t}">{"".join(c)}</g>'


def n(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def disco(x, y, r, ry=None):
    ry = ry or r
    return f'M{n(x - r)} {n(y)}a{n(r)} {n(ry)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(ry)} 0 1 0 {n(-2 * r)} 0Z'


def ret(x, y, w, h):
    return f'M{n(x)} {n(y)}h{n(w)}v{n(h)}h{n(-w)}Z'


# ---------- frutos ----------
def bolota(x, y, k=1, a=0):
    """Glande do carvalho: corpo liso com ponta e a cúpula de escamas em cima."""
    return g(f'translate({n(x)} {n(y)}) rotate({a}) scale({k})', peca('M-9-2C-9 9-4 15 0 18C4 15 9 9 9-2Z', 'ambar', 30),
             peca('M-11-1C-12-9-6-13 0-13S12-9 11-1C6 2-6 2-11-1Z', 'casca', 30), lapis('M0-13Q0-17 3-19', 'casca', 2.4, 1))


def avela(x, y, k=1, a=0):
    """Avelã: redonda, com o disco claro na base e o bico."""
    return g(f'translate({n(x)} {n(y)}) rotate({a}) scale({k})', peca('M0-13C9-9 12-2 10 5C8 11 4 12 0 12S-8 11-10 5C-12-2-9-9 0-13Z', 'noz', 8),
             peca('M-9 6C-5 3 5 3 9 6C6 12-6 12-9 6Z', 'palha', 8), lapis('M-3-8Q-6-2-5 2M3-8Q6-2 5 2', 'creme', 1, .5))


def folha(x, y, k=1, a=0, cor='folha'):
    """Folha de carvalho, com os lóbulos arredondados."""
    return g(f'translate({n(x)} {n(y)}) rotate({a}) scale({k})',
             peca('M0 26C-3 20-9 21-10 15C-16 14-14 7-9 6C-17 4-15-5-8-5C-13-10-7-16-3-13C-3-19 3-19 3-13C7-16 13-10 8-5C15-5 17 4 9 6C14 7 16 14 10 15C9 21 3 20 0 26Z', cor, 71), lapis('M0 32V-10M0 14l-6-4M0 14l6-4M0 4l-7-5M0 4l7-5', 'tinta', 1, .4))


# ---------- a Hazel: esquilo-vermelho (Sciurus vulgaris) de perfil ----------
def pata(x, y, a=0):
    """A mão, mais escura, com os dedos marcados."""
    return g(f'translate({x} {y}) rotate({a})', peca('M-10-6C-6-10 4-10 9-6C13-2 13 4 9 7C3 10-6 9-10 6Z', 'ruivo2', 8), lapis('M3-5L10-4M3 0H11M3 5L9 5', 'creme', 1.3, .6))


def braco(pose):
    if pose == 'prancheta':
        return (g('rotate(8 196 150)', peca(ret(178, 118, 46, 58), 'madeira', 0), peca(ret(182, 124, 38, 48), 'papel', 0), peca(ret(191, 132.500, 9, 9), 'verde', 0), lapis('M186 124V172M182 142h38M182 158h38M207 124v48', 'verde', 1.2, .7))
                + peca('M146 132C160 128 176 136 188 146C196 152 192 162 182 160C168 158 152 158 144 150Z', 'ruivo', 30) + pata(186, 154, 12))
    if pose == 'aponta':
        return (g('rotate(38 214 96)', peca('M208 60L214 46L220 60V112H208Z', 'ambar', 0), peca('M208 60L214 46L220 60Z', 'creme', 0), peca(ret(208, 104, 12, 10), 'vermelho', 0))
                + peca('M144 134C158 130 176 124 190 112C198 104 208 112 202 121C190 138 164 154 146 152Z', 'ruivo', 30) + pata(199, 116, -38))
    if pose == 'pensa':
        return peca('M146 138C160 140 172 138 184 124C190 116 200 120 198 130C192 150 164 162 146 154Z', 'ruivo', 30) + pata(191, 124, -48)
    if pose == 'festa':
        return peca('M144 134C160 130 182 128 200 118C208 114 214 124 207 131C190 146 166 156 146 154Z', 'ruivo', 30) + avela(221, 112, 1.3, 16) + pata(208, 124, -28)
    return avela(199, 141, 1.35, 14) + peca('M146 130C160 126 180 134 192 143C200 150 194 160 184 157C170 155 154 156 144 150Z', 'ruivo', 30) + pata(188, 151, 10)


def hazel(pose='noz', classe='hazel', com_id=''):
    """viewBox 0 0 240 240, virada para a direita. Partes que se mexem: .cauda, .corpo-hazel, .cabeca, .orelha, .pupilas, .palpebras, .braco."""
    ident = f' id="{com_id}"' if com_id else ''
    return f'''<g class="{classe}"{ident}>
  <g class="cauda">{peca('M112 224C62 236 18 204 22 152C24 116 54 98 57 70C59 50 44 38 26 42C40 14 86 10 102 42C116 74 94 104 90 136C87 166 100 186 120 194Z', 'ruivo2', 30)}{peca('M106 214C70 218 38 194 40 154C42 122 70 104 74 74C76 56 70 42 62 34C82 34 94 48 94 66C94 92 78 112 74 140C71 172 86 192 108 200Z', 'ruivo', 8)}{lapis('M54 160Q56 190 84 206M62 128Q58 150 62 170M80 78Q82 100 68 122M84 50Q92 64 86 84M72 186Q80 200 100 206', 'creme', 1.8, .55)}</g>
  <g class="corpo-hazel">{peca('M106 228C82 196 90 148 122 122C138 108 154 106 164 112C180 126 182 152 174 178C170 200 172 214 164 228Z', 'ruivo', 71)}{peca('M164 116C181 132 181 160 171 188C165 204 155 200 153 184C151 158 150 134 164 116Z', 'creme', 0)}
    {peca('M108 230C92 198 106 170 134 172C160 174 164 204 150 222L178 225C190 227 190 237 178 238H116Z', 'ruivo', 8)}{lapis('M124 186Q146 184 148 206M176 238v-6M182 237v-6', 'ruivo2', 2, .7)}
    <g class="braco">{braco(pose)}</g></g>
  <g class="cabeca"><g class="orelha o2">{peca('M168 62C166 42 172 30 180 24C188 34 190 48 184 62Z', 'ruivo2', 30)}{peca('M173 36C171 25 173 14 178 4C180 10 181 14 181 18C183 14 186 11 190 9C190 19 189 29 187 38Z', 'ruivo2', 30)}</g>
    {peca('M126 100C120 72 140 52 168 53C190 54 205 70 215 82C222 91 217 99 208 101C196 109 182 121 160 121C141 121 129 113 126 100Z', 'ruivo', 0)}{peca('M170 107C182 97 200 92 214 97C207 106 190 118 163 120Z', 'creme', 0)}
    <g class="orelha o1">{peca('M140 66C132 42 138 26 147 18C159 28 164 46 160 62Z', 'ruivo', 30)}{peca('M146 58C142 44 144 34 148 29C154 36 156 48 154 58Z', 'creme', 0)}{peca('M139 33C136 20 138 8 144-2C146 4 147 9 147 14C149 8 153 3 157 1C157 12 157 22 155 32C150 25 144 25 139 33Z', 'ruivo2', 30)}</g>
    <g class="olhos">{peca(disco(178, 80, 10.500, 10), 'creme', 0)}<g class="pupilas"><circle cx="179" cy="80" r="7.400" fill="{CORES['tinta']}"/><circle cx="181.800" cy="77" r="2.500" fill="#fff"/><circle cx="176.600" cy="83" r="1.200" fill="#fff" fill-opacity=".7"/></g>
      <g class="palpebras" fill="{CORES['ruivo']}"><rect x="167" y="69" width="23" height="0" class="palp"/></g></g>
    <path d="M209 81C215 79 221 84 219 90C215 92 210 88 209 81Z" fill="{CORES['tinta']}"/>{lapis('M216 92Q213 98 205 99M196 97l20 8M194 101l16 11', 'tinta', 1.5, .65)}</g>
</g>'''


# ---------- os 14 nichos: cada um guarda o assunto do mundo (caixa de 100 x 100, chão em y=94) ----------
def pote(x, y, w, h, cor, tampa='madeira'):
    return peca(ret(x, y - h, w, h), 'claro', 0) + peca(ret(x + 3, y - h * .62, w - 6, h * .62 - 3), cor, 30) + peca(ret(x - 2, y - h - 7, w + 4, 9), tampa, 8)


def nicho(k):
    if k == 1:  # a bandeja dividida em casas: cada bolota tem um endereço
        return peca(ret(12, 34, 76, 60), 'madeira', 0) + ''.join(peca(ret(17 + i * 23, 39 + j * 26, 20, 23), 'areia', 0) for i in range(3) for j in range(2)) + bolota(27, 52, .62) + bolota(73, 52, .62) + avela(50, 78, .72) + bolota(73, 78, .62)
    if k == 2:  # dois potes ligados por um fio: um depende do outro
        return pote(10, 94, 30, 44, 'ambar') + pote(60, 94, 30, 44, 'ambar') + lapis('M25 42C30 14 70 14 75 42', 'vermelho', 3, 1) + peca('M42 12h16v13l-8 7-8-7Z', 'papel', 0) + lapis('M46 20h8', 'vermelho', 2, 1)
    if k == 3:  # a balança de dois pratos
        return peca('M34 94L42 84H58L66 94Z', 'madeira', 0) + peca(ret(47, 28, 6, 58), 'madeira', 0) + peca('M12 32L50 22L88 32V37L50 28L12 37Z', 'ambar', 8) + lapis('M16 35L8 60M16 35L30 60M84 35L70 60M84 35L92 60', 'papel', 1.6, .9) + bolota(16, 50, .5) + avela(25, 53, .55) + peca('M4 60H34C32 72 6 72 4 60Z', 'verde', 0) + avela(76, 53, .55) + avela(86, 53, .55) + peca('M66 60H96C94 72 68 72 66 60Z', 'verde', 0)
    if k == 4:  # o sino do alerta e as duas plaquinhas, sim e não
        return peca('M50 12C68 14 72 34 72 52L80 62H20L28 52C28 34 32 14 50 12Z', 'ambar', 0) + peca(disco(50, 67, 7), 'casca', 0) + peca(ret(10, 76, 36, 18), 'verde', 0) + peca(ret(54, 76, 36, 18), 'vermelho', 0) + lapis('M21 85l5 5 9-10M65 80l14 10M79 80l-14 10', 'papel', 3, 1)
    if k == 5:  # etiquetas de letras e o calendário
        return peca(ret(34, 24, 56, 70), 'papel', 0) + peca(ret(34, 24, 56, 18), 'vermelho', 0) + peca(ret(66, 58, 12, 12), 'ambar', 0) + lapis('M44 18v12M80 18v12', 'casca', 3, 1) + lapis('M42 52h40M42 64h40M42 76h40M42 88h40', 'tinta', 1.4, .35) + g('rotate(-10 28 72)', peca('M6 62L16 52H46V84H6Z', 'palha', 0), lapis('M20 78L27 58L34 78M23 72h8', 'tinta', 3, .9))
    if k == 6:  # a peneira que deixa passar só o que serve
        return bolota(34, 26, .7, -20) + avela(54, 22, .8) + bolota(70, 28, .7, 25) + peca('M10 38H90L62 62H38Z', 'verde', 0) + lapis('M22 44h56M31 51h38M38 57h24M36 40l8 20M50 40v20M64 40l-8 20', 'papel', 1.3, .7) + avela(50, 76, .6) + peca(ret(28, 82, 44, 12), 'madeira', 0)
    if k == 7:  # o quadro de chaves: cada código acha a sua
        c = peca(ret(12, 16, 76, 78), 'madeira', 0)
        for i, cor in enumerate(('ambar', 'papel', 'ambar')):
            x = 28 + i * 22
            c += peca(ret(x - 8, 24, 16, 11), 'papel', 0) + peca(f'M{x - 7} 46a7 7 0 1 1 9 6.700V80H{x + 7}V74H{x + 2}V68H{x + 6}V62H{x + 2}V80H{x - 2}V52.700A7 7 0 0 1 {x - 7} 46Z', cor if i != 1 else 'verde', 0)
        return c + lapis('M24 30h8M46 30h8M68 30h8', 'tinta', 1.6, .6)
    if k == 8:  # um saco só que despeja muitas nozes
        return peca('M8 46C10 30 30 24 46 32L60 58C64 78 54 94 36 94C16 94 6 70 8 46Z', 'palha', 30) + peca('M40 30L56 24L66 48L58 60Z', 'areia', 8) + lapis('M20 50q8 8 4 24M34 44q10 12 8 34', 'casca', 1.6, .5) + avela(68, 60, .7) + bolota(74, 76, .7, 40) + avela(60, 82, .72) + bolota(88, 82, .66, 80) + avela(76, 88, .6)
    if k == 9:  # a vassoura e o balde
        return g('rotate(14 66 50)', peca(ret(63, 4, 6, 58), 'madeira', 0), peca('M54 60H78L84 94H48Z', 'palha', 71), lapis('M58 66L54 92M66 66V92M74 66L78 92', 'casca', 1.6, .6), peca(ret(53, 58, 26, 8), 'vermelho', 0)) + lapis('M12 62Q27 34 42 62', 'papel', 2.400, .9) + peca('M8 60H46L41 94H13Z', 'azul', 0) + folha(26, 52, .5, 30)
    if k == 10:  # o porta-temperos que gira
        return peca(ret(47, 12, 6, 82), 'madeira', 0) + peca('M16 88H84L78 95H22Z', 'madeira', 8) + peca('M20 50H80L76 56H24Z', 'madeira', 8) + pote(22, 88, 15, 22, 'ambar') + pote(43, 88, 15, 22, 'folha') + pote(64, 88, 15, 22, 'vermelho') + pote(28, 50, 15, 20, 'folha') + pote(58, 50, 15, 20, 'ambar') + lapis('M34 14C40 6 60 6 66 14M66 14l-7-1M66 14l1-7', 'papel', 2.4, 1)
    if k == 11:  # pilhas de avelãs que sobem como um gráfico de colunas
        return ''.join(avela(20 + i * 20, 86 - j * 15, .68, (i * 7 + j * 11) % 9 - 4) for i, q in enumerate((1, 2, 4, 5)) for j in range(q)) + peca(ret(8, 92, 84, 5), 'madeira', 0) + lapis('M14 66L40 48L60 22L84 8', 'vermelho', 2.4, .9)
    if k == 12:  # a esteira que repete os mesmos passos
        return peca('M8 14H44L34 36H18Z', 'verde', 0) + peca(ret(20, 36, 12, 12), 'mata', 0) + bolota(26, 62, .5) + avela(52, 66, .62) + avela(76, 66, .62) + peca('M12 76H88a8 8 0 0 1 0 16H12a8 8 0 0 1 0-16Z', 'casca', 0) + ''.join(peca(disco(x, 84, 5), 'palha', 0) for x in (16, 39, 62, 85)) + lapis('M56 30h26M82 30l-7-6M82 30l-7 6', 'papel', 3, 1)
    if k == 13:  # o livro de contas sob a lupa
        return peca('M8 40C22 32 38 34 50 42C62 34 78 32 92 40V92C78 86 62 88 50 94C38 88 22 86 8 92Z', 'papel', 0) + lapis('M50 42V94M16 50h26M16 60h26M16 70h26M58 50h26M58 60h26', 'tinta', 1.3, .4) + peca('M72 70L92 90L86 96L66 76Z', 'madeira', 0) + f'<circle cx="60" cy="58" r="20" fill="#DCEBEA" fill-opacity=".75"/>' + peca('M38 58a22 22 0 1 0 44 0a22 22 0 1 0-44 0ZM43 58a17 17 0 1 1 34 0a17 17 0 1 1-34 0Z', 'ambar', 0, ' fill-rule="evenodd"') + lapis('M51 58l6 7 12-14', 'vermelho', 4, 1)
    # 14: a máquina de corda que faz sozinha, com a engrenagem à vista
    dente = ''.join(('M' if i == 0 else 'L') + f'{n(44 + math.cos(i * math.tau / 32) * (22 if i // 2 % 2 else 16))} {n(58 + math.sin(i * math.tau / 32) * (22 if i // 2 % 2 else 16))}' for i in range(32)) + 'Z'
    return peca(ret(12, 28, 64, 66), 'azul', 0) + peca(ret(26, 12, 26, 16), 'madeira', 8) + peca(dente, 'ambar', 8) + peca(disco(44, 58, 6), 'casca', 0) + peca('M76 54H88V40H94V60H76Z', 'casca', 0) + peca(disco(91, 38, 6), 'vermelho', 0) + peca(ret(20, 84, 48, 7), 'papel', 0)


def tamia():
    """A Tâmia (Tamias), de perfil: menor, cinco listras escuras nas costas, bochecha cheia. viewBox 0 0 120 120."""
    listra = lapis('M36 74C38 58 50 50 62 50M30 84C32 62 46 44 64 43M43 82C44 70 52 60 62 58', 'casca', 3, .95) + lapis('M33 79C35 60 48 47 63 46.500', 'creme', 2.4, .9)
    return (peca('M34 104C12 104 4 82 10 58C14 44 26 44 26 56C26 74 28 84 42 90Z', 'noz', 30) + lapis('M16 62C16 82 22 94 36 98', 'casca', 2.6, .9) + peca('M36 108C24 80 38 46 66 42C84 48 84 78 78 108Z', 'noz', 8) + listra
            + peca('M72 60C86 70 84 92 76 106C68 104 66 78 72 60Z', 'creme', 0) + peca('M38 109C32 92 44 82 58 86C68 92 68 102 64 107L84 108C89 110 88 114 82 114H42Z', 'noz', 71)
            + peca('M56 26C54 16 60 10 66 12C72 16 72 24 70 30Z', 'noz', 30) + peca('M50 46C48 30 62 20 78 22C92 24 100 34 105 41C108 46 104 50 98 50C92 60 82 64 70 62C58 62 51 56 50 46Z', 'noz', 0)
            + peca('M72 52C80 44 94 44 100 49C94 60 82 64 72 60Z', 'creme', 0) + lapis('M56 36C66 28 84 28 96 36M58 48C66 44 74 44 80 46', 'casca', 2.6, .9) + lapis('M62 40C70 35 80 34 90 37', 'creme', 2.4, .9)
            + f'<circle cx="82" cy="40" r="4.600" fill="{CORES["tinta"]}"/><circle cx="83.600" cy="38.200" r="1.500" fill="#fff"/><path d="M101 40C105 39 108 43 106 46C103 46 101 44 101 40Z" fill="{CORES["tinta"]}"/>'
            + peca('M72 70C80 70 88 74 92 78C94 84 88 86 84 84C78 84 72 82 70 80Z', 'noz', 30))

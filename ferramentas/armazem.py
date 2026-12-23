"""Desenha o armazém da Hazel em papel quadriculado recortado e grava as imagens em img/armazem/.

Peças e técnica em papel.py. Precisa do Node com o Playwright (o mesmo dos testes) e do Pillow:
  python3 ferramentas/armazem.py
As medidas dos nichos (NICHOS_PC e NICHOS_CEL) são as mesmas do css/armazem.css.
"""
import json
import os
import random
import subprocess
import tempfile

from papel import CORES, DEFS, avela, bolota, disco, folha, g, hazel, lapis, n, nicho, peca, pote, ret, tamia

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SAIDA = os.path.join(RAIZ, 'img', 'armazem')
PC = dict(l=1920, a=480, x0=594, y0=112, cw=106, ch=122)
CEL = dict(l=390, a=452, x0=34, y0=60, cw=86, ch=88)


def onda(pontos, base):
    """Contorno suave que passa pelos pontos e fecha embaixo, em `base`."""
    d = f'M{n(pontos[0][0])} {n(base)}L{n(pontos[0][0])} {n(pontos[0][1])}'
    for (x0, y0), (x1, y1) in zip(pontos, pontos[1:]):
        m = (x0 + x1) / 2
        d += f'C{n(m)} {n(y0)} {n(m)} {n(y1)} {n(x1)} {n(y1)}'
    return d + f'V{n(base)}Z'


def ramo(x, y, k, a, cor, sem):
    r = random.Random(sem)
    return ''.join(folha(x + r.uniform(-34, 34) * k, y + r.uniform(-16, 16) * k, k * r.uniform(.8, 1.15), a + r.uniform(-60, 60), cor) for _ in range(5))


def pinheiro(x, y, k, cor):
    return g(f'translate({x} {y}) scale({k})', peca('M-5 0V-22H5V0Z', 'casca', 0), peca('M-34-16L0-70L34-16Z', cor, 8), peca('M-27-46L0-96L27-46Z', cor, 30), peca('M-19-76L0-118L19-76Z', cor, 8))


def carvalhinho(x, y, k, cor):
    return g(f'translate({x} {y}) scale({k})', peca('M-6 0L-4-50H4L6 0Z', 'casca', 0),
             peca('M-44-44C-60-60-48-84-32-84C-34-108-6-118 6-104C24-114 44-100 40-82C58-76 56-48 38-44C20-34-24-34-44-44Z', cor, 30))


def estante(m, colunas, linhas, rotulos, alt_ult=None, mesclada=None):
    """A estante com 14 nichos: letras em cima, números do lado, como uma planilha."""
    x0, y0, cw, ch = m['x0'], m['y0'], m['cw'], m['ch']
    alturas = [ch] * (linhas - 1) + [alt_ult or ch]
    larg, alt = cw * colunas, sum(alturas)
    prat = 22 if rotulos else 7
    s = ''
    tons = ('#4B3525', '#53392A', '#463224', '#573D2B')
    k = 0
    y = y0
    for j in range(linhas):
        h = alturas[j]
        for i in range(colunas):
            x = x0 + i * cw
            if mesclada and (i, j) >= mesclada and j == mesclada[1]:
                if i == mesclada[0]:
                    s += f'<path d="{ret(x, y, cw * (colunas - i), h)}" fill="#4B3525"/><path d="{ret(x, y, cw * (colunas - i), h)}" fill="url(#pq-e0)" opacity=".6"/>'
                continue
            k += 1
            s += f'<path d="{ret(x, y, cw, h)}" fill="{tons[(i * 3 + j) % 4]}"/><path d="{ret(x, y, cw, h)}" fill="url(#pq-e0)" opacity=".6"/><path d="{ret(x, y, cw, 13)}" fill="#000" opacity=".22"/>'
            e = min(cw - 12, h - prat - 9) / 100
            s += g(f'translate({n(x + (cw - 100 * e) / 2)} {n(y + h - prat - 95 * e)}) scale({round(e, 3)})', nicho(k))
        y += h
    y = y0
    for j in range(linhas + 1):
        if j:
            y += alturas[j - 1]
            s += peca(ret(x0 - 5, y - prat, larg + 10, prat), 'madeira', 0)
    for i in range(1, colunas):
        ate = alt - (alturas[-1] if mesclada and i > mesclada[0] else 0)
        s += peca(ret(x0 + i * cw - 3, y0, 6, ate - prat), 'madeira', 0)
    s += peca(ret(x0 - 5, y0 - 21, larg + 10, 21), 'areia', 0) + peca(ret(x0 - 25, y0 - 21, 21, alt + 21), 'areia', 0)
    txt = 'font-family="DejaVu Sans Mono,monospace" font-weight="700" font-size="12" fill="#33483B" text-anchor="middle"'
    s += ''.join(f'<text x="{n(x0 + (i + .5) * cw)}" y="{y0 - 6}" {txt}>{"ABCDEFG"[i]}</text>' for i in range(colunas))
    y = y0
    for j in range(linhas):
        s += f'<text x="{x0 - 14.5}" y="{n(y + alturas[j] / 2)}" {txt}>{j + 1}</text>'
        y += alturas[j]
    return s


def cena_pc():
    s = f'<rect width="1920" height="480" fill="{CORES["areia"]}"/><rect width="1920" height="480" fill="url(#pq-c0)"/>'
    s += peca(disco(1580, 118, 52), '#F3C671', 8) + peca('M120 118C110 96 140 84 154 96C164 74 204 78 206 100C226 98 232 120 214 124H134C126 124 122 122 120 118Z', 'papel', 0) + peca('M1690 84C1682 66 1706 58 1718 68C1728 48 1760 54 1762 72C1780 70 1784 90 1768 92H1702C1696 92 1692 90 1690 84Z', 'papel', 0) + peca('M392 74C386 60 404 54 414 62C422 48 446 52 448 66C460 66 462 80 450 82H402C396 82 394 80 392 74Z', 'papel', 0)
    s += peca(onda([(-20, 270), (180, 214), (430, 290), (700, 236), (960, 300), (1240, 238), (1500, 280), (1740, 206), (1940, 262)], 500), 'claro', 8)
    s += ''.join(pinheiro(*p) for p in ((64, 330, .8, 'folha'), (128, 338, 1.05, 'verde'), (1846, 322, 1, 'verde'), (1782, 330, .76, 'folha'), (1470, 330, .72, 'folha')))
    s += peca(onda([(-20, 330), (240, 292), (500, 344), (960, 330), (1400, 344), (1660, 296), (1940, 338)], 500), 'folha', 30)
    s += carvalhinho(240, 352, .95, 'verde') + carvalhinho(1662, 356, 1.05, 'verde') + carvalhinho(414, 360, .5, 'mata')
    s += peca(onda([(-20, 398), (300, 372), (620, 398), (960, 392), (1300, 398), (1600, 374), (1940, 400)], 500), 'verde', 71)
    # o carvalho: tronco enorme, com as raízes abertas no chão
    s += peca('M560-20C552 90 548 230 540 330C532 388 500 414 436 440C480 446 520 440 552 430C560 446 552 462 540 480H1380C1372 462 1362 446 1370 430C1404 442 1450 448 1494 440C1430 414 1392 388 1382 330C1374 230 1370 90 1360-20Z', 'casca', 30)
    s += lapis('M546 400C530 420 506 430 480 436M1376 400C1392 420 1418 432 1444 436M700 396C692 410 698 420 692 430M1220 396C1228 408 1220 418 1226 430M960 392C954 406 962 414 957 426', '#3E2A1B', 3, .6)
    s += peca('M548 108C540 60 600 58 660 62C780 52 900 60 1010 54C1120 60 1240 52 1300 64C1364 60 1374 90 1368 150C1374 230 1372 290 1366 344C1362 386 1310 384 1240 382C1100 390 940 380 800 388C700 380 620 390 572 378C540 368 550 300 546 236C548 190 544 150 548 108Z', 'palha', 8)
    s += lapis('M556 112C550 72 610 68 670 70C800 62 920 68 1010 63M1366 160C1370 240 1366 300 1358 342M560 250C560 320 556 362 580 370', 'madeira', 1.8, .7)
    s += peca('M556 112C552 74 610 70 664 72C780 64 900 72 1010 66C1120 72 1240 64 1300 76C1354 72 1362 100 1356 152C1362 230 1360 290 1354 340C1350 374 1304 372 1240 370C1100 376 940 370 800 376C700 370 620 376 580 366C552 356 560 300 556 236C558 190 554 150 556 112Z', 'oco', 0)
    s += estante(PC, 7, 2, True)
    # chão da frente, folhas da copa e o que sobrou da colheita
    s += peca(onda([(-20, 434), (260, 424), (560, 440), (960, 430), (1360, 440), (1680, 424), (1940, 436)], 500), 'mata', 30)
    for x, y, k, a, c, q in ((590, 26, 1.15, 160, 'verde', 1), (690, 14, 1.05, 190, 'folha', 2), (800, 20, 1.1, 170, 'verde', 3), (905, 8, .95, 200, 'folha', 4), (1015, 16, 1.1, 175, 'verde', 5), (1120, 10, 1, 185, 'folha', 6), (1230, 22, 1.15, 165, 'verde', 7), (1335, 24, 1.15, 200, 'folha', 8), (510, 12, 1, 150, 'folha', 9), (1420, 12, 1.05, 210, 'verde', 10)):
        s += ramo(x, y, k, a, c, q)
    s += bolota(560, 432, .8, 70) + avela(594, 440, .8, 10) + bolota(1392, 446, .8, -60)
    # à direita, a Tâmia chega com a colheita
    s += g('translate(1484 356)', avela(16, 26, .95, -10), bolota(36, 18, .95, 18), avela(56, 26, .95, 12), avela(38, 30, .9), lapis('M4 34C6-34 68-34 70 34', 'casca', 5, 1), peca('M0 32H74L66 82H8Z', 'palha', 71), lapis('M4 46h66M6 60h62M20 34l3 46M37 34v46M54 34l-3 46', 'madeira', 2, .7))
    s += g('translate(1392 318) scale(1.06)', tamia())
    s += folha(1590, 452, .8, 80, 'ambar') + folha(330, 458, .8, -70, 'ambar') + folha(1720, 456, .7, 30, 'ruivo') + folha(196, 452, .7, 110, 'ruivo')
    return s


def cena_cel():
    s = f'<rect width="390" height="452" fill="{CORES["casca"]}"/><rect width="390" height="452" fill="url(#pq-e30)"/>'
    s += lapis('M8 60C4 180 12 300 6 440M383 60C388 200 380 300 385 440', '#3E2A1B', 3, .6)
    s += peca('M4 40C30 24 120 30 190 26C270 30 360 24 386 40C382 160 388 300 384 440C300 450 90 448 6 440C2 300 8 160 4 40Z', 'oco', 0)
    s += estante(CEL, 4, 4, False, alt_ult=122, mesclada=(2, 3))
    for x, y, k, a, c, q in ((14, 10, .8, 160, 'verde', 1), (74, 4, .7, 190, 'folha', 2), (138, 8, .75, 170, 'verde', 3), (202, 3, .7, 200, 'folha', 4), (262, 8, .75, 175, 'verde', 5), (322, 4, .7, 185, 'folha', 6), (380, 10, .8, 165, 'verde', 7)):
        s += ramo(x, y, k, a, c, q)
    return s


def borda():
    """A borda de cima da prateleira: a madeira clara do tronco aberto. Encaixa sobre o fundo (js e css cuidam da altura)."""
    altos = [(-20, 30), (200, 14), (520, 26), (900, 12), (1300, 24), (1650, 14), (1940, 28)]
    return peca(onda(altos, 130), 'palha', 8) + peca(onda([(x, y + 13) for x, y in altos], 130), 'oco', 0)


def prateleira():
    """O fundo das lições: uma prateleira comprida dentro do tronco. O objeto do mundo e a Hazel entram por cima."""
    s = f'<rect width="1920" height="338" fill="{CORES["oco"]}"/><rect width="1920" height="338" fill="url(#pq-e0)"/>'
    y = 236
    for x, w, h, c in ((110, 56, 92, 'ambar'), (182, 44, 66, 'folha'), (300, 60, 104, 'vermelho'), (1500, 58, 96, 'folha'), (1574, 44, 70, 'ambar'), (1720, 60, 100, 'azul')):
        s += pote(x, y, w, h, c)
    s += ''.join(avela(400 + i * 24 + j * 12, y - 11 - j * 19, .85, (i * 13) % 20 - 10) for j in range(3) for i in range(3 - j))
    s += g('translate(1366 136)', peca('M8 46C10 30 30 24 46 32L62 28C80 52 78 98 60 100H18C2 96 4 70 8 46Z', 'palha', 30), avela(26, 34, .8), bolota(46, 28, .8, 14), lapis('M22 60q6 12 2 28M50 56q8 14 4 32', 'casca', 1.6, .5))
    s += peca(ret(-20, 232, 1960, 26), 'madeira', 0) + f'<path d="{ret(0, 254, 1920, 84)}" fill="#2B1F17"/><path d="{ret(0, 254, 1920, 84)}" fill="url(#pq-e0)" opacity=".5"/>'
    return s


def camada(pose, qual):
    """Uma parte da Hazel em separado, para a cauda e a cabeça se mexerem sem custo no navegador."""
    import re
    t = hazel(pose)
    i_c, i_b, i_h = t.index('<g class="cauda">'), t.index('<g class="corpo-hazel">'), t.index('<g class="cabeca">')
    if qual == 'cauda':
        return t[i_c:i_b]
    if qual == 'corpo':
        return t[i_b:i_h]
    c = t[i_h:t.rindex('</g>')]
    return re.sub(r'<g class="pupilas">.*?</g>\s*<g class="palpebras".*?</g>', '', c, flags=re.S)


def main():
    os.makedirs(SAIDA, exist_ok=True)
    arq = [('armazem', 1920, 480, 1.25, 0, 0, cena_pc()), ('armazem-cel', 390, 452, 2.5, 0, 0, cena_cel()), ('prateleira', 1920, 338, 1.25, 0, 0, prateleira()), ('borda', 1920, 54, 1.25, 0, 0, borda()), ('tamia', 120, 120, 3, 0, 0, tamia())]
    arq += [('hazel-cauda', 240, 256, 2.5, 0, -16, camada('noz', 'cauda')), ('hazel-cabeca', 240, 256, 2.5, 0, -16, camada('noz', 'cabeca'))]
    arq += [(f'hazel-{p}', 240, 256, 2.5, 0, -16, camada(p, 'corpo')) for p in ('noz', 'prancheta', 'aponta', 'pensa', 'festa')]
    arq += [(f'mundo-{k:02d}', 100, 100, 3.4, 0, 0, nicho(k)) for k in range(1, 15)]
    with tempfile.TemporaryDirectory() as tmp:
        lista = []
        for nome, l, a, e, x, y, corpo in arq:
            with open(os.path.join(tmp, nome + '.html'), 'w', encoding='utf-8') as f:
                f.write(f'<body style="margin:0;background:transparent"><svg xmlns="http://www.w3.org/2000/svg" width="{l}" height="{a}" viewBox="{x} {y} {l} {a}" style="display:block"><defs>{DEFS}</defs>{corpo}</svg>')
            lista.append([nome, l, a, e])
        js = '''const {chromium}=require('playwright');(async()=>{const [d,l]=[process.argv[1],JSON.parse(process.argv[2])];const b=await chromium.launch();
for(const [n,w,h,e] of l){const c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:e});const p=await c.newPage();await p.goto('file://'+d+'/'+n+'.html');await p.screenshot({path:d+'/'+n+'.png',omitBackground:true});await c.close()}
await b.close()})()'''
        subprocess.run(['node', '-e', js, tmp, json.dumps(lista)], check=True)
        from PIL import Image
        for nome, *_ in lista:
            Image.open(os.path.join(tmp, nome + '.png')).save(os.path.join(SAIDA, nome + '.webp'), quality=84, method=6)
    print('imagens geradas em img/armazem/')


if __name__ == '__main__':
    main()

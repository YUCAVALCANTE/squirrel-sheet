"""Squirrel.sheet · peças para escrever o conteúdo (cartões, exercícios, planilhas). Usadas por gerar_conteudo.py e pelos mundos."""


def P(pt, en):
    return {"pt": pt, "en": en}


def op(pt, en, ok=False, fb_pt="", fb_en=""):
    o = {"texto": P(pt, en), "ok": ok}
    if fb_pt:
        o["fb"] = P(fb_pt, fb_en)
    return o


def cartao(texto, titulo=None, quem=None, termo=None, formula=None, bancada=None):
    c = {"texto": texto}
    if titulo:
        c["titulo"] = titulo
    if quem:
        c["quem"] = quem
    if termo:
        c["termo"] = {"termo": termo[0], "def": termo[1]}
    if formula:
        c["formula"] = formula
    if bancada:
        c["bancada"] = bancada
    return c


def esc(pergunta, opcoes, pistas, explica, quem=None, formula=None, bancada=None):
    e = {"tipo": "escolha", "pergunta": pergunta, "opcoes": opcoes, "pistas": pistas, "explicacao": explica}
    if quem:
        e["quem"] = quem
    if formula:
        e["formula"] = formula
    if bancada:
        e["ver"] = bancada
    return e


def num(pergunta, valor, pistas, explica, erros=(), tol=0, unidade=None, quem=None, formula=None, bancada=None):
    e = {"tipo": "numero", "pergunta": pergunta, "valor": valor, "tol": tol, "erros": list(erros), "pistas": pistas, "explicacao": explica}
    if unidade:
        e["unidade"] = unidade
    if quem:
        e["quem"] = quem
    if formula:
        e["formula"] = formula
    if bancada:
        e["ver"] = bancada
    return e


def banc(pergunta, bancada, pistas, explica, previsao=None, quem=None):
    e = {"tipo": "bancada", "pergunta": pergunta, "bancada": bancada, "pistas": pistas, "explicacao": explica}
    if previsao:
        e["previsao"] = previsao
    if quem:
        e["quem"] = quem
    return e


def prev(pergunta, opcoes, certa, explica):
    return {"pergunta": pergunta, "opcoes": opcoes, "certa": certa, "explica": explica}


def erro(valor, pt, en):
    return {"valor": valor, "fb": P(pt, en)}


def grade(celulas, cols, linhas, **kw):
    """Planilha. celulas em português; kw: modo, editaveis, alvos, solucao, preencher, variacoes, exige, erros, chips, legenda, destaque, resposta, fbApontar, formatos, numerosOk."""
    d = {"tipo": "planilha", "cols": cols, "linhas": linhas, "celulas": celulas}
    d.update({k: v for k, v in kw.items() if v is not None})
    d.setdefault("modo", "editar" if "editaveis" in kw else "ver")
    return d


def ver(celulas, cols, linhas, legenda=None, destaque=None, formatos=None):
    return grade(celulas, cols, linhas, modo="ver", legenda=legenda, destaque=destaque, formatos=formatos)


def tab(cab, *linhas_, inicio=1):
    """Monta células a partir de linhas: tab(["Item", "Qtd"], ["Nozes", 12], ...) → {A1: 'Item', B1: 'Qtd', A2: 'Nozes', ...}."""
    out = {}
    for i, linha in enumerate([cab, *linhas_]):
        for j, v in enumerate(linha):
            if v is not None and v != "":
                out[f"{chr(65 + j)}{inicio + i}"] = v
    return out


Q = {"hazel": "hazel", "tamia": "tamia"}

# Nomes dos produtos do armazém (PT · EN): mesmos nos dois idiomas da planilha? Não: a planilha mostra a célula como
# está gravada. Para a planilha ficar no idioma de quem joga, as células de texto podem ser {pt, en}.
NOZ, AVE, BOL, PIN, GIR, CAS = P("Nozes", "Walnuts"), P("Avelãs", "Hazelnuts"), P("Bolotas", "Acorns"), P("Pinhões", "Pine nuts"), P("Girassol", "Sunflower"), P("Castanhas", "Chestnuts")
ITEM, QTD, PRECO, TOTAL = P("Item", "Item"), P("Qtd", "Qty"), P("Preço", "Price"), P("Total", "Total")

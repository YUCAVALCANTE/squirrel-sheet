#!/usr/bin/env python3
"""Squirrel.sheet · conteúdo do jogo: os 14 mundos, as lições e os desafios dos mundos 01 a 04.

Fonte única do conteúdo jogável. Gera conteudo/mundos.json e conteudo/licoes/<id>.json:
    python3 ferramentas/gerar_conteudo.py            # grava os arquivos
    python3 ferramentas/gerar_conteudo.py --conferir # só confere se estão em dia (CI)

Uma lição tem cartões (uma ideia por tela, botão "Entendi") e exercícios (uma pergunta por tela, "Verificar").
Tipos de exercício lidos por js/jogo/licao.js:
    escolha   { pergunta, opcoes: [{texto, ok, fb}] }
    numero    { pergunta, valor, tol, unidade, erros: [{valor, fb}] }
    bancada   { pergunta, previsao?, bancada: {tipo, ...} }  (tipos em js/jogo/bancadas.js e js/jogo/planilha.js)
A planilha (tipo "planilha") recebe as células iniciais, as editáveis, a solução e variações dos dados: a conferência
compara a fórmula da pessoa com a solução também com outros números, o que pega número digitado dentro da fórmula
e cifrão esquecido (os dois erros mais comuns em planilhas, segundo os estudos de Raymond Panko).
Fórmulas são escritas aqui no formato português (SOMA, ";" e vírgula decimal); o jogo traduz para o inglês.
Todo exercício tem pistas em degraus (a última é um exemplo resolvido) e uma explicação depois do acerto.
O desafio de cada mundo é a transferência: um caso novo, sem cartões.
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "conteudo"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from conteudo import ATOS  # noqa: E402  (os 14 mundos e as 56 aulas da ementa)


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

# ===================================================================================================
# MUNDO 01 · CELLS
# ===================================================================================================
G_ARMAZEM = tab([ITEM, QTD, PRECO], [NOZ, 12, 3], [AVE, 20, 2], [BOL, 35, 1], [PIN, 8, 5])

l_grade = {
    "id": "a-grade-e-o-endereco", "mundo": "01", "tipo": "licao", "minutos": 2, "quem": "hazel",
    "titulo": P("A grade e o endereço", "The grid and the address"),
    "seo": {"slug": "o-que-e-celula-excel", "titulo": P("O que é célula no Excel: linhas, colunas e endereço (aula grátis)", "What is a cell in Excel: rows, columns and address (free lesson)"),
            "descricao": P("Entenda a grade da planilha: colunas com letras, linhas com números e o endereço de cada célula (A1, B3), praticando numa planilha de verdade, do zero e de graça.",
                           "Understand the spreadsheet grid: lettered columns, numbered rows and each cell's address (A1, B3), practising in a real spreadsheet, from zero and for free.")},
    "cartoes": [
        cartao(P("Oi! Eu sou a Hazel, e este é o meu armazém. Guardo nozes, avelãs, bolotas… e perdi a conta de tudo. Uma **planilha** vai me ajudar. Vem comigo?",
                 "Hi! I'm Hazel, and this is my warehouse. I store walnuts, hazelnuts, acorns… and I've lost count of everything. A **spreadsheet** will help me. Coming along?"), quem="hazel"),
        cartao(P("A planilha é uma grade. As **colunas** têm letras (A, B, C) e as **linhas** têm números (1, 2, 3). Onde uma coluna cruza uma linha fica uma **célula**.",
                 "A spreadsheet is a grid. **Columns** have letters (A, B, C) and **rows** have numbers (1, 2, 3). Where a column crosses a row there's a **cell**."),
               titulo=P("Colunas, linhas, células", "Columns, rows, cells"),
               termo=(P("Célula", "Cell"), P("O quadradinho onde uma coluna cruza uma linha. Guarda um dado ou uma fórmula.", "The little box where a column meets a row. It holds a piece of data or a formula.")),
               bancada=ver(G_ARMAZEM, 3, 5, legenda=P("O estoque da Hazel", "Hazel's stock"), destaque=["B3"])),
        cartao(P("Cada célula tem um **endereço**: primeiro a letra da coluna, depois o número da linha. A célula destacada acima é a **B3**: coluna B, linha 3. Ela guarda 20 avelãs.",
                 "Every cell has an **address**: first the column letter, then the row number. The highlighted cell above is **B3**: column B, row 3. It holds 20 hazelnuts."),
               titulo=P("Letra, depois número", "Letter, then number"),
               termo=(P("Endereço", "Address"), P("Nome da célula: letra da coluna + número da linha, como B3.", "A cell's name: column letter + row number, like B3."))),
    ],
    "exercicios": [
        esc(P("Coluna **D**, linha **7**. Qual é o endereço dessa célula?", "Column **D**, row **7**. What is this cell's address?"), [
            op("D7", "D7", True, "Isso: letra da coluna, depois o número da linha.", "Right: column letter, then row number."),
            op("7D", "7D", False, "Quase: na planilha a letra vem primeiro.", "Close: in a spreadsheet the letter comes first."),
            op("D-7", "D-7", False, "Não tem traço: o endereço é só letra e número juntos.", "There's no dash: the address is just the letter and number together.")],
            [P("O endereço tem duas partes: coluna e linha.", "The address has two parts: column and row."),
             P("Qual vem primeiro, a letra ou o número?", "Which comes first, the letter or the number?"),
             P("Exemplo resolvido: coluna B, linha 3 → B3. Então coluna D, linha 7 → **D7**.", "Worked example: column B, row 3 → B3. So column D, row 7 → **D7**.")],
            P("Endereço = letra da coluna + número da linha.", "Address = column letter + row number.")),
        banc(P("Quantas nozes a Hazel tem? Selecione a célula com esse número e confirme.", "How many walnuts does Hazel have? Select the cell with that number and confirm."),
             grade(G_ARMAZEM, 3, 5, modo="apontar", resposta="B2", inicio="A1", legenda=P("O estoque da Hazel", "Hazel's stock"),
                   fbApontar={"A2": P("Essa é a A2, com o nome do item. A quantidade fica na coluna ao lado.", "That's A2, with the item's name. The quantity is in the next column."),
                              "C2": P("Essa é a C2: o preço das nozes. A quantidade está na coluna B (Qtd).", "That's C2: the walnuts' price. The quantity is in column B (Qty).")},
                   fbCerto=P("B2: 12 nozes. Coluna B (Qtd), linha 2 (Nozes).", "B2: 12 walnuts. Column B (Qty), row 2 (Walnuts).")),
             [P("Primeiro ache a linha das nozes.", "First find the walnuts' row."),
              P("Agora siga até a coluna da quantidade (Qtd).", "Now follow along to the quantity column (Qty)."),
              P("Exemplo resolvido: nozes estão na linha 2 e a quantidade na coluna B. A célula é **B2**.", "Worked example: walnuts are on row 2 and the quantity is in column B. The cell is **B2**.")],
             P("Para achar um dado, cruze a linha do item com a coluna da informação.", "To find a piece of data, cross the item's row with the information's column.")),
        esc(P("O que está na célula **C4**?", "What is in cell **C4**?"), [
            op("1, o preço das bolotas", "1, the price of acorns", True, "Coluna C (Preço), linha 4 (Bolotas).", "Column C (Price), row 4 (Acorns)."),
            op("35, a quantidade de bolotas", "35, the number of acorns", False, "35 está na B4: coluna da quantidade.", "35 is in B4: the quantity column."),
            op("Avelãs", "Hazelnuts", False, "Avelãs estão na A3.", "Hazelnuts are in A3.")],
            [P("C é a terceira coluna.", "C is the third column."),
             P("4 é a quarta linha, contando o cabeçalho.", "4 is the fourth row, counting the header."),
             P("Exemplo resolvido: coluna C é Preço; linha 4 é Bolotas. Em C4 está **1**.", "Worked example: column C is Price; row 4 is Acorns. C4 holds **1**.")],
            P("Pronto: você já lê qualquer endereço da planilha.", "Done: you can now read any address in the spreadsheet."),
            bancada=ver(G_ARMAZEM, 3, 5, legenda=P("O estoque da Hazel", "Hazel's stock"))),
    ],
    "diario": P("Célula = cruzamento de coluna (letra) e linha (número). Endereço: letra + número, como B3.", "Cell = where a column (letter) meets a row (number). Address: letter + number, like B3."),
}

l_tipos = {
    "id": "numero-texto-data-e-logico", "mundo": "01", "tipo": "licao", "minutos": 4, "quem": "hazel",
    "titulo": P("Número, texto, data e lógico", "Number, text, date and logical"),
    "seo": {"slug": "tipos-de-dados-excel", "titulo": P("Tipos de dados no Excel: número, texto, data e lógico (aula grátis)", "Excel data types: number, text, date and logical (free lesson)"),
            "descricao": P("Aprenda a diferença entre número, texto, data e valor lógico numa planilha, por que \"12 kg\" não soma e como o alinhamento denuncia o tipo, com exercícios grátis.",
                           "Learn the difference between numbers, text, dates and logical values in a spreadsheet, why \"12 kg\" won't add up and how alignment gives the type away, with free exercises.")},
    "cartoes": [
        cartao(P("Cada célula guarda um **tipo** de dado. **Número** dá para fazer conta e fica à direita. **Texto** é nome, código ou frase e fica à esquerda.",
                 "Every cell holds a **type** of data. A **number** can be used in maths and sits on the right. **Text** is a name, code or phrase and sits on the left."),
               titulo=P("Número e texto", "Number and text"),
               termo=(P("Tipo de dado", "Data type"), P("O que a célula guarda: número, texto, data ou lógico. Só número entra em conta.", "What a cell holds: number, text, date or logical. Only numbers go into maths."))),
        cartao(P("Cuidado com a unidade junto: **12 kg** vira texto, e a planilha não consegue somar. Ponha só **12** e escreva “kg” no cabeçalho.",
                 "Careful with units attached: **12 kg** becomes text, and the spreadsheet can't add it up. Type just **12** and put “kg” in the header."), quem="tamia",
               titulo=P("O número disfarçado", "The disguised number"),
               bancada=ver(tab([ITEM, P("Peso (kg)", "Weight (kg)")], [NOZ, 12], [AVE, P("12 kg", "12 kg")]), 2, 3, destaque=["B3"])),
        cartao(P("**Data** é um número por baixo (dias contados a partir de 1900), por isso dá para subtrair datas. E o tipo **lógico** só tem dois valores: VERDADEIRO ou FALSO.",
                 "A **date** is a number underneath (days counted from 1900), which is why you can subtract dates. And the **logical** type has only two values: TRUE or FALSE."),
               titulo=P("Data e lógico", "Date and logical"),
               termo=(P("Valor lógico", "Logical value"), P("VERDADEIRO ou FALSO. Aparece quando a planilha compara coisas.", "TRUE or FALSE. It shows up when the spreadsheet compares things."))),
    ],
    "exercicios": [
        banc(P("Ajude a Hazel a etiquetar cada conteúdo com o seu tipo.", "Help Hazel label each entry with its type."),
             {"tipo": "classificar", "categorias": [{"id": "num", "texto": P("Número", "Number")}, {"id": "txt", "texto": P("Texto", "Text")}, {"id": "data", "texto": P("Data", "Date")}, {"id": "log", "texto": P("Lógico", "Logical")}],
              "itens": [
                  {"texto": P("**250**", "**250**"), "certa": "num", "fb": P("Só algarismos: é número.", "Only digits: it's a number.")},
                  {"texto": P("**Avelãs**", "**Hazelnuts**"), "certa": "txt", "fb": P("Nome de produto é texto.", "A product name is text.")},
                  {"texto": P("**15/03/2026**", "**03/15/2026**"), "certa": "data", "fb": P("Dia, mês e ano: a planilha guarda como data.", "Month, day and year: the spreadsheet stores it as a date.")},
                  {"texto": P("**VERDADEIRO**", "**TRUE**"), "certa": "log", "fb": P("VERDADEIRO e FALSO são os valores lógicos.", "TRUE and FALSE are the logical values.")},
                  {"texto": P("**12 kg**", "**12 kg**"), "certa": "txt", "fb": P("Com a unidade junto, vira texto: não entra em conta.", "With the unit attached, it becomes text: it won't go into maths.")},
                  {"texto": P("**4,5**", "**4.5**"), "certa": "num", "fb": P("Número com casas decimais continua sendo número.", "A number with decimals is still a number.")}]},
             [P("Pergunte: dá para fazer conta com isso?", "Ask: can you do maths with it?"),
              P("Letras misturadas com números costumam virar texto.", "Letters mixed with numbers usually become text."),
              P("Exemplo resolvido: 250 e 4,5 são números; Avelãs e 12 kg são texto; a data é data; VERDADEIRO é lógico.", "Worked example: 250 and 4.5 are numbers; Hazelnuts and 12 kg are text; the date is a date; TRUE is logical.")],
             P("Saber o tipo evita a surpresa de uma soma que ignora células.", "Knowing the type avoids the surprise of a sum that skips cells.")),
        esc(P("A Tâmia digitou **12 kg** numa célula e a soma da coluna ignorou esse valor. Por quê?", "Tâmia typed **12 kg** in a cell and the column total ignored it. Why?"), [
            op("Porque “12 kg” é texto, e texto não entra na soma", "Because “12 kg” is text, and text isn't added up", True, "Isso: a unidade transformou o número em texto.", "Right: the unit turned the number into text."),
            op("Porque a planilha só soma números pares", "Because the spreadsheet only adds even numbers", False, "Não existe essa regra: 12 é número, “12 kg” não.", "There's no such rule: 12 is a number, “12 kg” isn't."),
            op("Porque faltou negrito", "Because it wasn't bold", False, "Formatação não muda o tipo do dado.", "Formatting doesn't change the data type.")],
            [P("O que a unidade “kg” faz com o conteúdo?", "What does the unit “kg” do to the content?"),
             P("Texto fica alinhado à esquerda e não entra em conta.", "Text is aligned left and doesn't go into maths."),
             P("Exemplo resolvido: “12 kg” tem letras, então é texto. A solução é digitar só 12 e pôr a unidade no cabeçalho.", "Worked example: “12 kg” has letters, so it's text. The fix is typing just 12 and putting the unit in the header.")],
            P("Unidade vai no cabeçalho da coluna, não dentro da célula.", "The unit goes in the column header, not inside the cell."), quem="tamia"),
        esc(P("Sem mudar nada na formatação, de que lado da célula um **número** aparece?", "Without changing any formatting, which side of the cell does a **number** appear on?"), [
            op("À direita", "On the right", True, "Números ficam à direita, texto à esquerda: um jeito rápido de achar número disfarçado de texto.", "Numbers sit on the right, text on the left: a quick way to spot a number disguised as text."),
            op("À esquerda", "On the left", False, "À esquerda fica o texto.", "Text sits on the left."),
            op("No meio", "In the middle", False, "Centralizar é uma formatação; o padrão do número é à direita.", "Centring is formatting; a number's default is on the right.")],
            [P("Olhe a coluna Qtd das planilhas anteriores.", "Look at the Qty column in the earlier spreadsheets."),
             P("Texto e número ficam em lados opostos.", "Text and numbers sit on opposite sides."),
             P("Exemplo resolvido: 12 aparece encostado à direita; “Nozes”, à esquerda.", "Worked example: 12 hugs the right; “Walnuts”, the left.")],
            P("Número à esquerda é um alerta: pode ser texto disfarçado.", "A number on the left is a warning: it may be text in disguise.")),
    ],
    "diario": P("Número (à direita, entra em conta), texto (à esquerda), data (é número por baixo) e lógico (VERDADEIRO/FALSO). Unidade vai no cabeçalho.", "Number (right, used in maths), text (left), date (a number underneath) and logical (TRUE/FALSE). Units go in the header."),
}

l_formula = {
    "id": "a-primeira-formula", "mundo": "01", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("A primeira fórmula", "The first formula"),
    "seo": {"slug": "como-fazer-formula-excel", "titulo": P("Como fazer fórmula no Excel: o sinal de igual (aula grátis)", "How to write a formula in Excel: the equals sign (free lesson)"),
            "descricao": P("Faça sua primeira fórmula de planilha: comece com =, aponte para as células e use + - * /. Exercícios numa planilha de verdade, grátis e do zero.",
                           "Write your first spreadsheet formula: start with =, point to cells and use + - * /. Exercises in a real spreadsheet, free and from zero.")},
    "cartoes": [
        cartao(P("Chegaram 8 nozes e eu tinha 12. Em vez de fazer a conta de cabeça, eu peço para a planilha. Toda **fórmula** começa com o sinal de **igual (=)**.",
                 "8 walnuts arrived and I had 12. Instead of working it out in my head, I ask the spreadsheet. Every **formula** starts with the **equals sign (=)**."), quem="hazel",
               titulo=P("O sinal de igual", "The equals sign"),
               termo=(P("Fórmula", "Formula"), P("Uma conta que começa com =. A célula mostra o resultado; a barra fx mostra a fórmula.", "A calculation that starts with =. The cell shows the result; the fx bar shows the formula."))),
        cartao(P("**=B2+C2** quer dizer: “some o que está em B2 com o que está em C2”. A célula mostra **20**, e a barra **fx** mostra a fórmula. Clique em D2 para ver.",
                 "**=B2+C2** means: “add what's in B2 to what's in C2”. The cell shows **20**, and the **fx** bar shows the formula. Click D2 to see."),
               titulo=P("Apontar para células", "Pointing to cells"), formula="=B2+C2",
               bancada=ver(tab([ITEM, P("Tinha", "Had"), P("Chegou", "Arrived"), TOTAL], [NOZ, 12, 8, "=B2+C2"]), 4, 2, destaque=["D2"])),
        cartao(P("Os sinais das contas: **+** soma, **-** subtrai, o **asterisco (*)** multiplica e **/** divide. Para escrever, selecione a célula, digite e aperte **Enter**.",
                 "The maths signs: **+** adds, **-** subtracts, the **asterisk (*)** multiplies and **/** divides. To write one, select the cell, type and press **Enter**."),
               titulo=P("Os quatro sinais", "The four signs")),
    ],
    "exercicios": [
        banc(P("Em **D2**, escreva a fórmula que soma o que a Hazel tinha (B2) com o que chegou (C2).", "In **D2**, write the formula that adds what Hazel had (B2) to what arrived (C2)."),
             grade(tab([ITEM, P("Tinha", "Had"), P("Chegou", "Arrived"), TOTAL], [NOZ, 12, 8]), 4, 2, editaveis=["D2"], solucao={"D2": "=B2+C2"}, variacoes=[{"B2": 30}],
                   legenda=P("Entrada de nozes", "Walnut delivery")),
             [P("Comece com o sinal de igual.", "Start with the equals sign."),
              P("Depois aponte as duas células, com + no meio.", "Then point to the two cells, with + in between."),
              P("Exemplo resolvido: em D2, digite **=B2+C2** e aperte Enter. A célula mostra 20.", "Worked example: in D2, type **=B2+C2** and press Enter. The cell shows 20.")],
             P("A célula mostra o resultado e guarda a fórmula. Mude B2, e D2 refaz a conta.", "The cell shows the result and keeps the formula. Change B2, and D2 redoes the maths.")),
        num(P("B2 tem **6** e C2 tem **4**. O que aparece numa célula com **=B2*C2**?", "B2 holds **6** and C2 holds **4**. What appears in a cell with **=B2*C2**?"), 24,
            [P("O asterisco (*) é o sinal de multiplicar.", "The asterisk (*) is the multiplication sign."),
             P("Troque cada endereço pelo valor que está nele.", "Replace each address with the value it holds."),
             P("Exemplo resolvido: =B2*C2 → 6 × 4 = **24**.", "Worked example: =B2*C2 → 6 × 4 = **24**.")],
            P("Para prever uma fórmula, troque cada endereço pelo valor da célula.", "To predict a formula, replace each address with the cell's value."),
            erros=[erro(10, "10 seria 6 + 4. O * multiplica.", "10 would be 6 + 4. The * multiplies."), erro(64, "Você juntou os algarismos. O * multiplica: 6 × 4.", "You joined the digits. The * multiplies: 6 × 4.")]),
        banc(P("Agora o valor do estoque: em **D2**, multiplique a quantidade (B2) pelo preço (C2).", "Now the stock value: in **D2**, multiply the quantity (B2) by the price (C2)."),
             grade(tab([ITEM, QTD, PRECO, TOTAL], [AVE, 20, 2]), 4, 2, editaveis=["D2"], solucao={"D2": "=B2*C2"}, variacoes=[{"B2": 7, "C2": 3}],
                   erros=[{"valor": 22, "fb": P("Deu 22: você somou. Valor do estoque é quantidade **vezes** preço (sinal *).", "You got 22: you added. Stock value is quantity **times** price (the * sign).")}]),
             [P("Multiplicar é com *.", "Multiplying uses *."),
              P("A fórmula aponta para B2 e C2.", "The formula points to B2 and C2."),
              P("Exemplo resolvido: **=B2*C2**, que mostra 40.", "Worked example: **=B2*C2**, which shows 40.")],
             P("Quantidade × preço = valor. Você acabou de escrever a fórmula mais usada do comércio.", "Quantity × price = value. You've just written the most used formula in trade.")),
        esc(P("A Tâmia esqueceu o igual e digitou **B2+C2** na célula. O que aparece?", "Tâmia forgot the equals sign and typed **B2+C2** in the cell. What appears?"), [
            op("O texto “B2+C2”", "The text “B2+C2”", True, "Sem o =, a planilha acha que é texto e mostra do jeito que foi digitado.", "Without the =, the spreadsheet thinks it's text and shows it as typed."),
            op("O resultado da soma", "The result of the sum", False, "Só calcula se começar com =.", "It only calculates if it starts with =."),
            op("Um erro vermelho", "A red error", False, "Não dá erro: vira um texto comum.", "There's no error: it becomes ordinary text.")],
            [P("O que avisa a planilha que é uma conta?", "What tells the spreadsheet it's a calculation?"),
             P("Sem esse aviso, ela trata como texto.", "Without that signal, it treats it as text."),
             P("Exemplo resolvido: “B2+C2” sem = aparece escrito assim mesmo, alinhado à esquerda.", "Worked example: “B2+C2” without = shows up exactly like that, aligned left.")],
            P("Sem =, não é fórmula.", "No =, no formula."), quem="tamia"),
    ],
    "diario": P("Fórmula começa com =. Aponte para células (=B2*C2) e use + - * /. A célula mostra o resultado; a barra fx mostra a fórmula.", "A formula starts with =. Point to cells (=B2*C2) and use + - * /. The cell shows the result; the fx bar shows the formula."),
}

G_TAMIA = tab([ITEM, QTD, PRECO, TOTAL], [NOZ, 12, 3, 36], [AVE, 20, 2, 40], [BOL, 35, 1, 35])
l_aponte = {
    "id": "aponte-nao-digite", "mundo": "01", "tipo": "licao", "minutos": 5, "quem": "tamia",
    "titulo": P("Aponte, não digite", "Point, don't type"),
    "seo": {"slug": "formula-que-atualiza-sozinha-excel", "titulo": P("Fórmula que atualiza sozinha: aponte para células (aula grátis)", "Formulas that update themselves: point to cells (free lesson)"),
            "descricao": P("Por que digitar o resultado ou números dentro da fórmula quebra a planilha, e como fazer fórmulas que se atualizam quando os dados mudam. Aula grátis com exercícios.",
                           "Why typing results or numbers inside formulas breaks a spreadsheet, and how to build formulas that update when the data changes. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Eu fiz as contas de cabeça e digitei os totais: 36, 40, 35. Ficou certinho!", "I did the maths in my head and typed the totals: 36, 40, 35. It's spot on!"), quem="tamia",
               bancada=ver(G_TAMIA, 4, 4)),
        cartao(P("Hoje está certo. Mas chegaram mais nozes e a quantidade virou 15. O total continua **36**, porque é só um número digitado: ninguém refaz a conta.",
                 "It's right today. But more walnuts arrived and the quantity became 15. The total is still **36**, because it's just a typed number: nobody redoes the maths."), quem="hazel",
               titulo=P("O número que não acompanha", "The number that doesn't keep up")),
        cartao(P("Estudos com milhares de planilhas mostram que esse é um dos erros mais comuns: o valor digitado no lugar da fórmula, ou um número digitado **dentro** dela (=12*C2). A regra de ouro: **aponte para a célula onde o dado mora**.",
                 "Studies of thousands of spreadsheets show this is one of the most common errors: a value typed instead of a formula, or a number typed **inside** one (=12*C2). The golden rule: **point to the cell where the data lives**."),
               titulo=P("A regra de ouro", "The golden rule"),
               termo=(P("Valor fixo (hardcode)", "Hardcoded value"), P("Número digitado à mão onde deveria haver uma fórmula ou uma referência. Não se atualiza quando os dados mudam.", "A number typed by hand where a formula or reference should be. It doesn't update when the data changes."))),
    ],
    "exercicios": [
        esc(P("Qual destas opções continua certa quando a quantidade (B2) mudar?", "Which of these stays right when the quantity (B2) changes?"), [
            op("=B2*C2", "=B2*C2", True, "Aponta para as duas células: qualquer mudança refaz a conta.", "It points to both cells: any change redoes the maths."),
            op("=12*C2", "=12*C2", False, "O 12 está preso dentro da fórmula: se B2 mudar, a conta não acompanha.", "The 12 is stuck inside the formula: if B2 changes, the maths doesn't follow."),
            op("36", "36", False, "É só um número digitado. Nunca muda.", "It's just a typed number. It never changes.")],
            [P("Qual opção depende de B2?", "Which option depends on B2?"),
             P("Número digitado não sabe que B2 mudou.", "A typed number doesn't know B2 changed."),
             P("Exemplo resolvido: só **=B2*C2** lê a quantidade da célula. As outras repetem o número de hoje.", "Worked example: only **=B2*C2** reads the quantity from the cell. The others repeat today's number.")],
            P("Fórmula boa aponta para os dados; não repete os dados.", "A good formula points to the data; it doesn't repeat it.")),
        num(P("Em D2 está **=12*C2**, com C2 = 3. A Hazel muda B2 (a quantidade) de 12 para **15**. O que D2 mostra agora?", "D2 holds **=12*C2**, with C2 = 3. Hazel changes B2 (the quantity) from 12 to **15**. What does D2 show now?"), 36,
            [P("A fórmula usa B2?", "Does the formula use B2?"),
             P("O 12 está escrito dentro da fórmula, não lido da célula.", "The 12 is written inside the formula, not read from the cell."),
             P("Exemplo resolvido: =12*C2 = 12 × 3 = **36**, com qualquer valor em B2. Por isso está errado.", "Worked example: =12*C2 = 12 × 3 = **36**, whatever is in B2. That's why it's wrong.")],
            P("O número preso na fórmula não vê a mudança. O certo seria =B2*C2, que daria 45.", "The number stuck in the formula doesn't see the change. The right one is =B2*C2, which would give 45."),
            erros=[erro(45, "45 seria o certo, mas a fórmula não lê B2: ela tem o 12 escrito dentro.", "45 would be right, but the formula doesn't read B2: it has the 12 written inside.")],
            formula="=12*C2"),
        banc(P("Conserte a planilha da Tâmia: troque os totais digitados por fórmulas. Escreva a de **D2** e copie para baixo.", "Fix Tâmia's sheet: replace the typed totals with formulas. Write the one in **D2** and copy it down."),
             grade(G_TAMIA, 4, 4, editaveis=["D2:D4"], solucao={"D2": "=B2*C2"}, preencher="D2:D4", variacoes=[{"B2": 15, "C3": 4}], exige={"semNumeros": True}),
             [P("Em D2: quantidade vezes preço, apontando as células.", "In D2: quantity times price, pointing to the cells."),
              P("Depois use o botão de copiar para baixo: a fórmula se ajusta a cada linha.", "Then use the copy-down button: the formula adjusts to each row."),
              P("Exemplo resolvido: D2 = **=B2*C2**, e copiar até D4 cria =B3*C3 e =B4*C4.", "Worked example: D2 = **=B2*C2**, and copying down to D4 creates =B3*C3 and =B4*C4.")],
             P("A planilha agora se defende sozinha: eu testei mudando os dados, e os totais acompanharam.", "The spreadsheet now defends itself: I tested it by changing the data, and the totals kept up."), quem="hazel"),
    ],
    "diario": P("Aponte, não digite: a fórmula lê os dados das células. Número digitado (no lugar ou dentro da fórmula) não acompanha as mudanças.", "Point, don't type: a formula reads data from cells. A typed number (instead of or inside a formula) doesn't keep up with changes."),
}

d_cells = {
    "id": "desafio-inventario-da-despensa", "mundo": "01", "tipo": "desafio", "minutos": 6, "quem": "hazel",
    "titulo": P("Desafio: o inventário da despensa", "Challenge: the pantry inventory"),
    "exercicios": [
        banc(P("Monte o inventário: em **D2**, o valor de cada item (quantidade × preço), copiado até **D6**. Em **D7**, o valor total do armazém, somando D2 a D6 com +.", "Build the inventory: in **D2**, each item's value (quantity × price), copied down to **D6**. In **D7**, the warehouse's total value, adding D2 to D6 with +."),
             grade(tab([ITEM, QTD, PRECO, TOTAL], [NOZ, 12, 3], [AVE, 20, 2], [BOL, 35, 1], [PIN, 8, 5], [CAS, 10, 4], [P("Armazém", "Warehouse")]), 4, 7,
                   editaveis=["D2:D7"], solucao={"D2": "=B2*C2", "D7": "=D2+D3+D4+D5+D6"}, preencher="D2:D6", variacoes=[{"B2": 50, "C6": 9}], exige={"semNumeros": True}, formatos={"C": "moeda", "D": "moeda"}),
             [P("Valor do item: quantidade vezes preço.", "Item value: quantity times price."),
              P("O total soma as cinco células de D2 a D6.", "The total adds the five cells from D2 to D6."),
              P("Exemplo resolvido: D2 = **=B2*C2**, copiada até D6; D7 = **=D2+D3+D4+D5+D6**.", "Worked example: D2 = **=B2*C2**, copied down to D6; D7 = **=D2+D3+D4+D5+D6**.")],
             P("Cada número da coluna D vem de uma fórmula. Mude qualquer quantidade e o total acompanha. No Mundo 03 você aprende a função SOMA, que encurta o D7.", "Every number in column D comes from a formula. Change any quantity and the total keeps up. In World 03 you learn the SUM function, which shortens D7.")),
        banc(P("A Tâmia fez a lista de compras e uma célula da coluna D ficou com número digitado. Use **Mostrar fórmulas** para achar e selecione essa célula.", "Tâmia made the shopping list and one cell in column D has a typed number. Use **Show formulas** to find it and select that cell."),
             grade(tab([ITEM, QTD, PRECO, TOTAL], [NOZ, 4, 3, "=B2*C2"], [AVE, 6, 2, 12], [GIR, 9, 1, "=B4*C4"], [PIN, 2, 5, "=B5*C5"]), 4, 5, modo="apontar", resposta="D3", inicio="D2",
                   fbCerto=P("D3 tem 12 digitado: hoje bate (6 × 2), mas não acompanha mudanças.", "D3 has 12 typed in: it matches today (6 × 2), but won't keep up with changes.")),
             [P("Todos os valores parecem certos. A diferença está no que tem dentro.", "All the values look right. The difference is what's inside."),
              P("O botão Mostrar fórmulas troca resultados por fórmulas.", "The Show formulas button swaps results for formulas."),
              P("Exemplo resolvido: com as fórmulas à mostra, D2, D4 e D5 começam com =; **D3** mostra só 12.", "Worked example: with formulas showing, D2, D4 and D5 start with =; **D3** shows just 12.")],
             P("Resultado certo hoje não prova nada. Olhe a fórmula.", "A right result today proves nothing. Look at the formula."), quem="tamia"),
    ],
}

# ===================================================================================================
# MUNDO 02 · REFERENCES
# ===================================================================================================
G_COPIA = tab([ITEM, QTD, PRECO, TOTAL], [NOZ, 12, 3, "=B2*C2"], [AVE, 20, 2, "=B3*C3"], [BOL, 35, 1, "=B4*C4"], [PIN, 8, 5, "=B5*C5"])
l_copiar = {
    "id": "copiar-formulas", "mundo": "02", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("Copiar fórmulas", "Copying formulas"),
    "seo": {"slug": "referencia-relativa-excel", "titulo": P("Referência relativa no Excel: copiar fórmula para baixo (aula grátis)", "Relative reference in Excel: copying a formula down (free lesson)"),
            "descricao": P("Entenda o que acontece quando você copia uma fórmula: as referências relativas andam junto. Pratique a alça de preenchimento numa planilha de verdade, grátis.",
                           "Understand what happens when you copy a formula: relative references move along. Practise the fill handle in a real spreadsheet, for free.")},
    "cartoes": [
        cartao(P("Escrever a mesma fórmula linha por linha cansa. Escreva uma vez e **copie para baixo**: no Excel e no Google Planilhas, é arrastar o quadradinho do canto da célula (a **alça de preenchimento**).",
                 "Writing the same formula row by row is tiring. Write it once and **copy it down**: in Excel and Google Sheets, you drag the little square at the cell's corner (the **fill handle**)."), quem="hazel",
               titulo=P("Escreva uma vez", "Write it once"),
               termo=(P("Alça de preenchimento", "Fill handle"), P("O quadradinho no canto da célula selecionada. Arrastar copia a fórmula para as células vizinhas.", "The little square at the corner of the selected cell. Dragging it copies the formula to neighbouring cells."))),
        cartao(P("A fórmula copiada não fica igual: **=B2*C2** vira **=B3*C3** na linha de baixo. Ela guarda um caminho, “as duas células à esquerda na mesma linha”, e não endereços fixos. Use **Mostrar fórmulas** para ver.",
                 "The copied formula doesn't stay the same: **=B2*C2** becomes **=B3*C3** on the row below. It stores a path, “the two cells to my left on the same row”, not fixed addresses. Use **Show formulas** to see."),
               titulo=P("A referência anda junto", "The reference moves along"),
               termo=(P("Referência relativa", "Relative reference"), P("Endereço sem $, como B2. Ao copiar a fórmula, ele anda junto com ela.", "An address without $, like B2. When you copy the formula, it moves along with it.")),
               bancada=ver(G_COPIA, 4, 5)),
        cartao(P("Copiar para baixo soma 1 nas linhas; copiar para a direita avança as letras. **=B2+C2** copiada uma coluna para a direita vira **=C2+D2**.",
                 "Copying down adds 1 to the rows; copying right moves the letters forward. **=B2+C2** copied one column to the right becomes **=C2+D2**."),
               titulo=P("Para baixo e para os lados", "Down and sideways")),
    ],
    "exercicios": [
        esc(P("D2 tem **=B2*C2**. A Hazel copia para **D5**. Que fórmula aparece em D5?", "D2 holds **=B2*C2**. Hazel copies it to **D5**. What formula appears in D5?"), [
            op("=B5*C5", "=B5*C5", True, "Desceu 3 linhas, as referências também desceram 3.", "It went down 3 rows; the references went down 3 too."),
            op("=B2*C2", "=B2*C2", False, "Assim todas as linhas mostrariam o valor das nozes. A referência relativa anda.", "Then every row would show the walnuts' value. A relative reference moves."),
            op("=B3*C3", "=B3*C3", False, "Essa é a da linha 3. Até a linha 5 são 3 linhas.", "That's the one for row 3. Row 5 is 3 rows down.")],
            [P("Quantas linhas há de D2 até D5?", "How many rows from D2 to D5?"),
             P("Cada referência sem $ anda o mesmo tanto.", "Each reference without $ moves the same amount."),
             P("Exemplo resolvido: de 2 para 5 são +3 linhas. B2 → B5 e C2 → C5: **=B5*C5**.", "Worked example: from 2 to 5 is +3 rows. B2 → B5 and C2 → C5: **=B5*C5**.")],
            P("Copiar mantém o caminho, não o endereço.", "Copying keeps the path, not the address.")),
        banc(P("Escreva o total das nozes em **D2** e copie até **D6**.", "Write the walnuts' total in **D2** and copy it down to **D6**."),
             grade(tab([ITEM, QTD, PRECO, TOTAL], [NOZ, 12, 3], [AVE, 20, 2], [BOL, 35, 1], [PIN, 8, 5], [GIR, 40, 1]), 4, 6, editaveis=["D2:D6"], solucao={"D2": "=B2*C2"}, preencher="D2:D6", variacoes=[{"B4": 10}]),
             [P("Primeiro a fórmula de D2: quantidade × preço.", "First the D2 formula: quantity × price."),
              P("Depois o botão de copiar para baixo.", "Then the copy-down button."),
              P("Exemplo resolvido: D2 = **=B2*C2**; copiar até D6 cria =B3*C3 … =B6*C6.", "Worked example: D2 = **=B2*C2**; copying down to D6 creates =B3*C3 … =B6*C6.")],
             P("Uma fórmula, cinco linhas. Clique em Mostrar fórmulas para ver cada uma apontando para a própria linha.", "One formula, five rows. Click Show formulas to see each one pointing to its own row."),
             previsao=prev(P("Depois de copiar, que fórmula vai estar em D4?", "After copying, what formula will be in D4?"),
                           [P("=B2*C2", "=B2*C2"), P("=B4*C4", "=B4*C4"), P("=D2*D3", "=D2*D3")], 1,
                           P("Desce 2 linhas, as referências descem 2: =B4*C4.", "Down 2 rows, the references go down 2: =B4*C4."))),
        esc(P("E2 tem **=C2+D2**. Copiada **uma coluna para a direita** (F2), vira o quê?", "E2 holds **=C2+D2**. Copied **one column to the right** (F2), what does it become?"), [
            op("=D2+E2", "=D2+E2", True, "Para a direita, as letras avançam uma: C → D e D → E.", "To the right, the letters move one forward: C → D and D → E."),
            op("=C3+D3", "=C3+D3", False, "Isso seria copiar para baixo. Para a direita mudam as letras.", "That would be copying down. Going right changes the letters."),
            op("=C2+D2", "=C2+D2", False, "Sem $, a referência anda também para os lados.", "Without $, the reference moves sideways too.")],
            [P("Para a direita, o que muda: letra ou número?", "Going right, what changes: letter or number?"),
             P("Cada letra avança uma.", "Each letter moves one forward."),
             P("Exemplo resolvido: C2 → D2 e D2 → E2, então **=D2+E2**.", "Worked example: C2 → D2 and D2 → E2, so **=D2+E2**.")],
            P("Para baixo mudam os números; para os lados, as letras.", "Down changes the numbers; sideways changes the letters.")),
    ],
    "diario": P("Ao copiar, referência relativa (sem $) anda junto: para baixo muda o número, para os lados muda a letra.", "When copying, a relative reference (no $) moves along: down changes the number, sideways changes the letter."),
}

G_REAJ = {**tab([P("Reajuste", "Price rise"), "10%"]), **tab([ITEM, P("Preço", "Price"), P("Novo preço", "New price")], [NOZ, 3], [AVE, 2], [BOL, 1], [PIN, 5], [CAS, 4], inicio=3)}
G_REAJ_ERR = {**G_REAJ, "C4": "=B4*(1+B1)", "C5": "=B5*(1+B2)", "C6": "=B6*(1+B3)"}
l_cifrao = {
    "id": "o-cifrao", "mundo": "02", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("O cifrão: prender uma célula", "The dollar sign: locking a cell"),
    "seo": {"slug": "referencia-absoluta-excel-cifrao", "titulo": P("Referência absoluta no Excel: para que serve o $ (aula grátis)", "Absolute reference in Excel: what the $ is for (free lesson)"),
            "descricao": P("Aprenda a usar o cifrão ($A$1) para prender uma célula quando copia a fórmula, como num reajuste ou numa taxa. Exercícios grátis numa planilha de verdade.",
                           "Learn to use the dollar sign ($A$1) to lock a cell when copying a formula, such as a price rise or a rate. Free exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("Vou reajustar os preços em 10%. Guardei o reajuste numa célula só, a **B1**, para mudar num lugar e tudo acompanhar. O novo preço das nozes é **=B4*(1+B1)**.",
                 "I'm raising prices by 10%. I kept the rise in a single cell, **B1**, so I change it in one place and everything follows. The walnuts' new price is **=B4*(1+B1)**."), quem="hazel",
               formula="=B4*(1+B1)"),
        cartao(P("Copiei para baixo e… as avelãs não subiram! A fórmula de C5 virou **=B5*(1+B2)**: o B1 andou junto e foi parar em B2, que está vazia. Clique nas células para ver.",
                 "I copied it down and… the hazelnuts didn't go up! The C5 formula became **=B5*(1+B2)**: B1 moved along and ended up at B2, which is empty. Click the cells to see."), quem="tamia",
               titulo=P("O reajuste que fugiu", "The rise that ran away"),
               bancada=ver(G_REAJ_ERR, 3, 8, destaque=["C5", "C6"], formatos={"B1": "pct", "B": "moeda", "C": "moeda"})),
        cartao(P("O **cifrão ($)** prende a referência. **$B$1** não anda quando a fórmula é copiada: $ antes do B prende a coluna, $ antes do 1 prende a linha. A fórmula certa é **=B4*(1+$B$1)**. No Excel, a tecla **F4** põe os cifrões para você.",
                 "The **dollar sign ($)** locks the reference. **$B$1** doesn't move when the formula is copied: $ before B locks the column, $ before 1 locks the row. The right formula is **=B4*(1+$B$1)**. In Excel, the **F4** key adds the dollar signs for you."),
               titulo=P("$B$1 não sai do lugar", "$B$1 stays put"), formula="=B4*(1+$B$1)",
               termo=(P("Referência absoluta", "Absolute reference"), P("Endereço com $ na coluna e na linha, como $B$1. Não muda quando a fórmula é copiada.", "An address with $ on the column and row, like $B$1. It doesn't change when the formula is copied."))),
    ],
    "exercicios": [
        esc(P("Por que o preço das avelãs não mudou depois de copiar **=B4*(1+B1)**?", "Why didn't the hazelnuts' price change after copying **=B4*(1+B1)**?"), [
            op("Porque o B1 andou para B2, que está vazia, e 1 + vazio = 1", "Because B1 moved to B2, which is empty, and 1 + empty = 1", True, "Isso: o reajuste ficou para trás e a fórmula multiplicou por 1.", "Right: the rise was left behind and the formula multiplied by 1."),
            op("Porque o reajuste só vale para a primeira linha", "Because the rise only applies to the first row", False, "O reajuste vale para todas; a fórmula é que deixou de apontar para ele.", "The rise applies to all; it's the formula that stopped pointing to it."),
            op("Porque faltou apertar Enter", "Because Enter wasn't pressed", False, "A fórmula foi gravada, só que apontando para a célula errada.", "The formula was saved, just pointing to the wrong cell.")],
            [P("Olhe a fórmula de C5: para onde ela aponta no lugar de B1?", "Look at the C5 formula: where does it point instead of B1?"),
             P("Célula vazia vale zero na conta.", "An empty cell counts as zero in maths."),
             P("Exemplo resolvido: em C5 ficou =B5*(1+B2). B2 está vazia, então é B5 × 1: o preço não muda.", "Worked example: C5 ended up with =B5*(1+B2). B2 is empty, so it's B5 × 1: the price doesn't change.")],
            P("Referência relativa a uma célula única de configuração quebra ao copiar.", "A relative reference to a single settings cell breaks when copied.")),
        banc(P("Faça o reajuste do jeito certo: em **C4**, o novo preço usando o reajuste de **B1** preso com $, e copie até **C8**.", "Do the price rise the right way: in **C4**, the new price using the rise in **B1** locked with $, then copy down to **C8**."),
             grade(G_REAJ, 3, 8, editaveis=["C4:C8"], solucao={"C4": "=B4*(1+$B$1)"}, preencher="C4:C8", variacoes=[{"B1": "25%"}], exige={"semNumeros": True}, numerosOk=[1], chips=["$"],
                   formatos={"B1": "pct", "B": "moeda", "C": "moeda"},
                   erros=[{"formula": "=B4*1,1", "fb": P("Dá certo hoje, mas o 1,1 está digitado: se o reajuste mudar em B1, os preços não acompanham. Use 1+$B$1.", "It works today, but the 1.1 is typed in: if the rise in B1 changes, the prices won't follow. Use 1+$B$1.")}]),
             [P("Novo preço = preço × (1 + reajuste).", "New price = price × (1 + rise)."),
              P("O reajuste está sempre em B1: prenda com $B$1.", "The rise is always in B1: lock it with $B$1."),
              P("Exemplo resolvido: C4 = **=B4*(1+$B$1)**, copiada até C8. O B4 anda (cada produto), o $B$1 fica.", "Worked example: C4 = **=B4*(1+$B$1)**, copied down to C8. B4 moves (each product), $B$1 stays.")],
             P("Mude o reajuste em B1 e todos os preços mudam juntos. Eu testei com 25%.", "Change the rise in B1 and every price changes together. I tested it with 25%."),
             previsao=prev(P("Se copiar **=B4*(1+$B$1)** para C6, que fórmula aparece?", "If you copy **=B4*(1+$B$1)** to C6, what formula appears?"),
                           [P("=B6*(1+$B$3)", "=B6*(1+$B$3)"), P("=B6*(1+$B$1)", "=B6*(1+$B$1)"), P("=B4*(1+$B$1)", "=B4*(1+$B$1)")], 1,
                           P("B4 anda para B6; $B$1 fica onde está.", "B4 moves to B6; $B$1 stays where it is."))),
        esc(P("Em **$B$1**, o que o cifrão antes do **1** prende?", "In **$B$1**, what does the dollar sign before the **1** lock?"), [
            op("A linha 1", "Row 1", True, "O $ prende o que vem logo depois dele: aqui, o número da linha.", "The $ locks whatever comes right after it: here, the row number."),
            op("A coluna B", "Column B", False, "A coluna é presa pelo $ antes do B.", "The column is locked by the $ before B."),
            op("O valor da célula", "The cell's value", False, "O $ prende o endereço, não o valor: se B1 mudar, a fórmula usa o novo valor.", "The $ locks the address, not the value: if B1 changes, the formula uses the new value.")],
            [P("O $ protege o pedaço do endereço que vem logo depois dele.", "The $ protects the part of the address right after it."),
             P("$B prende a coluna; $1, a linha.", "$B locks the column; $1, the row."),
             P("Exemplo resolvido: em $B$1, o primeiro $ prende o B e o segundo prende o **1** (a linha).", "Worked example: in $B$1, the first $ locks B and the second locks **1** (the row).")],
            P("O $ prende o endereço, nunca o valor.", "The $ locks the address, never the value.")),
    ],
    "diario": P("$ prende a referência ao copiar: $B$1 fica fixo. Use para células de configuração (taxa, reajuste). No Excel, F4 alterna os $.", "$ locks the reference when copying: $B$1 stays fixed. Use it for settings cells (rate, price rise). In Excel, F4 toggles the $."),
}

G_MISTA = {**tab([P("Caixas", "Boxes"), NOZ, AVE, BOL]), **tab([1], [2], [5], [10], inicio=3), "B2": 3, "C2": 2, "D2": 1, "A2": P("Preço", "Price")}
l_mistas = {
    "id": "referencias-mistas", "mundo": "02", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Referências mistas", "Mixed references"),
    "seo": {"slug": "referencia-mista-excel", "titulo": P("Referência mista no Excel: $A1 e A$1 (aula grátis com exercícios)", "Mixed reference in Excel: $A1 and A$1 (free lesson with exercises)"),
            "descricao": P("Entenda quando prender só a linha ou só a coluna ($A1, A$1) para copiar uma fórmula numa tabela inteira de uma vez. Aula grátis numa planilha de verdade.",
                           "Understand when to lock only the row or only the column ($A1, A$1) to copy a formula across a whole table at once. Free lesson in a real spreadsheet.")},
    "cartoes": [
        cartao(P("Quero uma tabela de preços por quantidade de caixas: cada célula é **caixas × preço**. As caixas estão na coluna A e os preços, na linha 2.",
                 "I want a price table by number of boxes: each cell is **boxes × price**. The boxes are in column A and the prices in row 2."), quem="hazel",
               bancada=ver(G_MISTA, 4, 6, destaque=["A3", "B2"])),
        cartao(P("Dá para prender só um pedaço. **$A3** prende a coluna A, mas a linha anda. **B$2** prende a linha 2, mas a coluna anda. É a **referência mista**.",
                 "You can lock just one part. **$A3** locks column A, but the row moves. **B$2** locks row 2, but the column moves. That's a **mixed reference**."),
               titulo=P("Prender só metade", "Locking just half"),
               termo=(P("Referência mista", "Mixed reference"), P("Endereço com só um $: $A3 prende a coluna, A$3 prende a linha.", "An address with only one $: $A3 locks the column, A$3 locks the row."))),
        cartao(P("Com **=$A3*B$2** em B3, você copia para a tabela inteira: cada célula pega as caixas da sua linha (coluna A) e o preço da sua coluna (linha 2).",
                 "With **=$A3*B$2** in B3, you copy it across the whole table: each cell takes the boxes from its row (column A) and the price from its column (row 2)."),
               titulo=P("Uma fórmula, a tabela toda", "One formula, the whole table"), formula="=$A3*B$2"),
    ],
    "exercicios": [
        esc(P("Em **$A3**, o que fica preso quando a fórmula é copiada?", "In **$A3**, what stays locked when the formula is copied?"), [
            op("A coluna A", "Column A", True, "O $ está antes do A: a coluna não muda, a linha anda.", "The $ is before A: the column doesn't change, the row moves."),
            op("A linha 3", "Row 3", False, "Para prender a linha seria A$3.", "To lock the row it would be A$3."),
            op("Nada", "Nothing", False, "Tem um $ ali: algo está preso.", "There's a $ there: something is locked.")],
            [P("O $ prende o que vem logo depois.", "The $ locks whatever comes right after it."),
             P("Depois do $ vem o A.", "After the $ comes the A."),
             P("Exemplo resolvido: $A3 copiada para baixo vira $A4; para a direita continua $A3. A **coluna A** fica.", "Worked example: $A3 copied down becomes $A4; to the right it stays $A3. **Column A** stays.")],
            P("$ antes da letra prende a coluna; $ antes do número prende a linha.", "$ before the letter locks the column; $ before the number locks the row.")),
        banc(P("Preencha a tabela inteira: escreva em **B3** uma fórmula com referências mistas e copie até **D6**.", "Fill the whole table: write a formula with mixed references in **B3** and copy it through **D6**."),
             grade(G_MISTA, 4, 6, editaveis=["B3:D6"], solucao={"B3": "=$A3*B$2"}, preencher="B3:D6", variacoes=[{"A5": 7, "C2": 6}], exige={"semNumeros": True}, chips=["$"],
                   erros=[{"formula": "=A3*B2", "fb": P("Sem $, ao copiar a fórmula perde as caixas (coluna A) e os preços (linha 2). Prenda a coluna em $A3 e a linha em B$2.", "Without $, copying loses the boxes (column A) and the prices (row 2). Lock the column in $A3 and the row in B$2.")},
                          {"formula": "=$A$3*$B$2", "fb": P("Com tudo preso, todas as células repetem 1 × 3. Deixe andar a linha das caixas e a coluna dos preços.", "With everything locked, every cell repeats 1 × 3. Let the boxes' row and the prices' column move.")}]),
             [P("As caixas estão sempre na coluna A; os preços, sempre na linha 2.", "The boxes are always in column A; the prices, always in row 2."),
              P("Prenda a coluna das caixas e a linha dos preços.", "Lock the boxes' column and the prices' row."),
              P("Exemplo resolvido: B3 = **=$A3*B$2**, copiada até D6.", "Worked example: B3 = **=$A3*B$2**, copied through D6.")],
             P("Doze células com uma fórmula só. Isso é planilha bem feita.", "Twelve cells with a single formula. That's a well-built spreadsheet."),
             previsao=prev(P("Se B3 tiver **=$A3*B$2** e for copiada para **D5**, que fórmula fica em D5?", "If B3 holds **=$A3*B$2** and is copied to **D5**, what formula ends up in D5?"),
                           [P("=$A5*D$2", "=$A5*D$2"), P("=$A3*B$2", "=$A3*B$2"), P("=$C5*D$4", "=$C5*D$4")], 0,
                           P("A coluna A e a linha 2 ficam; o resto anda.", "Column A and row 2 stay; the rest moves."))),
        esc(P("**=C$1** é copiada para **baixo**, três linhas. O que vira?", "**=C$1** is copied **down** three rows. What does it become?"), [
            op("=C$1", "=C$1", True, "A linha está presa, e para baixo só a linha mudaria. Fica igual.", "The row is locked, and going down only the row would change. It stays the same."),
            op("=C$4", "=C$4", False, "O $ antes do 1 impede a linha de andar.", "The $ before the 1 stops the row from moving."),
            op("=F$1", "=F$1", False, "Para baixo, a coluna não muda.", "Going down, the column doesn't change.")],
            [P("Para baixo, o que tentaria mudar?", "Going down, what would try to change?"),
             P("Esse pedaço está preso?", "Is that part locked?"),
             P("Exemplo resolvido: para baixo só o número mudaria, e ele está preso com $. Resultado: **=C$1**.", "Worked example: going down only the number would change, and it's locked with $. Result: **=C$1**.")],
            P("Pense em duas perguntas: para onde copio? Esse pedaço tem $?", "Ask two questions: where am I copying? Does that part have a $?")),
    ],
    "diario": P("Referência mista: $A1 prende a coluna, A$1 prende a linha. Com =$A3*B$2 uma fórmula preenche uma tabela inteira.", "Mixed reference: $A1 locks the column, A$1 locks the row. With =$A3*B$2 one formula fills a whole table."),
}

l_intervalos = {
    "id": "intervalos", "mundo": "02", "tipo": "licao", "minutos": 4, "quem": "hazel",
    "titulo": P("Intervalos", "Ranges"),
    "seo": {"slug": "intervalo-de-celulas-excel", "titulo": P("Intervalo de células no Excel: o que é A1:A5 (aula grátis)", "Cell ranges in Excel: what A1:A5 means (free lesson)"),
            "descricao": P("Aprenda a ler e escrever intervalos de células (B2:B6, A1:C3), contar quantas células eles têm e usá-los numa soma. Aula grátis com exercícios práticos.",
                           "Learn to read and write cell ranges (B2:B6, A1:C3), count how many cells they hold and use them in a sum. Free lesson with hands-on exercises.")},
    "cartoes": [
        cartao(P("Para falar de várias células de uma vez, use um **intervalo**: a primeira célula, **dois-pontos**, a última. **B2:B6** são as cinco células de B2 até B6.",
                 "To talk about several cells at once, use a **range**: the first cell, a **colon**, the last. **B2:B6** is the five cells from B2 to B6."),
               titulo=P("Do primeiro ao último", "From first to last"),
               termo=(P("Intervalo", "Range"), P("Um bloco de células, escrito como canto:canto (B2:B6, A1:C3).", "A block of cells, written as corner:corner (B2:B6, A1:C3)."))),
        cartao(P("O intervalo pode ser um retângulo: **A1:C3** vai do canto de cima à esquerda (A1) ao de baixo à direita (C3): 3 colunas × 3 linhas = 9 células.",
                 "A range can be a rectangle: **A1:C3** goes from the top-left corner (A1) to the bottom-right (C3): 3 columns × 3 rows = 9 cells."),
               titulo=P("Retângulos", "Rectangles")),
        cartao(P("Intervalos brilham com funções. **=SOMA(B2:B6)** soma o intervalo inteiro, sem escrever B2+B3+B4+B5+B6. No Mundo 03 você vai fundo nas funções.",
                 "Ranges shine with functions. **=SUM(B2:B6)** adds the whole range, without writing B2+B3+B4+B5+B6. In World 03 you'll dig into functions."), quem="hazel",
               titulo=P("Um gostinho de SOMA", "A taste of SUM"), formula="=SOMA(B2:B6)"),
    ],
    "exercicios": [
        num(P("Quantas células tem o intervalo **B2:C5**?", "How many cells are in the range **B2:C5**?"), 8,
            [P("Conte as colunas (de B a C) e as linhas (de 2 a 5).", "Count the columns (B to C) and the rows (2 to 5)."),
             P("Colunas × linhas.", "Columns × rows."),
             P("Exemplo resolvido: 2 colunas (B, C) × 4 linhas (2, 3, 4, 5) = **8** células.", "Worked example: 2 columns (B, C) × 4 rows (2, 3, 4, 5) = **8** cells.")],
            P("Um intervalo é um retângulo: colunas × linhas.", "A range is a rectangle: columns × rows."),
            erros=[erro(2, "Esse é o número de colunas. Faltou multiplicar pelas 4 linhas.", "That's the number of columns. Multiply by the 4 rows."), erro(4, "Esse é o número de linhas. São 2 colunas: multiplique.", "That's the number of rows. There are 2 columns: multiply."), erro(6, "Da linha 2 à 5 são 4 linhas (2, 3, 4 e 5), não 3.", "Rows 2 to 5 are 4 rows (2, 3, 4 and 5), not 3.")]),
        esc(P("Qual célula **não** está no intervalo **B2:D4**?", "Which cell is **not** in the range **B2:D4**?"), [
            op("E3", "E3", True, "A coluna E passa da D, o limite do intervalo.", "Column E goes past D, the edge of the range."),
            op("C3", "C3", False, "C está entre B e D; 3 está entre 2 e 4. Está dentro.", "C is between B and D; 3 is between 2 and 4. It's inside."),
            op("D4", "D4", False, "D4 é o canto de baixo à direita: está dentro.", "D4 is the bottom-right corner: it's inside.")],
            [P("A letra tem que estar entre B e D.", "The letter must be between B and D."),
             P("O número tem que estar entre 2 e 4.", "The number must be between 2 and 4."),
             P("Exemplo resolvido: E3 tem a linha certa, mas a coluna E fica fora de B a D. **E3** está fora.", "Worked example: E3 has the right row, but column E falls outside B to D. **E3** is outside.")],
            P("Dentro do intervalo = coluna entre as letras e linha entre os números.", "Inside the range = column between the letters and row between the numbers.")),
        banc(P("Em **B7**, some o estoque de B2 a B6 usando **SOMA** com um intervalo.", "In **B7**, add up the stock from B2 to B6 using **SUM** with a range."),
             grade(tab([ITEM, QTD], [NOZ, 12], [AVE, 20], [BOL, 35], [PIN, 8], [GIR, 40], [TOTAL]), 2, 7, editaveis=["B7"], solucao={"B7": "=SOMA(B2:B6)"}, variacoes=[{"B3": 1}], exige={"funcao": "SUM"}, chips=["SOMA(", ":"],
                   erros=[{"formula": "=SOMA(B2;B6)", "fb": P("Com ponto e vírgula você somou só B2 e B6. Para o bloco inteiro, use dois-pontos: B2:B6.", "With a semicolon you added only B2 and B6. For the whole block, use a colon: B2:B6.")},
                          {"formula": "=SOMA(B2,B6)", "fb": P("Com vírgula você somou só B2 e B6. Para o bloco inteiro, use dois-pontos: B2:B6.", "With a comma you added only B2 and B6. For the whole block, use a colon: B2:B6.")}]),
             [P("SOMA recebe o intervalo entre parênteses.", "SUM takes the range in brackets."),
              P("O intervalo vai da primeira à última célula, com dois-pontos.", "The range goes from the first to the last cell, with a colon."),
              P("Exemplo resolvido: B7 = **=SOMA(B2:B6)**, que dá 115.", "Worked example: B7 = **=SUM(B2:B6)**, which gives 115.")],
             P("Dois-pontos = “até”. Ponto e vírgula = “e”.", "Colon = “through”. Semicolon (or comma) = “and”.")),
    ],
    "diario": P("Intervalo: primeira:última (B2:B6). Retângulo de colunas × linhas. Dois-pontos é “até”; ponto e vírgula separa argumentos.", "Range: first:last (B2:B6). A rectangle of columns × rows. The colon means “through”; the semicolon (or comma) separates arguments."),
}

G_PRECOS = {**tab([P("Reajuste", "Price rise"), "8%"]), **tab([ITEM, P("Preço", "Price"), P("Novo", "New"), QTD, TOTAL], [NOZ, 3, None, 12], [AVE, 2, None, 20], [BOL, 1, None, 35], [PIN, 5, None, 8], [CAS, 4, None, 10], inicio=3)}
d_refs = {
    "id": "desafio-tabela-de-precos", "mundo": "02", "tipo": "desafio", "minutos": 7, "quem": "hazel",
    "titulo": P("Desafio: a tabela de preços", "Challenge: the price table"),
    "exercicios": [
        banc(P("A tabela nova do armazém: em **C4**, o novo preço com o reajuste de **B1** (copie até C8); em **E4**, o total do item, novo preço × quantidade (copie até E8).", "The warehouse's new table: in **C4**, the new price with the rise in **B1** (copy down to C8); in **E4**, the item total, new price × quantity (copy down to E8)."),
             grade(G_PRECOS, 5, 8, editaveis=["C4:C8", "E4:E8"], solucao={"C4": "=B4*(1+$B$1)", "E4": "=C4*D4"}, preencher=["C4:C8", "E4:E8"], variacoes=[{"B1": "15%", "D6": 3}], exige={"semNumeros": True}, numerosOk=[1], chips=["$"],
                   formatos={"B1": "pct", "B": "moeda", "C": "moeda", "E": "moeda"}),
             [P("Qual referência precisa de $: a do preço ou a do reajuste?", "Which reference needs a $: the price or the rise?"),
              P("O total usa o preço novo (coluna C) e a quantidade (coluna D), ambos da mesma linha: nada de $.", "The total uses the new price (column C) and the quantity (column D), both on the same row: no $."),
              P("Exemplo resolvido: C4 = **=B4*(1+$B$1)** até C8; E4 = **=C4*D4** até E8.", "Worked example: C4 = **=B4*(1+$B$1)** down to C8; E4 = **=C4*D4** down to E8.")],
             P("Você decidiu, em cada fórmula, o que anda e o que fica. É isso que separa planilha frágil de planilha confiável.", "You decided, in each formula, what moves and what stays. That's what separates a fragile spreadsheet from a reliable one.")),
        esc(P("A Tâmia vai copiar **=B4/B$9** de C4 até C8 para calcular a fatia de cada item no total (que está em B9). Funciona?", "Tâmia will copy **=B4/B$9** from C4 down to C8 to work out each item's share of the total (in B9). Does it work?"), [
            op("Sim: para baixo só a linha andaria, e a do total está presa", "Yes: going down only the row would move, and the total's row is locked", True, "Copiando só para baixo, B$9 basta. $B$9 também funcionaria, e é mais seguro se um dia copiar para os lados.", "Copying only down, B$9 is enough. $B$9 would also work, and it's safer if you ever copy sideways."),
            op("Não: precisa ser $B$9", "No: it has to be $B$9", False, "$B$9 também funciona, mas para baixo só a linha muda, e ela já está presa.", "$B$9 works too, but going down only the row changes, and it's already locked."),
            op("Não: B4 também precisa de $", "No: B4 needs a $ too", False, "B4 tem que andar, para cada linha pegar o próprio item.", "B4 has to move, so each row takes its own item.")],
            [P("Copiando para baixo, que pedaço do endereço muda?", "Copying down, which part of the address changes?"),
             P("Esse pedaço está preso no B$9?", "Is that part locked in B$9?"),
             P("Exemplo resolvido: em C8 fica =B8/B$9. O item andou, o total ficou. Funciona.", "Worked example: C8 ends up with =B8/B$9. The item moved, the total stayed. It works.")],
            P("Prenda só o que precisa ficar, na direção em que você copia.", "Lock only what must stay, in the direction you're copying."), quem="tamia"),
    ],
}

# ===================================================================================================
# MUNDO 03 · MATH
# ===================================================================================================
l_ordem = {
    "id": "ordem-das-contas", "mundo": "03", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("Ordem das contas", "Order of operations"),
    "seo": {"slug": "ordem-das-operacoes-excel", "titulo": P("Ordem das operações no Excel: parênteses primeiro (aula grátis)", "Order of operations in Excel: brackets first (free lesson)"),
            "descricao": P("Entenda por que =2+3*4 dá 14 e não 20, quando usar parênteses numa fórmula e como calcular desconto e média sem errar. Aula grátis com exercícios.",
                           "Understand why =2+3*4 gives 14 and not 20, when to use brackets in a formula and how to work out discounts and averages without mistakes. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("A planilha segue a ordem da matemática: primeiro **potência (^)**, depois **multiplicação e divisão**, por último **soma e subtração**. Em **=2+3*4**, ela faz 3 × 4 = 12 e só depois soma 2: **14**.",
                 "The spreadsheet follows maths order: first **powers (^)**, then **multiplication and division**, lastly **addition and subtraction**. In **=2+3*4**, it does 3 × 4 = 12 and only then adds 2: **14**."),
               titulo=P("Quem vem primeiro", "Who goes first"), formula="=2+3*4"),
        cartao(P("Quer outra ordem? Use **parênteses**: o que está dentro é feito primeiro. **=(2+3)*4** dá **20**.",
                 "Want a different order? Use **brackets**: whatever is inside goes first. **=(2+3)*4** gives **20**."),
               titulo=P("Parênteses mandam", "Brackets rule"), formula="=(2+3)*4",
               termo=(P("Precedência", "Precedence"), P("A ordem em que a planilha faz as contas: ( ), ^, * e /, + e -.", "The order the spreadsheet does the maths: ( ), ^, * and /, + and -."))),
        cartao(P("Eu calculei a média de dois dias assim: **=B2+C2/2**. Deu um número enorme…", "I worked out the average of two days like this: **=B2+C2/2**. I got a huge number…"), quem="tamia",
               titulo=P("A média que deu errado", "The average gone wrong")),
    ],
    "exercicios": [
        num(P("O que a planilha mostra com **=2+3*4**?", "What does the spreadsheet show for **=2+3*4**?"), 14,
            [P("Multiplicação vem antes da soma.", "Multiplication comes before addition."),
             P("Faça 3 × 4 primeiro.", "Do 3 × 4 first."),
             P("Exemplo resolvido: 3 × 4 = 12; 2 + 12 = **14**.", "Worked example: 3 × 4 = 12; 2 + 12 = **14**.")],
            P("Sem parênteses, * e / vêm antes de + e -.", "Without brackets, * and / come before + and -."),
            erros=[erro(20, "20 seria (2 + 3) × 4. Sem parênteses, a multiplicação vem primeiro.", "20 would be (2 + 3) × 4. Without brackets, multiplication goes first.")], formula="=2+3*4"),
        esc(P("A Tâmia quer a média de B2 e C2. Qual fórmula está certa?", "Tâmia wants the average of B2 and C2. Which formula is right?"), [
            op("=(B2+C2)/2", "=(B2+C2)/2", True, "Os parênteses fazem a soma antes da divisão.", "The brackets do the sum before the division."),
            op("=B2+C2/2", "=B2+C2/2", False, "Divide só o C2 por 2 e soma o B2 inteiro.", "It divides only C2 by 2 and adds all of B2."),
            op("=B2/2+C2", "=B2/2+C2", False, "Divide só o B2.", "It divides only B2.")],
            [P("A média soma primeiro e divide depois.", "An average adds first and divides after."),
             P("Como forçar a soma a vir antes da divisão?", "How do you force the sum to come before the division?"),
             P("Exemplo resolvido: com B2 = 10 e C2 = 20, **=(B2+C2)/2** dá 15; =B2+C2/2 dá 20.", "Worked example: with B2 = 10 and C2 = 20, **=(B2+C2)/2** gives 15; =B2+C2/2 gives 20.")],
            P("Na dúvida, ponha parênteses: eles nunca atrapalham.", "When in doubt, add brackets: they never hurt."), quem="tamia"),
        banc(P("Preço com desconto: em **D2**, aplique o desconto de C2 ao preço de B2. Copie até **D5**.", "Discounted price: in **D2**, apply the C2 discount to the B2 price. Copy down to **D5**."),
             grade(tab([ITEM, PRECO, P("Desconto", "Discount"), P("Com desconto", "Discounted")], [NOZ, 10, "10%"], [AVE, 8, "25%"], [BOL, 4, "50%"], [PIN, 20, "5%"]), 4, 5,
                   editaveis=["D2:D5"], solucao={"D2": "=B2*(1-C2)"}, preencher="D2:D5", variacoes=[{"C3": "40%"}], exige={"semNumeros": True}, numerosOk=[1],
                   formatos={"B": "moeda", "C": "pct", "D": "moeda"},
                   erros=[{"formula": "=B2*1-C2", "fb": P("Sem parênteses, a planilha faz B2 × 1 e depois tira C2 (0,10). Ponha o 1-C2 entre parênteses.", "Without brackets, the spreadsheet does B2 × 1 and then subtracts C2 (0.10). Put 1-C2 in brackets.")},
                          {"formula": "=B2-C2", "fb": P("Você tirou 0,10 real, não 10%. Desconto é preço × (1 − desconto).", "You took off 0.10, not 10%. A discount is price × (1 − discount).")}]),
             [P("Com 10% de desconto, você paga 90% do preço.", "With a 10% discount, you pay 90% of the price."),
              P("90% = 1 − 10%. Os parênteses garantem a ordem.", "90% = 1 − 10%. The brackets guarantee the order."),
              P("Exemplo resolvido: D2 = **=B2*(1-C2)**, copiada até D5.", "Worked example: D2 = **=B2*(1-C2)**, copied down to D5.")],
             P("Preço × (1 − desconto). Os parênteses fizeram toda a diferença.", "Price × (1 − discount). The brackets made all the difference.")),
    ],
    "diario": P("Ordem: ( ), depois ^, depois * e /, depois + e -. Média de dois: =(B2+C2)/2. Desconto: =B2*(1-C2).", "Order: ( ), then ^, then * and /, then + and -. Average of two: =(B2+C2)/2. Discount: =B2*(1-C2)."),
}

G_VENDAS = tab([P("Dia", "Day"), P("Vendas", "Sales")], [P("Seg", "Mon"), 120], [P("Ter", "Tue"), 95], [P("Qua", "Wed"), 140], [P("Qui", "Thu"), 80], [P("Sex", "Fri"), 165], [P("Sáb", "Sat"), 200], [TOTAL], [P("Média", "Average")])
l_soma = {
    "id": "soma-e-media", "mundo": "03", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("SOMA e MÉDIA", "SUM and AVERAGE"),
    "seo": {"slug": "funcao-soma-e-media-excel", "titulo": P("Função SOMA e MÉDIA no Excel: aula grátis com exercícios", "SUM and AVERAGE in Excel: free lesson with exercises"),
            "descricao": P("Aprenda as funções SOMA e MÉDIA (SUM e AVERAGE): como escrever, como usar intervalos e por que a média ignora células vazias. Exercícios grátis numa planilha.",
                           "Learn the SUM and AVERAGE functions: how to write them, how to use ranges and why the average ignores empty cells. Free exercises in a spreadsheet.")},
    "cartoes": [
        cartao(P("Uma **função** é uma conta pronta, com nome. Você escreve o nome e, entre parênteses, os **argumentos**: **=SOMA(B2:B7)** soma tudo de B2 a B7.",
                 "A **function** is a ready-made calculation with a name. You write the name and, in brackets, the **arguments**: **=SUM(B2:B7)** adds everything from B2 to B7."),
               titulo=P("Contas prontas", "Ready-made maths"), formula="=SOMA(B2:B7)",
               termo=(P("Função", "Function"), P("Conta pronta com nome, como SOMA. Recebe argumentos entre parênteses.", "A ready-made calculation with a name, like SUM. It takes arguments in brackets."))),
        cartao(P("**MÉDIA** soma e divide pela quantidade de números. **=MÉDIA(B2:B7)** dá o valor típico de um dia de vendas.",
                 "**AVERAGE** adds up and divides by how many numbers there are. **=AVERAGE(B2:B7)** gives a typical day of sales."),
               titulo=P("A média", "The average"), formula="=MÉDIA(B2:B7)"),
        cartao(P("Detalhe que pega muita gente: a MÉDIA **ignora células vazias**. Célula vazia não é zero para ela. Se um dia ficou sem registro, ele não conta na divisão.",
                 "A detail that catches many people: AVERAGE **ignores empty cells**. An empty cell isn't zero to it. If a day has no record, it doesn't count in the division."), quem="hazel",
               titulo=P("Vazio não é zero", "Empty isn't zero")),
    ],
    "exercicios": [
        banc(P("A semana do armazém: em **B8**, o total de vendas (SOMA). Em **B9**, a média por dia (MÉDIA). Use os dias de B2 a B7.", "The warehouse's week: in **B8**, total sales (SUM). In **B9**, the average per day (AVERAGE). Use the days from B2 to B7."),
             grade(G_VENDAS, 2, 9, editaveis=["B8", "B9"], solucao={"B8": "=SOMA(B2:B7)", "B9": "=MÉDIA(B2:B7)"}, variacoes=[{"B4": 10}], exige={"funcao": {"B8": "SUM", "B9": "AVERAGE"}}, chips=["SOMA(", "MÉDIA(", ":"],
                   erros=[{"celula": "B9", "formula": "=MÉDIA(B2:B8)", "fb": P("O intervalo pegou o B8, que é o total: a média ficou inflada. Use só os dias, B2:B7.", "The range included B8, the total: the average got inflated. Use only the days, B2:B7.")}]),
             [P("Nome da função, parêntese, intervalo, parêntese.", "Function name, bracket, range, bracket."),
              P("Cuidado para a média não incluir a linha do total.", "Make sure the average doesn't include the total row."),
              P("Exemplo resolvido: B8 = **=SOMA(B2:B7)** (800); B9 = **=MÉDIA(B2:B7)** (133,33…).", "Worked example: B8 = **=SUM(B2:B7)** (800); B9 = **=AVERAGE(B2:B7)** (133.33…).")],
             P("SOMA e MÉDIA são as funções mais usadas do mundo. Agora são suas.", "SUM and AVERAGE are the most used functions in the world. Now they're yours.")),
        num(P("B2 = 10, **B3 vazia**, B4 = 20, B5 = 30. Quanto dá **=MÉDIA(B2:B5)**?", "B2 = 10, **B3 empty**, B4 = 20, B5 = 30. What does **=AVERAGE(B2:B5)** give?"), 20,
            [P("Quantos números existem de verdade no intervalo?", "How many actual numbers are in the range?"),
             P("A célula vazia não entra na divisão.", "The empty cell doesn't count in the division."),
             P("Exemplo resolvido: (10 + 20 + 30) ÷ 3 = 60 ÷ 3 = **20**.", "Worked example: (10 + 20 + 30) ÷ 3 = 60 ÷ 3 = **20**.")],
            P("Vazia não conta; se fosse 0 digitado, contaria (e a média seria 15).", "Empty doesn't count; if it were a typed 0, it would (and the average would be 15)."),
            erros=[erro(15, "15 trataria a vazia como zero (60 ÷ 4). A MÉDIA ignora vazias: divide por 3.", "15 treats the empty cell as zero (60 ÷ 4). AVERAGE ignores empty cells: divide by 3.")]),
        esc(P("Qual a diferença entre **=SOMA(B2:B6)** e **=SOMA(B2;B6)**?", "What's the difference between **=SUM(B2:B6)** and **=SUM(B2;B6)**?"), [
            op("A primeira soma B2 até B6; a segunda soma só B2 e B6", "The first adds B2 through B6; the second adds only B2 and B6", True, "Dois-pontos é “até”; ponto e vírgula (no Excel em inglês, vírgula) separa argumentos.", "A colon means “through”; a semicolon (or comma) separates arguments."),
            op("Nenhuma, as duas somam tudo", "None, both add everything", False, "O separador muda tudo: a segunda pula B3, B4 e B5.", "The separator changes everything: the second skips B3, B4 and B5."),
            op("A segunda dá erro", "The second gives an error", False, "Não dá erro: soma só as duas células citadas.", "It's not an error: it adds just the two cells named.")],
            [P("O que significa o dois-pontos?", "What does the colon mean?"),
             P("E o ponto e vírgula?", "And the semicolon?"),
             P("Exemplo resolvido: B2:B6 = cinco células; B2;B6 = duas células.", "Worked example: B2:B6 = five cells; B2;B6 = two cells.")],
            P("Dois-pontos: até. Ponto e vírgula: e.", "Colon: through. Semicolon: and.")),
    ],
    "diario": P("Função = nome + (argumentos). SOMA(B2:B7) soma; MÉDIA(B2:B7) soma e divide pela quantidade de números (vazias não contam).", "Function = name + (arguments). SUM(B2:B7) adds; AVERAGE(B2:B7) adds and divides by how many numbers (empty cells don't count)."),
}

G_PESO = tab([P("Saco", "Bag"), P("Peso (kg)", "Weight (kg)"), "", P("Resumo", "Summary"), ""], ["A", 12], ["B", 8], ["C", P("sem dado", "no data")], ["D", 15], ["E", 6], ["F", 21])
G_PESO.update({"D2": P("Mais pesado", "Heaviest"), "D3": P("Mais leve", "Lightest"), "D4": P("Pesados", "Weighed"), "D5": P("Sacos", "Bags")})
l_minmax = {
    "id": "minimo-maximo-e-contagens", "mundo": "03", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("MÍNIMO, MÁXIMO e contagens", "MIN, MAX and counts"),
    "seo": {"slug": "maximo-minimo-cont-num-excel", "titulo": P("MÁXIMO, MÍNIMO, CONT.NÚM e CONT.VALORES no Excel (grátis)", "MAX, MIN, COUNT and COUNTA in Excel (free lesson)"),
            "descricao": P("Aprenda a achar o maior e o menor valor e a contar células com número ou com qualquer conteúdo (MÁXIMO, MÍNIMO, CONT.NÚM, CONT.VALORES). Exercícios grátis.",
                           "Learn to find the largest and smallest values and to count cells with numbers or any content (MAX, MIN, COUNT, COUNTA). Free exercises.")},
    "cartoes": [
        cartao(P("**MÁXIMO** acha o maior valor de um intervalo e **MÍNIMO**, o menor. Em inglês, MAX e MIN. Ótimo para achar o saco mais pesado sem olhar um por um.",
                 "**MAX** finds the largest value in a range and **MIN**, the smallest. Great for finding the heaviest bag without checking one by one."),
               titulo=P("O maior e o menor", "The largest and the smallest"), formula="=MÁXIMO(B2:B7)"),
        cartao(P("Para contar: **CONT.NÚM** conta só as células com **número**; **CONT.VALORES** conta as que têm **qualquer coisa**. Em inglês, COUNT e COUNTA.",
                 "To count: **COUNT** counts only cells with a **number**; **COUNTA** counts those with **anything** in them."),
               titulo=P("Contar não é somar", "Counting isn't adding"),
               termo=(P("CONT.NÚM e CONT.VALORES", "COUNT and COUNTA"), P("Contam células: só com número, ou com qualquer conteúdo. Vazias ficam de fora das duas.", "They count cells: only those with numbers, or with any content. Empty cells are left out of both."))),
        cartao(P("Se um saco tem “sem dado”, ele entra no CONT.VALORES mas não no CONT.NÚM. A diferença entre os dois mostra quantos registros estão faltando.",
                 "If a bag says “no data”, it counts in COUNTA but not in COUNT. The difference between the two shows how many records are missing."), quem="hazel",
               bancada=ver(G_PESO, 2, 7, destaque=["B4"])),
    ],
    "exercicios": [
        banc(P("Complete o resumo dos sacos: em **E2**, o mais pesado; em **E3**, o mais leve; em **E4**, quantos têm peso registrado (número); em **E5**, quantos sacos há (qualquer conteúdo na coluna B).", "Complete the bag summary: in **E2**, the heaviest; in **E3**, the lightest; in **E4**, how many have a recorded weight (number); in **E5**, how many bags there are (any content in column B)."),
             grade(G_PESO, 5, 7, editaveis=["E2:E5"], solucao={"E2": "=MÁXIMO(B2:B7)", "E3": "=MÍNIMO(B2:B7)", "E4": "=CONT.NÚM(B2:B7)", "E5": "=CONT.VALORES(B2:B7)"},
                   variacoes=[{"B4": 30}], exige={"funcao": {"E2": "MAX", "E3": "MIN", "E4": "COUNT", "E5": "COUNTA"}}, chips=["MÁXIMO(", "MÍNIMO(", "CONT.NÚM(", "CONT.VALORES(", ":"]),
             [P("As quatro funções usam o mesmo intervalo: B2:B7.", "All four functions use the same range: B2:B7."),
              P("“sem dado” é texto: conta em uma das contagens, não na outra.", "“no data” is text: it counts in one of the counts, not the other."),
              P("Exemplo resolvido: **=MÁXIMO(B2:B7)** (21), **=MÍNIMO(B2:B7)** (6), **=CONT.NÚM(B2:B7)** (5), **=CONT.VALORES(B2:B7)** (6).", "Worked example: **=MAX(B2:B7)** (21), **=MIN(B2:B7)** (6), **=COUNT(B2:B7)** (5), **=COUNTA(B2:B7)** (6).")],
             P("Mudei o saco C para 30 kg e o resumo acompanhou: o mais pesado virou 30 e os pesados viraram 6.", "I changed bag C to 30 kg and the summary kept up: the heaviest became 30 and the weighed count became 6.")),
        num(P("Num intervalo com **8, “sem dado”, 5, vazio, 3**, quanto dá **CONT.NÚM**?", "In a range with **8, “no data”, 5, empty, 3**, what does **COUNT** give?"), 3,
            [P("CONT.NÚM só conta números.", "COUNT only counts numbers."),
             P("Texto e vazio ficam de fora.", "Text and empty cells are left out."),
             P("Exemplo resolvido: 8, 5 e 3 são números → **3**.", "Worked example: 8, 5 and 3 are numbers → **3**.")],
            P("CONT.NÚM = 3 e CONT.VALORES = 4 (o texto conta, o vazio não).", "COUNT = 3 and COUNTA = 4 (the text counts, the empty cell doesn't)."),
            erros=[erro(4, "4 seria o CONT.VALORES, que conta o texto. CONT.NÚM só conta números.", "4 would be COUNTA, which counts text. COUNT only counts numbers."), erro(5, "As vazias não contam em nenhuma das duas.", "Empty cells count in neither.")]),
        esc(P("A Hazel quer saber **quantos** produtos estão na lista (nomes na coluna A). Qual função?", "Hazel wants to know **how many** products are on the list (names in column A). Which function?"), [
            op("CONT.VALORES(A2:A20)", "COUNTA(A2:A20)", True, "Nomes são texto: CONT.VALORES conta qualquer conteúdo.", "Names are text: COUNTA counts any content."),
            op("CONT.NÚM(A2:A20)", "COUNT(A2:A20)", False, "Daria zero: não há número na coluna de nomes.", "It would give zero: there are no numbers in the name column."),
            op("SOMA(A2:A20)", "SUM(A2:A20)", False, "Somar nomes não faz sentido: dá zero.", "Adding names makes no sense: it gives zero.")],
            [P("O que tem na coluna A: número ou texto?", "What's in column A: numbers or text?"),
             P("Qual contagem aceita texto?", "Which count accepts text?"),
             P("Exemplo resolvido: nomes são texto, então **CONT.VALORES**.", "Worked example: names are text, so **COUNTA**.")],
            P("Contar números: CONT.NÚM. Contar qualquer coisa: CONT.VALORES.", "Count numbers: COUNT. Count anything: COUNTA.")),
    ],
    "diario": P("MÁXIMO e MÍNIMO: maior e menor. CONT.NÚM conta números; CONT.VALORES conta qualquer conteúdo. A diferença mostra registros faltando.", "MAX and MIN: largest and smallest. COUNT counts numbers; COUNTA counts any content. The difference shows missing records."),
}

G_FATIA = {**tab([P("Categoria", "Category"), P("Gasto", "Spend"), P("Fatia", "Share")], [P("Sementes", "Seeds"), 450], [P("Embalagens", "Packaging"), 150], [P("Transporte", "Transport"), 300], [P("Energia", "Power"), 100]), "A6": TOTAL, "B6": "=SOMA(B2:B5)"}
l_pct = {
    "id": "porcentagem-e-arred", "mundo": "03", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Porcentagem e ARRED", "Percentages and ROUND"),
    "seo": {"slug": "porcentagem-no-excel", "titulo": P("Como calcular porcentagem no Excel e arredondar (aula grátis)", "How to calculate percentages in Excel and round (free lesson)"),
            "descricao": P("Calcule a porcentagem de cada item no total, entenda o formato % e a função ARRED (ROUND), e a diferença entre arredondar e só mudar a aparência. Grátis.",
                           "Work out each item's percentage of the total, understand the % format and the ROUND function, and the difference between rounding and just changing the look. Free.")},
    "cartoes": [
        cartao(P("Porcentagem é uma **parte dividida pelo todo**. Se sementes custaram 450 de um total de 1.000, a fatia é **450/1000 = 0,45**, que com formato de porcentagem aparece como **45%**.",
                 "A percentage is a **part divided by the whole**. If seeds cost 450 out of a total of 1,000, the share is **450/1000 = 0.45**, which with percentage format shows as **45%**."),
               titulo=P("Parte ÷ todo", "Part ÷ whole"),
               termo=(P("Porcentagem", "Percentage"), P("Parte ÷ todo. 0,45 e 45% são o mesmo número, com formatos diferentes.", "Part ÷ whole. 0.45 and 45% are the same number, with different formats."))),
        cartao(P("Para calcular a fatia de cada categoria e copiar para baixo, o total precisa ficar preso: **=B2/$B$6**. Lembra do cifrão?",
                 "To work out each category's share and copy it down, the total must stay locked: **=B2/$B$6**. Remember the dollar sign?"), quem="hazel",
               formula="=B2/$B$6", bancada=ver(G_FATIA, 3, 6, destaque=["B6"], formatos={"C": "pct"})),
        cartao(P("Formatar com menos casas só muda a **aparência**: o número de verdade continua com todas as casas. Para arredondar de fato, use **ARRED(valor; casas)**: **=ARRED(10/3; 2)** guarda 3,33.",
                 "Formatting with fewer decimals only changes the **look**: the real number keeps all its decimals. To actually round, use **ROUND(value, digits)**: **=ROUND(10/3, 2)** stores 3.33."),
               titulo=P("Arredondar de verdade", "Really rounding"), formula="=ARRED(10/3;2)"),
    ],
    "exercicios": [
        num(P("Quanto é **25% de 80**?", "What is **25% of 80**?"), 20,
            [P("25% = 0,25.", "25% = 0.25."),
             P("“De” vira multiplicação.", "“Of” means multiply."),
             P("Exemplo resolvido: 0,25 × 80 = **20**. Na planilha: =25%*80.", "Worked example: 0.25 × 80 = **20**. In the spreadsheet: =25%*80.")],
            P("x% de um valor = valor × x%.", "x% of a value = value × x%."),
            erros=[erro(2000, "Multiplicou por 25, não por 25%. 25% é 0,25.", "You multiplied by 25, not 25%. 25% is 0.25."), erro(3.2, "Dividiu 80 por 25. 25% de 80 é 80 × 0,25.", "You divided 80 by 25. 25% of 80 is 80 × 0.25.")]),
        banc(P("A fatia de cada gasto no orçamento: em **C2**, divida o gasto pelo total (B6, preso com $) e copie até **C5**.", "Each expense's share of the budget: in **C2**, divide the spend by the total (B6, locked with $) and copy down to **C5**."),
             grade(G_FATIA, 3, 6, editaveis=["C2:C5"], solucao={"C2": "=B2/$B$6"}, preencher="C2:C5", variacoes=[{"B3": 650}], exige={"semNumeros": True}, chips=["$"], formatos={"C": "pct"},
                   erros=[{"celula": "C3", "valor": {"erro": "div0"}, "fb": P("#DIV/0! nas copiadas: o B6 andou para B7, que está vazia. Prenda o total com $B$6.", "#DIV/0! in the copies: B6 moved to B7, which is empty. Lock the total with $B$6.")}]),
             [P("Fatia = parte ÷ total.", "Share = part ÷ total."),
              P("O total está sempre em B6: prenda com $.", "The total is always in B6: lock it with $."),
              P("Exemplo resolvido: C2 = **=B2/$B$6**, copiada até C5 (45%, 15%, 30% e 10%).", "Worked example: C2 = **=B2/$B$6**, copied down to C5 (45%, 15%, 30% and 10%).")],
             P("As fatias somam 100%. Se um gasto mudar, todas se recalculam.", "The shares add up to 100%. If one expense changes, they all recalculate."),
             previsao=prev(P("Sem o $, o que aparece em C3 depois de copiar =B2/B6?", "Without the $, what shows in C3 after copying =B2/B6?"),
                           [P("15%", "15%"), P("#DIV/0!", "#DIV/0!"), P("45%", "45%")], 1,
                           P("Vira =B3/B7, e B7 está vazia: divisão por zero.", "It becomes =B3/B7, and B7 is empty: division by zero."))),
        esc(P("A célula mostra **3,33** porque foi formatada com 2 casas, mas guarda 10/3. Multiplicando por 3, o que dá?", "The cell shows **3.33** because it's formatted to 2 decimals, but it holds 10/3. Multiplying by 3, what do you get?"), [
            op("10", "10", True, "O valor real continua sendo 3,3333…; formatação não arredonda.", "The real value is still 3.3333…; formatting doesn't round."),
            op("9,99", "9.99", False, "Seria 9,99 só se o número tivesse sido arredondado com ARRED.", "It would be 9.99 only if the number had been rounded with ROUND."),
            op("Erro", "Error", False, "Não há erro: é só uma conta.", "There's no error: it's just a calculation.")],
            [P("O formato muda o que você vê ou o que está guardado?", "Does the format change what you see or what's stored?"),
             P("A célula ainda guarda 3,3333…", "The cell still holds 3.3333…"),
             P("Exemplo resolvido: 3,3333… × 3 = **10**. Com =ARRED(10/3;2), daria 9,99.", "Worked example: 3.3333… × 3 = **10**. With =ROUND(10/3, 2), it would be 9.99.")],
            P("Formato muda a aparência; ARRED muda o valor.", "Format changes the look; ROUND changes the value.")),
    ],
    "diario": P("Porcentagem = parte ÷ todo (=B2/$B$6). Formato % só muda a aparência; ARRED(valor;casas) arredonda de verdade.", "Percentage = part ÷ whole (=B2/$B$6). The % format only changes the look; ROUND(value, digits) really rounds."),
}

G_ORC = {**tab([P("Categoria", "Category"), P("Gasto", "Spend"), P("Fatia", "Share")], [P("Sementes", "Seeds"), 520], [P("Embalagens", "Packaging"), 130], [P("Transporte", "Transport"), 260], [P("Energia", "Power"), 90], [P("Aluguel", "Rent"), 400]),
         "A7": TOTAL, "A8": P("Média", "Average"), "A9": P("Maior gasto", "Biggest")}
d_math = {
    "id": "desafio-orcamento-do-mes", "mundo": "03", "tipo": "desafio", "minutos": 7, "quem": "hazel",
    "titulo": P("Desafio: o orçamento do mês", "Challenge: the monthly budget"),
    "exercicios": [
        banc(P("Feche o orçamento: em **B7**, o total; em **B8**, a média por categoria; em **B9**, o maior gasto; e em **C2**, a fatia de cada categoria no total, copiada até **C6**.", "Close the budget: in **B7**, the total; in **B8**, the average per category; in **B9**, the biggest expense; and in **C2**, each category's share of the total, copied down to **C6**."),
             grade(G_ORC, 3, 9, editaveis=["B7:B9", "C2:C6"], solucao={"B7": "=SOMA(B2:B6)", "B8": "=MÉDIA(B2:B6)", "B9": "=MÁXIMO(B2:B6)", "C2": "=B2/$B$7"}, preencher="C2:C6",
                   alvos=["B7", "B8", "B9", "C2:C6"], variacoes=[{"B2": 100, "B6": 900}], exige={"semNumeros": True, "funcao": {"B7": "SUM", "B8": "AVERAGE", "B9": "MAX"}},
                   formatos={"B": "moeda", "C": "pct"}, chips=["SOMA(", "MÉDIA(", "MÁXIMO(", "$", ":"]),
             [P("Total, média e maior: SOMA, MÉDIA e MÁXIMO no intervalo B2:B6.", "Total, average and biggest: SUM, AVERAGE and MAX on B2:B6."),
              P("A fatia divide pelo total, que precisa ficar preso.", "The share divides by the total, which must stay locked."),
              P("Exemplo resolvido: B7 = **=SOMA(B2:B6)**, B8 = **=MÉDIA(B2:B6)**, B9 = **=MÁXIMO(B2:B6)**, C2 = **=B2/$B$7** até C6.", "Worked example: B7 = **=SUM(B2:B6)**, B8 = **=AVERAGE(B2:B6)**, B9 = **=MAX(B2:B6)**, C2 = **=B2/$B$7** down to C6.")],
             P("Orçamento fechado, e testado com outros gastos. A Hazel finalmente sabe para onde vai o dinheiro.", "Budget closed, and tested with other expenses. Hazel finally knows where the money goes.")),
        num(P("Uma fórmula da Tâmia: **=10+20/2*3**. Quanto dá?", "One of Tâmia's formulas: **=10+20/2*3**. What does it give?"), 40,
            [P("Divisão e multiplicação vêm antes da soma, da esquerda para a direita.", "Division and multiplication come before addition, left to right."),
             P("Primeiro 20 / 2, depois × 3.", "First 20 / 2, then × 3."),
             P("Exemplo resolvido: 20 / 2 = 10; 10 × 3 = 30; 10 + 30 = **40**.", "Worked example: 20 / 2 = 10; 10 × 3 = 30; 10 + 30 = **40**.")],
            P("* e / têm a mesma força: resolve da esquerda para a direita.", "* and / have equal strength: work left to right."),
            erros=[erro(45, "45 seria (10 + 20) / 2 × 3. A soma fica para o fim.", "45 would be (10 + 20) / 2 × 3. Addition comes last."), erro(13.333333, "Você fez 20 / (2 × 3). Com a mesma força, vai da esquerda para a direita.", "You did 20 / (2 × 3). With equal strength, go left to right.")],
            tol=0.01, quem="tamia", formula="=10+20/2*3"),
    ],
}

# ===================================================================================================
# MUNDO 04 · LOGIC
# ===================================================================================================
G_EST = tab([ITEM, P("Estoque", "Stock"), P("Mínimo", "Minimum"), P("Repor?", "Restock?")], [NOZ, 12, 20], [AVE, 30, 25], [BOL, 8, 15], [PIN, 15, 15], [CAS, 40, 10])
l_comparar = {
    "id": "comparar-verdadeiro-ou-falso", "mundo": "04", "tipo": "licao", "minutos": 4, "quem": "hazel",
    "titulo": P("Comparar: VERDADEIRO ou FALSO", "Comparing: TRUE or FALSE"),
    "seo": {"slug": "operadores-de-comparacao-excel", "titulo": P("Comparações no Excel: maior, menor, igual e diferente (grátis)", "Comparisons in Excel: greater, less, equal and not equal (free)"),
            "descricao": P("Aprenda os operadores de comparação (=, <>, >, <, >=, <=) e os valores VERDADEIRO e FALSO, base de toda decisão numa planilha. Aula grátis com exercícios.",
                           "Learn the comparison operators (=, <>, >, <, >=, <=) and the TRUE and FALSE values, the basis of every decision in a spreadsheet. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Uma comparação responde sim ou não. **=B2<C2** pergunta “o estoque é menor que o mínimo?” e mostra **VERDADEIRO** ou **FALSO**.",
                 "A comparison answers yes or no. **=B2<C2** asks “is the stock less than the minimum?” and shows **TRUE** or **FALSE**."),
               titulo=P("Sim ou não", "Yes or no"), formula="=B2<C2"),
        cartao(P("Os sinais: **=** igual, **<>** diferente, **>** maior, **<** menor, **>=** maior ou igual, **<=** menor ou igual. Atenção ao igual: 15 < 15 é FALSO, mas 15 <= 15 é VERDADEIRO.",
                 "The signs: **=** equal, **<>** not equal, **>** greater, **<** less, **>=** greater or equal, **<=** less or equal. Watch the equals: 15 < 15 is FALSE, but 15 <= 15 is TRUE."),
               titulo=P("Seis sinais", "Six signs"),
               termo=(P("Operador de comparação", "Comparison operator"), P("Sinal que compara dois valores (=, <>, >, <, >=, <=) e dá VERDADEIRO ou FALSO.", "A sign that compares two values (=, <>, >, <, >=, <=) and gives TRUE or FALSE."))),
        cartao(P("Texto também se compara: **=A2=\"Nozes\"** é VERDADEIRO se A2 tiver exatamente esse nome (maiúsculas e minúsculas não importam). Texto vai sempre entre aspas.",
                 "Text can be compared too: **=A2=\"Walnuts\"** is TRUE if A2 holds exactly that name (upper and lower case don't matter). Text always goes in quotes."), quem="hazel",
               titulo=P("Comparar textos", "Comparing text")),
    ],
    "exercicios": [
        esc(P("B2 tem **15** e C2 tem **15**. O que mostra **=B2<C2**?", "B2 holds **15** and C2 holds **15**. What does **=B2<C2** show?"), [
            op("FALSO", "FALSE", True, "15 não é menor que 15: são iguais.", "15 isn't less than 15: they're equal."),
            op("VERDADEIRO", "TRUE", False, "Seria VERDADEIRO com <=. Com < tem que ser estritamente menor.", "It would be TRUE with <=. With < it must be strictly less."),
            op("15", "15", False, "Comparação não devolve número: devolve VERDADEIRO ou FALSO.", "A comparison doesn't return a number: it returns TRUE or FALSE.")],
            [P("15 é menor que 15?", "Is 15 less than 15?"),
             P("< não aceita igual.", "< doesn't accept equal."),
             P("Exemplo resolvido: 15 < 15 → **FALSO**; 15 <= 15 → VERDADEIRO.", "Worked example: 15 < 15 → **FALSE**; 15 <= 15 → TRUE.")],
            P("Pense no caso do empate: ele muda tudo em < e <=.", "Think about the tie: it changes everything for < and <=.")),
        banc(P("Em **D2**, pergunte se o estoque (B2) está **abaixo** do mínimo (C2). Copie até **D6**.", "In **D2**, ask whether the stock (B2) is **below** the minimum (C2). Copy down to **D6**."),
             grade(G_EST, 4, 6, editaveis=["D2:D6"], solucao={"D2": "=B2<C2"}, preencher="D2:D6", variacoes=[{"B3": 5}], chips=["<", ">", "="],
                   erros=[{"formula": "=B2<=C2", "fb": P("Com <=, os pinhões (15 e mínimo 15) dariam VERDADEIRO. Abaixo do mínimo é só <.", "With <=, the pine nuts (15 with a minimum of 15) would be TRUE. Below the minimum is just <.")},
                          {"formula": "=B2>C2", "fb": P("Assim você perguntou se está acima do mínimo. Abaixo é <.", "That asks whether it's above the minimum. Below is <.")}]),
             [P("Abaixo = menor que.", "Below = less than."),
              P("Compare o estoque com o mínimo da mesma linha.", "Compare the stock with the minimum on the same row."),
              P("Exemplo resolvido: D2 = **=B2<C2**, copiada até D6.", "Worked example: D2 = **=B2<C2**, copied down to D6.")],
             P("A coluna D já responde quem precisa de reposição. Na próxima lição ela vai escrever isso em palavras.", "Column D already answers who needs restocking. In the next lesson it will say it in words."),
             previsao=prev(P("Para os pinhões (estoque 15, mínimo 15), o que vai aparecer?", "For the pine nuts (stock 15, minimum 15), what will show?"),
                           [P("VERDADEIRO", "TRUE"), P("FALSO", "FALSE")], 1, P("15 não é menor que 15.", "15 isn't less than 15."))),
        esc(P("O que significa **<>**?", "What does **<>** mean?"), [
            op("Diferente", "Not equal", True, "<> é “diferente de”: VERDADEIRO quando os valores não são iguais.", "<> means “not equal to”: TRUE when the values differ."),
            op("Maior ou menor, tanto faz", "Greater or less, either way", False, "Na prática dá no mesmo para números, mas o nome é “diferente”, e vale também para textos.", "In practice it's the same for numbers, but its name is “not equal”, and it also works for text."),
            op("Igual", "Equal", False, "Igual é só =.", "Equal is just =.")],
            [P("É o contrário de um dos sinais.", "It's the opposite of one of the signs."),
             P("=\"OK\" pergunta se é OK; <>\"OK\" pergunta…", "=\"OK\" asks if it is OK; <>\"OK\" asks…"),
             P("Exemplo resolvido: =A2<>\"OK\" é VERDADEIRO para tudo que não seja OK: **diferente**.", "Worked example: =A2<>\"OK\" is TRUE for anything that isn't OK: **not equal**.")],
            P("<> é o “diferente de” da planilha (≠).", "<> is the spreadsheet's “not equal to” (≠).")),
    ],
    "diario": P("Comparações (=, <>, >, <, >=, <=) dão VERDADEIRO ou FALSO. Cuidado com o empate: < não inclui o igual.", "Comparisons (=, <>, >, <, >=, <=) give TRUE or FALSE. Watch the tie: < doesn't include equal."),
}

l_se = {
    "id": "a-funcao-se", "mundo": "04", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("A função SE", "The IF function"),
    "seo": {"slug": "funcao-se-excel", "titulo": P("Função SE no Excel: como usar, com exemplos (aula grátis)", "IF function in Excel: how to use it, with examples (free lesson)"),
            "descricao": P("Aprenda a função SE (IF) do zero: teste, valor se verdadeiro e valor se falso, com texto entre aspas e exemplos de estoque. Exercícios grátis numa planilha.",
                           "Learn the IF function from zero: the test, the value if true and the value if false, with text in quotes and stock examples. Free exercises in a spreadsheet.")},
    "cartoes": [
        cartao(P("VERDADEIRO e FALSO são úteis, mas eu prefiro ler “Repor” ou “OK”. A função **SE** faz a planilha decidir: **=SE(teste; se verdadeiro; se falso)**.",
                 "TRUE and FALSE are useful, but I'd rather read “Restock” or “OK”. The **IF** function makes the spreadsheet decide: **=IF(test, if true, if false)**."), quem="hazel",
               titulo=P("A planilha decide", "The spreadsheet decides"),
               termo=(P("SE", "IF"), P("Função que testa uma condição e devolve um valor se for verdadeira e outro se for falsa.", "A function that tests a condition and returns one value if it's true and another if it's false."))),
        cartao(P("**=SE(B2<C2;\"Repor\";\"OK\")**: se o estoque for menor que o mínimo, escreve Repor; senão, OK. Texto vai **entre aspas**; número, não.",
                 "**=IF(B2<C2,\"Restock\",\"OK\")**: if the stock is below the minimum, write Restock; otherwise, OK. Text goes **in quotes**; numbers don't."),
               titulo=P("Três partes", "Three parts"), formula="=SE(B2<C2;\"Repor\";\"OK\")"),
        cartao(P("Eu esqueci as aspas e apareceu **#NOME?**. A planilha achou que Repor era o nome de uma função!", "I forgot the quotes and got **#NAME?**. The spreadsheet thought Restock was a function name!"), quem="tamia",
               titulo=P("As aspas", "The quotes")),
    ],
    "exercicios": [
        banc(P("Em **D2**, escreva **Repor** se o estoque (B2) estiver abaixo do mínimo (C2) e **OK** se não estiver. Copie até **D6**.", "In **D2**, write **Restock** if the stock (B2) is below the minimum (C2) and **OK** if it isn't. Copy down to **D6**."),
             grade(G_EST, 4, 6, editaveis=["D2:D6"], solucao={"D2": P("=SE(B2<C2;\"Repor\";\"OK\")", "=SE(B2<C2;\"Restock\";\"OK\")")}, preencher="D2:D6", variacoes=[{"B6": 2}], chips=["SE(", "\"", "<"],
                   erros=[{"formula": P("=SE(B2<C2;\"OK\";\"Repor\")", "=SE(B2<C2;\"OK\";\"Restock\")"), "fb": P("Trocou a ordem: a segunda parte é o que aparece quando o teste é VERDADEIRO (abaixo do mínimo → Repor).", "You swapped the order: the second part is what appears when the test is TRUE (below the minimum → Restock).")}]),
             [P("Teste: B2<C2.", "Test: B2<C2."),
              P("Se verdadeiro: \"Repor\". Se falso: \"OK\". Com aspas.", "If true: \"Restock\". If false: \"OK\". In quotes."),
              P("Exemplo resolvido: D2 = **=SE(B2<C2;\"Repor\";\"OK\")**, copiada até D6.", "Worked example: D2 = **=IF(B2<C2,\"Restock\",\"OK\")**, copied down to D6.")],
             P("Eu zerei as castanhas para testar, e a planilha avisou: Repor. Agora ela pensa sozinha.", "I set the chestnuts to almost zero to test, and the spreadsheet warned me: Restock. Now it thinks for itself.")),
        num(P("B2 tem **150**. Quanto mostra **=SE(B2>100;B2*10%;0)**?", "B2 holds **150**. What does **=IF(B2>100,B2*10%,0)** show?"), 15,
            [P("150 é maior que 100?", "Is 150 greater than 100?"),
             P("Se sim, a planilha calcula a segunda parte.", "If so, the spreadsheet works out the second part."),
             P("Exemplo resolvido: 150 > 100 é VERDADEIRO → 150 × 10% = **15**.", "Worked example: 150 > 100 is TRUE → 150 × 10% = **15**.")],
            P("As partes do SE podem ser contas, não só textos.", "The parts of IF can be calculations, not just text."),
            erros=[erro(0, "0 seria o resultado se o teste fosse FALSO. 150 > 100 é VERDADEIRO.", "0 would be the result if the test were FALSE. 150 > 100 is TRUE."), erro(1500, "10% é 0,1, não 10.", "10% is 0.1, not 10.")],
            formula="=SE(B2>100;B2*10%;0)"),
        esc(P("Qual destas fórmulas dá **o mesmo resultado** que =SE(B2<C2;\"Repor\";\"OK\")?", "Which of these gives **the same result** as =IF(B2<C2,\"Restock\",\"OK\")?"), [
            op("=SE(B2>=C2;\"OK\";\"Repor\")", "=IF(B2>=C2,\"OK\",\"Restock\")", True, "O teste ao contrário (>=) com as respostas trocadas: mesma decisão, inclusive no empate.", "The opposite test (>=) with the answers swapped: same decision, including the tie."),
            op("=SE(B2>C2;\"OK\";\"Repor\")", "=IF(B2>C2,\"OK\",\"Restock\")", False, "No empate (15 e 15), essa daria Repor, e a original dá OK.", "On a tie (15 and 15), this one gives Restock, while the original gives OK."),
            op("=SE(B2<C2;\"OK\";\"Repor\")", "=IF(B2<C2,\"OK\",\"Restock\")", False, "Mesmo teste com as respostas trocadas: o contrário.", "Same test with the answers swapped: the opposite.")],
            [P("O contrário de “menor que” é “maior ou igual”.", "The opposite of “less than” is “greater than or equal”."),
             P("Teste o empate: B2 = C2 = 15.", "Test the tie: B2 = C2 = 15."),
             P("Exemplo resolvido: com 15 e 15, a original dá OK; **=SE(B2>=C2;\"OK\";\"Repor\")** também dá OK.", "Worked example: with 15 and 15, the original gives OK; **=IF(B2>=C2,\"OK\",\"Restock\")** also gives OK.")],
            P("Teste sempre o empate: é onde > e >= se separam.", "Always test the tie: that's where > and >= part ways.")),
    ],
    "diario": P("=SE(teste; se verdadeiro; se falso). Texto entre aspas; sem aspas dá #NOME?. Teste o empate.", "=IF(test, if true, if false). Text in quotes; without them you get #NAME?. Test the tie."),
}

G_FRETE = tab([P("Pedido", "Order"), P("Valor", "Amount"), P("Cliente", "Customer"), P("Frete", "Shipping")], ["P1", 120, P("Novo", "New")], ["P2", 60, "VIP"], ["P3", 45, P("Novo", "New")], ["P4", 100, P("Antigo", "Regular")], ["P5", 99, "VIP"])
l_eou = {
    "id": "e-e-ou", "mundo": "04", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("E e OU: mais de uma condição", "AND and OR: more than one condition"),
    "seo": {"slug": "funcao-e-ou-excel", "titulo": P("Funções E e OU no Excel com SE: várias condições (grátis)", "AND and OR functions in Excel with IF: several conditions (free)"),
            "descricao": P("Combine condições com E (AND) e OU (OR) dentro da função SE: quando todas precisam valer e quando basta uma. Aula grátis com exercícios numa planilha.",
                           "Combine conditions with AND and OR inside the IF function: when they all must hold and when one is enough. Free lesson with exercises in a spreadsheet.")},
    "cartoes": [
        cartao(P("**E** só é VERDADEIRO se **todas** as condições forem verdadeiras. **=E(B2>0;B2<C2)**: tem estoque **e** está abaixo do mínimo.",
                 "**AND** is TRUE only if **all** conditions are true. **=AND(B2>0,B2<C2)**: there's stock **and** it's below the minimum."),
               titulo=P("E: todas", "AND: all of them"), formula="=E(B2>0;B2<C2)",
               termo=(P("E / OU", "AND / OR"), P("E: verdadeiro se todas as condições valem. OU: verdadeiro se pelo menos uma vale.", "AND: true if every condition holds. OR: true if at least one holds."))),
        cartao(P("**OU** é VERDADEIRO se **pelo menos uma** condição for verdadeira. Frete grátis se o pedido for de 100 ou mais **ou** se o cliente for VIP: **=OU(B2>=100;C2=\"VIP\")**.",
                 "**OR** is TRUE if **at least one** condition is true. Free shipping if the order is 100 or more **or** the customer is VIP: **=OR(B2>=100,C2=\"VIP\")**."),
               titulo=P("OU: pelo menos uma", "OR: at least one"), formula="=OU(B2>=100;C2=\"VIP\")"),
        cartao(P("Dentro do SE, E e OU viram o teste: **=SE(OU(B2>=100;C2=\"VIP\");\"Grátis\";\"Pago\")**. Leia de dentro para fora.",
                 "Inside IF, AND and OR become the test: **=IF(OR(B2>=100,C2=\"VIP\"),\"Free\",\"Paid\")**. Read it from the inside out."), quem="hazel",
               titulo=P("Dentro do SE", "Inside IF")),
    ],
    "exercicios": [
        esc(P("Pedido de **60**, cliente **VIP**. **=OU(B2>=100;C2=\"VIP\")** dá o quê?", "Order of **60**, **VIP** customer. What does **=OR(B2>=100,C2=\"VIP\")** give?"), [
            op("VERDADEIRO", "TRUE", True, "60 >= 100 é falso, mas ser VIP é verdadeiro. No OU, basta uma.", "60 >= 100 is false, but being VIP is true. With OR, one is enough."),
            op("FALSO", "FALSE", False, "Seria FALSO com E. No OU, uma condição verdadeira basta.", "It would be FALSE with AND. With OR, one true condition is enough.")],
            [P("Avalie cada condição separadamente.", "Evaluate each condition separately."),
             P("Quantas precisam ser verdadeiras no OU?", "How many must be true for OR?"),
             P("Exemplo resolvido: FALSO (60 < 100) OU VERDADEIRO (VIP) → **VERDADEIRO**.", "Worked example: FALSE (60 < 100) OR TRUE (VIP) → **TRUE**.")],
            P("OU: uma basta. E: todas precisam.", "OR: one is enough. AND: all are needed.")),
        banc(P("Em **D2**: **Grátis** se o valor for **100 ou mais** OU o cliente for **VIP**; senão, **Pago**. Copie até **D6**.", "In **D2**: **Free** if the amount is **100 or more** OR the customer is **VIP**; otherwise, **Paid**. Copy down to **D6**."),
             grade(G_FRETE, 4, 6, editaveis=["D2:D6"], solucao={"D2": P("=SE(OU(B2>=100;C2=\"VIP\");\"Grátis\";\"Pago\")", "=SE(OU(B2>=100;C2=\"VIP\");\"Free\";\"Paid\")")}, preencher="D2:D6",
                   variacoes=[{"B4": 300, "C3": P("Novo", "New")}], numerosOk=[100], chips=["SE(", "OU(", "E(", "\"", ">="],
                   erros=[{"formula": P("=SE(E(B2>=100;C2=\"VIP\");\"Grátis\";\"Pago\")", "=SE(E(B2>=100;C2=\"VIP\");\"Free\";\"Paid\")"), "fb": P("Com E, o cliente precisaria ser VIP **e** gastar 100. A regra é **ou**.", "With AND, the customer would have to be VIP **and** spend 100. The rule is **or**.")},
                          {"formula": P("=SE(OU(B2>100;C2=\"VIP\");\"Grátis\";\"Pago\")", "=SE(OU(B2>100;C2=\"VIP\");\"Free\";\"Paid\")"), "fb": P("O pedido de exatamente 100 também ganha frete grátis: use >=.", "An order of exactly 100 also gets free shipping: use >=.")}]),
             [P("O teste é um OU com duas condições.", "The test is an OR with two conditions."),
              P("VIP é texto: compare com C2=\"VIP\".", "VIP is text: compare with C2=\"VIP\"."),
              P("Exemplo resolvido: **=SE(OU(B2>=100;C2=\"VIP\");\"Grátis\";\"Pago\")**.", "Worked example: **=IF(OR(B2>=100,C2=\"VIP\"),\"Free\",\"Paid\")**.")],
             P("Três funções numa fórmula só, e você leu de dentro para fora.", "Three functions in one formula, and you read it from the inside out.")),
        esc(P("Quando **=E(B2>0;B2<C2)** dá VERDADEIRO?", "When does **=AND(B2>0,B2<C2)** give TRUE?"), [
            op("Quando há estoque e ele está abaixo do mínimo", "When there's stock and it's below the minimum", True, "As duas precisam valer: maior que zero e menor que o mínimo.", "Both must hold: more than zero and less than the minimum."),
            op("Quando o estoque é zero", "When the stock is zero", False, "Zero falha no B2>0, então o E dá FALSO.", "Zero fails B2>0, so AND gives FALSE."),
            op("Quando o estoque está acima do mínimo", "When the stock is above the minimum", False, "Acima do mínimo falha no B2<C2.", "Above the minimum fails B2<C2.")],
            [P("Leia cada condição em voz alta.", "Read each condition out loud."),
             P("No E, as duas precisam ser verdadeiras.", "With AND, both must be true."),
             P("Exemplo resolvido: B2 = 5 e C2 = 10 → 5 > 0 e 5 < 10 → **VERDADEIRO**: está acabando, mas ainda tem.", "Worked example: B2 = 5 and C2 = 10 → 5 > 0 and 5 < 10 → **TRUE**: it's running out, but there's still some.")],
            P("E estreita (todas), OU alarga (qualquer uma).", "AND narrows (all), OR widens (any).")),
    ],
    "diario": P("E(cond1; cond2): todas verdadeiras. OU(cond1; cond2): pelo menos uma. Dentro do SE, viram o teste.", "AND(cond1, cond2): all true. OR(cond1, cond2): at least one. Inside IF, they become the test."),
}

G_CAIXA = tab([ITEM, P("Valor", "Amount"), P("Caixas", "Boxes"), P("Por caixa", "Per box")], [NOZ, 60, 4], [AVE, 45, 0], [BOL, 30, 3], [PIN, 80, 0], [CAS, 50, 5])
l_erros = {
    "id": "erros-e-seerro", "mundo": "04", "tipo": "licao", "minutos": 6, "quem": "tamia",
    "titulo": P("Erros de fórmula e SEERRO", "Formula errors and IFERROR"),
    "seo": {"slug": "erros-excel-div0-nome-ref-seerro", "titulo": P("Erros do Excel: #DIV/0!, #NOME?, #REF!, #VALOR! e SEERRO (grátis)", "Excel errors: #DIV/0!, #NAME?, #REF!, #VALUE! and IFERROR (free)"),
            "descricao": P("Entenda o que significa cada erro de fórmula (#DIV/0!, #NOME?, #REF!, #VALOR!), como achar a causa e quando usar SEERRO (IFERROR). Aula grátis com exercícios.",
                           "Understand what each formula error means (#DIV/0!, #NAME?, #REF!, #VALUE!), how to find the cause and when to use IFERROR. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Apareceu um monte de símbolos estranhos na minha planilha! Será que eu quebrei tudo?", "A bunch of strange symbols showed up in my spreadsheet! Did I break everything?"), quem="tamia"),
        cartao(P("Calma: erro é a planilha **avisando** de um problema. **#DIV/0!**: divisão por zero ou por vazio. **#NOME?**: nome que ela não conhece (função errada ou texto sem aspas). **#REF!**: referência a uma célula que não existe. **#VALOR!**: conta com texto.",
                 "Relax: an error is the spreadsheet **warning** you about a problem. **#DIV/0!**: division by zero or by an empty cell. **#NAME?**: a name it doesn't know (wrong function or text without quotes). **#REF!**: a reference to a cell that doesn't exist. **#VALUE!**: maths with text."), quem="hazel",
               titulo=P("Cada erro, uma pista", "Each error, a clue"),
               termo=(P("Erro de fórmula", "Formula error"), P("Valor que começa com # e diz o tipo de problema: #DIV/0!, #NOME?, #REF!, #VALOR!.", "A value starting with # that tells you the kind of problem: #DIV/0!, #NAME?, #REF!, #VALUE!."))),
        cartao(P("Quando o erro é esperado (pedido sem caixas ainda), **SEERRO(valor; alternativa)** mostra a alternativa no lugar do erro: **=SEERRO(B2/C2;0)**. Mas não use para esconder erro de verdade: primeiro entenda a causa.",
                 "When the error is expected (an order with no boxes yet), **IFERROR(value, alternative)** shows the alternative instead of the error: **=IFERROR(B2/C2,0)**. But don't use it to hide real errors: understand the cause first."),
               titulo=P("SEERRO, com cuidado", "IFERROR, carefully"), formula="=SEERRO(B2/C2;0)"),
    ],
    "exercicios": [
        banc(P("Ligue cada erro à sua causa mais provável.", "Match each error to its most likely cause."),
             {"tipo": "classificar", "categorias": [{"id": "div", "texto": P("#DIV/0!", "#DIV/0!")}, {"id": "nome", "texto": P("#NOME?", "#NAME?")}, {"id": "ref", "texto": P("#REF!", "#REF!")}, {"id": "valor", "texto": P("#VALOR!", "#VALUE!")}],
              "itens": [
                  {"texto": P("=B2/C2 com C2 vazia", "=B2/C2 with C2 empty"), "certa": "div", "fb": P("Vazia vale zero: divisão por zero.", "Empty counts as zero: division by zero.")},
                  {"texto": P("=SOME(B2:B6), com o nome da função errado", "=SUMM(B2:B6), with the function name misspelled"), "certa": "nome", "fb": P("A planilha não conhece esse nome de função.", "The spreadsheet doesn't know that function name.")},
                  {"texto": P("=SE(B2<C2;Repor;OK), sem aspas", "=IF(B2<C2,Restock,OK), without quotes"), "certa": "nome", "fb": P("Sem aspas, Repor parece um nome desconhecido.", "Without quotes, Restock looks like an unknown name.")},
                  {"texto": P("=A1 copiada uma linha para cima", "=A1 copied one row up"), "certa": "ref", "fb": P("Acima da linha 1 não existe célula.", "There's no cell above row 1.")},
                  {"texto": P("=B2+1 com B2 = “doze”", "=B2+1 with B2 = “twelve”"), "certa": "valor", "fb": P("Somar texto com número dá #VALOR!.", "Adding text to a number gives #VALUE!.")}]},
             [P("#DIV/0! fala de divisão.", "#DIV/0! is about division."),
              P("#NOME? fala de nomes; #REF!, de referências; #VALOR!, de tipos.", "#NAME? is about names; #REF!, references; #VALUE!, types."),
              P("Exemplo resolvido: vazia no divisor → #DIV/0!; função errada ou sem aspas → #NOME?; célula fora da grade → #REF!; texto na conta → #VALOR!.", "Worked example: empty divisor → #DIV/0!; wrong function or no quotes → #NAME?; cell off the grid → #REF!; text in maths → #VALUE!.")],
             P("O nome do erro já diz onde procurar.", "The error's name already tells you where to look.")),
        banc(P("Valor por caixa: em **D2**, divida o valor (B2) pelas caixas (C2), mostrando **0** quando não houver caixas. Copie até **D6**.", "Value per box: in **D2**, divide the amount (B2) by the boxes (C2), showing **0** when there are no boxes. Copy down to **D6**."),
             grade(G_CAIXA, 4, 6, editaveis=["D2:D6"], solucao={"D2": "=SEERRO(B2/C2;0)"}, preencher="D2:D6", variacoes=[{"C3": 9}], exige={"funcao": "IFERROR"}, numerosOk=[0], chips=["SEERRO(", "/"],
                   erros=[{"celula": "D3", "valor": {"erro": "div0"}, "fb": P("D3 mostra #DIV/0!: as avelãs têm 0 caixas. Envolva a divisão com SEERRO(…;0).", "D3 shows #DIV/0!: the hazelnuts have 0 boxes. Wrap the division in IFERROR(…, 0).")}]),
             [P("A conta é B2/C2.", "The calculation is B2/C2."),
              P("SEERRO(conta; o que mostrar se der erro).", "IFERROR(calculation, what to show on error)."),
              P("Exemplo resolvido: D2 = **=SEERRO(B2/C2;0)**, copiada até D6.", "Worked example: D2 = **=IFERROR(B2/C2,0)**, copied down to D6.")],
             P("O erro era esperado (pedido sem caixas), então SEERRO faz sentido aqui.", "The error was expected (an order with no boxes), so IFERROR makes sense here."),
             previsao=prev(P("Sem SEERRO, o que aparece para as avelãs (45 e 0 caixas)?", "Without IFERROR, what shows for the hazelnuts (45 and 0 boxes)?"),
                           [P("0", "0"), P("45", "45"), P("#DIV/0!", "#DIV/0!")], 2, P("Dividir por zero dá #DIV/0!.", "Dividing by zero gives #DIV/0!."))),
        esc(P("A Tâmia pôs **SEERRO(…;0)** em todas as fórmulas “para nunca mais ver erro”. Qual o risco?", "Tâmia put **IFERROR(…, 0)** on every formula “so she never sees an error again”. What's the risk?"), [
            op("Erros de verdade (nome errado, referência quebrada) viram 0 e ninguém percebe", "Real errors (wrong name, broken reference) become 0 and nobody notices", True, "SEERRO esconde todo tipo de erro. Use só onde o erro é esperado.", "IFERROR hides every kind of error. Use it only where the error is expected."),
            op("Nenhum, a planilha fica mais bonita", "None, the spreadsheet looks nicer", False, "Bonita e errada: um #NOME? escondido vira um 0 que parece certo.", "Nice and wrong: a hidden #NAME? becomes a 0 that looks right."),
            op("A planilha fica mais lenta", "The spreadsheet gets slower", False, "O problema não é velocidade: é esconder erros.", "The problem isn't speed: it's hiding errors.")],
            [P("O que acontece com um #NOME? dentro do SEERRO?", "What happens to a #NAME? inside IFERROR?"),
             P("Um zero falso parece um resultado de verdade.", "A false zero looks like a real result."),
             P("Exemplo resolvido: =SEERRO(SOME(B2:B6);0) mostra 0, e a soma nunca aconteceu.", "Worked example: =IFERROR(SUMM(B2:B6),0) shows 0, and the sum never happened.")],
            P("Erro é informação. Esconda só o que você entende.", "An error is information. Hide only what you understand."), quem="tamia"),
    ],
    "diario": P("#DIV/0! divisão por zero; #NOME? nome desconhecido ou texto sem aspas; #REF! célula que não existe; #VALOR! conta com texto. SEERRO só para erro esperado.", "#DIV/0! division by zero; #NAME? unknown name or text without quotes; #REF! cell that doesn't exist; #VALUE! maths with text. IFERROR only for expected errors."),
}

G_ALERTA = tab([ITEM, P("Estoque", "Stock"), P("Mínimo", "Minimum"), P("Uso/dia", "Use/day"), P("Situação", "Status"), P("Dias", "Days")],
               [NOZ, 12, 20, 3], [AVE, 30, 25, 5], [BOL, 8, 15, 0], [PIN, 15, 15, 2], [CAS, 40, 10, 4], [GIR, 5, 10, 1])
d_logic = {
    "id": "desafio-alerta-de-estoque", "mundo": "04", "tipo": "desafio", "minutos": 8, "quem": "hazel",
    "titulo": P("Desafio: o alerta de estoque", "Challenge: the stock alert"),
    "exercicios": [
        banc(P("O alerta do armazém. Em **E2**: **Repor** se o estoque estiver abaixo do mínimo, senão **OK** (copie até E7). Em **F2**: quantos dias o estoque dura (estoque ÷ uso por dia), mostrando **0** quando o uso for zero (copie até F7).", "The warehouse alert. In **E2**: **Restock** if the stock is below the minimum, otherwise **OK** (copy down to E7). In **F2**: how many days the stock lasts (stock ÷ use per day), showing **0** when the use is zero (copy down to F7)."),
             grade(G_ALERTA, 6, 7, editaveis=["E2:E7", "F2:F7"], solucao={"E2": P("=SE(B2<C2;\"Repor\";\"OK\")", "=SE(B2<C2;\"Restock\";\"OK\")"), "F2": "=SEERRO(B2/D2;0)"},
                   preencher=["E2:E7", "F2:F7"], variacoes=[{"B3": 1, "D4": 2}], exige={"funcao": {k: "IFERROR" for k in ["F2", "F3", "F4", "F5", "F6", "F7"]}}, numerosOk=[0], chips=["SE(", "SEERRO(", "\"", "<", "/"]),
             [P("A situação é um SE comparando estoque e mínimo.", "The status is an IF comparing stock and minimum."),
              P("Os dias são uma divisão protegida por SEERRO, porque as bolotas têm uso zero.", "The days are a division protected by IFERROR, because the acorns have zero use."),
              P("Exemplo resolvido: E2 = **=SE(B2<C2;\"Repor\";\"OK\")** até E7; F2 = **=SEERRO(B2/D2;0)** até F7.", "Worked example: E2 = **=IF(B2<C2,\"Restock\",\"OK\")** down to E7; F2 = **=IFERROR(B2/D2,0)** down to F7.")],
             P("O armazém agora avisa sozinho o que comprar e quanto tempo cada item dura. A Hazel está orgulhosa!", "The warehouse now tells you by itself what to buy and how long each item lasts. Hazel is proud!")),
        banc(P("A Tâmia diz que o pedido P3 deveria ter frete grátis, mas a planilha diz Pago. Selecione a célula com a fórmula errada.", "Tâmia says order P3 should get free shipping, but the spreadsheet says Paid. Select the cell with the wrong formula."),
             grade({**tab([P("Pedido", "Order"), P("Valor", "Amount"), P("Cliente", "Customer"), P("Frete", "Shipping")], ["P1", 120, P("Novo", "New")], ["P2", 60, "VIP"], ["P3", 70, "VIP"], ["P4", 40, P("Novo", "New")]),
                    "D2": P("=SE(OU(B2>=100;C2=\"VIP\");\"Grátis\";\"Pago\")", "=SE(OU(B2>=100;C2=\"VIP\");\"Free\";\"Paid\")"),
                    "D3": P("=SE(OU(B3>=100;C3=\"VIP\");\"Grátis\";\"Pago\")", "=SE(OU(B3>=100;C3=\"VIP\");\"Free\";\"Paid\")"),
                    "D4": P("=SE(E(B4>=100;C4=\"VIP\");\"Grátis\";\"Pago\")", "=SE(E(B4>=100;C4=\"VIP\");\"Free\";\"Paid\")"),
                    "D5": P("=SE(OU(B5>=100;C5=\"VIP\");\"Grátis\";\"Pago\")", "=SE(OU(B5>=100;C5=\"VIP\");\"Free\";\"Paid\")")}, 4, 5, modo="apontar", resposta="D4", inicio="D2",
                   fbCerto=P("D4 usa E em vez de OU: exige VIP **e** 100 ou mais. A regra é um ou outro.", "D4 uses AND instead of OR: it requires VIP **and** 100 or more. The rule is one or the other.")),
             [P("O pedido P3 está em qual linha?", "Which row is order P3 on?"),
              P("Compare a fórmula dele com as vizinhas (Mostrar fórmulas ajuda).", "Compare its formula with its neighbours (Show formulas helps)."),
              P("Exemplo resolvido: P3 está na linha 4; **D4** tem E(…) onde as outras têm OU(…).", "Worked example: P3 is on row 4; **D4** has AND(…) where the others have OR(…).")],
             P("Uma fórmula diferente das vizinhas é o primeiro lugar para procurar um erro.", "A formula that differs from its neighbours is the first place to look for an error."), quem="tamia"),
    ],
}

# ===================================================================================================
# MUNDOS: os 14 da ementa; 01 a 04 jogáveis, 05 a 14 aparecem travados com as aulas previstas
# ===================================================================================================
CORES = {"01": "#3E7D5A", "02": "#C98B2B", "03": "#3F6E8C", "04": "#A0523D"}
TEMAS = {
    "01": (P("Células", "Cells"), P("O caderno de estoque da Hazel virou uma bagunça de rabiscos. Antes de qualquer conta, você aprende a ler a grade, os tipos de dado e a escrever a primeira fórmula, do jeito que se atualiza sozinha.",
                                    "Hazel's stock notebook turned into a mess of scribbles. Before any maths, you learn to read the grid, the data types and to write your first formula, the kind that updates itself.")),
    "02": (P("Referências", "References"), P("Copiar uma fórmula para cem produtos leva um segundo, ou quebra tudo. Aqui você descobre o que anda e o que fica quando a fórmula é copiada, e o poder do cifrão.",
                                             "Copying a formula to a hundred products takes a second, or breaks everything. Here you discover what moves and what stays when a formula is copied, and the power of the dollar sign.")),
    "03": (P("Contas", "Maths"), P("Fim do mês, e a Hazel precisa saber quanto gastou, a média, o maior gasto e a fatia de cada coisa. Ordem das contas, SOMA, MÉDIA e porcentagem.",
                                   "End of the month, and Hazel needs to know how much she spent, the average, the biggest expense and each item's share. Order of operations, SUM, AVERAGE and percentages.")),
    "04": (P("Lógica", "Logic"), P("Uma planilha que pensa: compara, decide e avisa o que repor. E quando aparece um erro, você sabe ler a pista que ele deixa.",
                                   "A spreadsheet that thinks: it compares, decides and tells you what to restock. And when an error appears, you know how to read the clue it leaves.")),
}
LICOES = {
    "01": [l_grade, l_tipos, l_formula, l_aponte], "02": [l_copiar, l_cifrao, l_mistas, l_intervalos],
    "03": [l_ordem, l_soma, l_minmax, l_pct], "04": [l_comparar, l_se, l_eou, l_erros],
}
DESAFIOS = {"01": d_cells, "02": d_refs, "03": d_math, "04": d_logic}


def mundos():
    out = []
    for ato in ATOS:
        for no, nome, comp, missao, aulas in ato["mundos"]:
            m = {"numero": no, "nome": nome, "competencia": P(*comp), "missao": P(*missao)}
            if no in LICOES:
                titulo, abertura = TEMAS[no]
                m.update({"jogavel": True, "titulo": titulo, "abertura": abertura, "cor": CORES[no],
                          "licoes": [x["id"] for x in LICOES[no]], "desafio": DESAFIOS[no]["id"]})
            else:
                m.update({"jogavel": False, "aulas": [P(*a) for a in aulas]})
            out.append(m)
    return out


TODAS = [x for no in LICOES for x in LICOES[no] + [DESAFIOS[no]]]


def conferir_conteudo():
    """Checagens que o CI faz: ids únicos, toda opção certa existe, pistas em 3 degraus, planilhas coerentes.
    Os valores das planilhas são conferidos no Node (testes/conteudo.test.mjs), com o motor de fórmulas do jogo."""
    ids = set()
    for u in TODAS:
        assert u["id"] not in ids, u["id"]
        ids.add(u["id"])
        assert u["exercicios"], u["id"]
        for k, ex in enumerate(u["exercicios"]):
            ex["id"] = f"{u['id']}.{k + 1}"
            assert len(ex["pistas"]) == 3, ex["id"]
            if ex["tipo"] == "escolha":
                assert sum(o["ok"] for o in ex["opcoes"]) == 1, ex["id"]
                assert all(o.get("fb") for o in ex["opcoes"]), ex["id"]
            b = ex.get("bancada")
            if ex["tipo"] == "bancada" and b["tipo"] == "planilha":
                if b["modo"] == "editar":
                    assert b.get("solucao"), ex["id"]
                if b["modo"] == "apontar":
                    assert b.get("resposta"), ex["id"]
            if ex.get("previsao"):
                assert 0 <= ex["previsao"]["certa"] < len(ex["previsao"]["opcoes"])
        if u["tipo"] == "licao":
            assert any(e["tipo"] in ("escolha", "numero") for e in u["exercicios"][:3]), f"{u['id']}: o diagnóstico precisa de uma pergunta de escolha ou número"
    return ids


def arquivos():
    conferir_conteudo()
    out = {DEST / "mundos.json": {"versao": 1, "mundos": mundos()}}
    for u in TODAS:
        out[DEST / "licoes" / f"{u['id']}.json"] = u
    return {p: json.dumps(d, ensure_ascii=False, indent=1) + "\n" for p, d in out.items()}


def main():
    conferir = "--conferir" in sys.argv
    ruins = []
    arqs = arquivos()
    for p, txt in arqs.items():
        if conferir:
            if not p.exists() or p.read_text(encoding="utf-8") != txt:
                ruins.append(str(p.relative_to(RAIZ)))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")
    pasta = DEST / "licoes"
    if pasta.exists():
        for p in pasta.glob("*.json"):
            if p not in arqs:
                ruins.append(f"{p.relative_to(RAIZ)} (sobrando)")
                if not conferir:
                    p.unlink()
    esquema = (RAIZ / "supabase" / "esquema.sql").read_text(encoding="utf-8")
    if f"'licoes', 'concluida', {len(TODAS)})" not in esquema:
        ruins.append(f"supabase/esquema.sql (o mínimo do certificado deve ser {len(TODAS)}, o número de lições + desafios)")
    if conferir:
        if ruins:
            print("Conteúdo desatualizado (rode python3 ferramentas/gerar_conteudo.py):", *ruins, sep="\n  ")
            sys.exit(1)
        print("conteúdo do jogo em dia")
    else:
        print(f"{len(TODAS)} lições e desafios gravados em conteudo/")
        if ruins:
            print("Atenção:", *ruins, sep="\n  ")


if __name__ == "__main__":
    main()

"""Mundo 07 · Lookup: PROCX, PROCV e por que ele quebra, #N/D, ÍNDICE e CORRESP. O desafio é a missão demonstrativa do GDD."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, grade, ver, tab, NOZ, AVE, PIN

COR = "#8C5A2B"
TEMA = (P("Busca", "Lookup"),
        P("As vendas chegam só com o código do produto, e o preço mora no cadastro. Você aprende a buscar a informação certa em outra tabela, a desconfiar de quando a busca não acha nada e a conciliar as duas listas.",
          "Sales arrive with just the product code, and the price lives in the register. You learn to fetch the right information from another table, to be suspicious when the lookup finds nothing and to reconcile the two lists."))

COD, PROD, CAT, PRECO, QTD, REC = P("Código", "Code"), P("Produto", "Product"), P("Categoria", "Category"), P("Preço", "Price"), P("Qtd", "Qty"), P("Receita", "Revenue")
SEM, FRU, RAI = P("Sementes", "Seeds"), P("Frutas", "Fruit"), P("Raízes", "Roots")
AMO, CEN = P("Amoras", "Blackberries"), P("Cenouras", "Carrots")
CADASTRO = tab([COD, PROD, CAT, PRECO], ["N01", NOZ, SEM, 3], ["A02", AVE, SEM, 2], ["M03", AMO, FRU, 4], ["C04", CEN, RAI, 1], ["P05", PIN, SEM, 5])  # A1:D6
FMT = {"D": "moeda"}


def vendas(*linhas, col="F"):
    """Tabela de vendas começando na coluna F: Código, Qtd, Preço, Receita."""
    k = ord(col) - 65
    out = {}
    for i, linha in enumerate([[COD, QTD, PRECO, REC], *linhas]):
        for j, v in enumerate(linha):
            if v is not None:
                out[f"{chr(65 + k + j)}{i + 1}"] = v
    return out


G_BUSCA = {**CADASTRO, **vendas(["A02", 10], ["N01", 4], ["C04", 20], ["P05", 6])}

# ---------------------------------------------------------------------------------------------------
l_procx = {
    "id": "procx", "mundo": "07", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("PROCX: buscar pelo código", "XLOOKUP: looking up by code"),
    "seo": {"slug": "procx-excel", "titulo": P("PROCX no Excel: como buscar um valor em outra tabela (aula grátis)", "XLOOKUP in Excel: how to fetch a value from another table (free lesson)"),
            "descricao": P("Aprenda a usar o PROCX para trazer o preço de um produto pelo código, do cadastro para a tabela de vendas. Aula grátis com exercícios numa planilha de verdade.",
                           "Learn to use XLOOKUP to bring a product's price by its code, from the register into the sales table. Free lesson with exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("À esquerda, o **cadastro**: cada código com o seu produto, categoria e preço. À direita, as **vendas**: só o código e a quantidade. Para saber a receita, preciso do preço de cada código. Copiar à mão é como errar em silêncio.",
                 "On the left, the **register**: each code with its product, category and price. On the right, the **sales**: just the code and the quantity. To know the revenue, I need each code's price. Copying by hand is a way of making mistakes silently."), quem="hazel",
               bancada=ver(G_BUSCA, 9, 6, formatos={**FMT, "H": "moeda", "I": "moeda"}, destaque=["F2", "A3", "D3"])),
        cartao(P("**PROCX(o que procuro; onde procuro; o que devolvo)**. **=PROCX(F2;A2:A6;D2:D6)** procura o código de F2 na coluna de códigos e devolve o preço da mesma linha. A02 está na 3ª linha do cadastro, então volta o preço da 3ª linha: 2.",
                 "**XLOOKUP(what I look for, where I look, what I return)**. **=XLOOKUP(F2,A2:A6,D2:D6)** looks for F2's code in the code column and returns the price from the same row. A02 is on the register's 3rd row, so it returns the 3rd row's price: 2."),
               titulo=P("Procure aqui, devolva dali", "Look here, return from there"), formula="=PROCX(F2;A2:A6;D2:D6)",
               termo=(P("Chave", "Key"), P("O valor que identifica uma linha sem confusão, como o código do produto. As duas tabelas se ligam pela chave.", "The value that identifies a row unambiguously, like the product code. The two tables are linked by the key."))),
        cartao(P("Para copiar para as outras vendas, os intervalos do cadastro não podem andar: **=PROCX(F2;$A$2:$A$6;$D$2:$D$6)**. Só o F2 anda, para cada venda procurar o seu próprio código.",
                 "To copy it to the other sales, the register's ranges must not move: **=XLOOKUP(F2,$A$2:$A$6,$D$2:$D$6)**. Only F2 moves, so each sale looks up its own code."), quem="hazel",
               titulo=P("O cadastro fica preso", "The register stays locked")),
    ],
    "exercicios": [
        esc(P("Em **=PROCX(F2;A2:A6;C2:C6)**, o que a fórmula devolve para o código **M03**?", "In **=XLOOKUP(F2,A2:A6,C2:C6)**, what does the formula return for code **M03**?"), [
            op("Frutas", "Fruit", True, "Isso: C é a coluna de categorias, e M03 (Amoras) é Fruta.", "Right: C is the category column, and M03 (Blackberries) is Fruit."),
            op("Amoras", "Blackberries", False, "Amoras está na coluna B. A fórmula devolve da coluna C.", "Blackberries is in column B. The formula returns from column C."),
            op("4", "4", False, "O preço está em D. A fórmula pediu C.", "The price is in D. The formula asked for C."),
            op("M03", "M03", False, "M03 é o que se procura; o resultado vem da outra coluna.", "M03 is what's looked for; the result comes from the other column.")],
            [P("O terceiro argumento diz de que coluna vem a resposta.", "The third argument says which column the answer comes from."),
             P("Coluna C = Categoria.", "Column C = Category."),
             P("Exemplo resolvido: M03 está na linha 4; C4 = **Frutas**.", "Worked example: M03 is on row 4; C4 = **Fruit**.")],
            P("Mudar o terceiro argumento muda a informação trazida, sem mexer na busca.", "Changing the third argument changes the information fetched, without touching the lookup."), bancada=ver(CADASTRO, 4, 6, formatos=FMT)),
        banc(P("Em **H2**, o preço do código de **F2**, buscado no cadastro, e copie até **H5**. Depois, em **I2**, a receita (quantidade × preço), copiada até **I5**.", "In **H2**, the price for **F2**'s code, looked up in the register, and copy down to **H5**. Then, in **I2**, the revenue (quantity × price), copied down to **I5**."),
             grade(G_BUSCA, 9, 6, editaveis=["H2:H5", "I2:I5"], solucao={"H2": "=PROCX(F2;$A$2:$A$6;$D$2:$D$6)", "I2": "=G2*H2"}, preencher=["H2:H5", "I2:I5"],
                   variacoes=[{"D2": 9}, {"F3": "M03"}], formatos={**FMT, "H": "moeda", "I": "moeda"}, chips=["PROCX(", "$"],
                   erros=[{"formula": "=PROCX(F2;A2:A6;D2:D6)", "fb": P("A primeira linha acerta, mas copiada o cadastro desce e o último código cai fora da busca. Prenda $A$2:$A$6 e $D$2:$D$6.", "The first row is right, but when copied the register moves down and the last code falls out of the search. Lock $A$2:$A$6 and $D$2:$D$6.")}]),
             [P("O que procuro: F2. Onde: os códigos do cadastro. O que devolvo: os preços.", "What I look for: F2. Where: the register's codes. What I return: the prices."),
              P("O cadastro é o mesmo para todas as vendas: prenda com $.", "The register is the same for every sale: lock it with $."),
              P("Exemplo resolvido: H2 = **=PROCX(F2;$A$2:$A$6;$D$2:$D$6)** e I2 = **=G2*H2**, as duas copiadas até a linha 5.", "Worked example: H2 = **=XLOOKUP(F2,$A$2:$A$6,$D$2:$D$6)** and I2 = **=G2*H2**, both copied down to row 5.")],
             P("Mudei o preço das nozes no cadastro e um código de venda: tudo acompanhou. O preço mora num lugar só.", "I changed the walnut price in the register and a sale's code: everything kept up. The price lives in one place only."),
             previsao=prev(P("Se o preço das nozes mudar no cadastro (D2), o que acontece com a venda **N01**?", "If the walnut price changes in the register (D2), what happens to sale **N01**?"),
                           [P("Nada, porque o preço já foi copiado para a venda", "Nothing, because the price was already copied to the sale"), P("O preço e a receita mudam sozinhos", "The price and revenue change by themselves")], 1,
                           P("PROCX busca de novo a cada mudança: o preço não foi copiado, está ligado.", "XLOOKUP looks up again on every change: the price wasn't copied, it's linked."))),
        esc(P("Por que buscar pelo **código** (N01) e não pelo **nome** (Nozes)?", "Why look up by **code** (N01) and not by **name** (Walnuts)?"), [
            op("Porque o código é único e escrito sempre igual; nomes variam (\"Noz\", \"nozes \", \"Nozes\")", "Because the code is unique and always written the same; names vary (\"Walnut\", \"walnuts \", \"Walnuts\")", True, "Isso: a chave precisa identificar uma linha só e não ter variações de digitação.", "Right: the key must identify a single row and have no typing variations."),
            op("Porque PROCX não aceita texto com letras minúsculas, espaços ou acentos no valor procurado", "Because XLOOKUP doesn't accept text with lowercase letters, spaces or accents as the lookup value", False, "Aceita: os códigos também são texto.", "It does: the codes are text too."),
            op("Porque é mais curto", "Because it's shorter", False, "O tamanho não importa; importa ser único e estável.", "Length doesn't matter; being unique and stable does.")],
            [P("O que acontece se duas linhas tiverem o mesmo nome?", "What happens if two rows have the same name?"),
             P("E se alguém digitar o nome com um espaço a mais?", "And if someone types the name with an extra space?"),
             P("Exemplo resolvido: \"Nozes \" (com espaço) não acha \"Nozes\"; N01 não tem esse problema. **Código é chave.**", "Worked example: \"Walnuts \" (with a space) doesn't find \"Walnuts\"; N01 doesn't have that problem. **Code is the key.**")],
            P("Boa chave: única, estável, sem variação de escrita.", "A good key: unique, stable, with no spelling variations.")),
    ],
    "diario": P("PROCX(o que procuro; onde procuro; o que devolvo). Prenda o cadastro com $ ao copiar. Busque pela chave (código), não pelo nome.", "XLOOKUP(what I look for, where I look, what I return). Lock the register with $ when copying. Look up by the key (code), not the name."),
}

# ---------------------------------------------------------------------------------------------------
G_PROCV = {**CADASTRO, **vendas(["A02", 10], ["N01", 4], ["P05", 6], ["M03", 3])}
l_procv = {
    "id": "procv-e-por-que-quebra", "mundo": "07", "tipo": "licao", "minutos": 7, "quem": "tamia",
    "titulo": P("PROCV e por que ele quebra", "VLOOKUP and why it breaks"),
    "seo": {"slug": "procv-excel-falso", "titulo": P("PROCV no Excel: como usar e por que ele traz o valor errado (aula grátis)", "VLOOKUP in Excel: how to use it and why it returns the wrong value (free lesson)"),
            "descricao": P("Entenda o PROCV, o número da coluna, o FALSO no último argumento e as armadilhas que trazem o valor errado sem avisar. Aula grátis do Excel com exercícios.",
                           "Understand VLOOKUP, the column number, the FALSE in the last argument and the traps that return the wrong value without warning. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("Eu aprendi com PROCV, que existe em toda versão de planilha: **=PROCV(F2;A2:D6;4;FALSO)**. Procura F2 na **primeira coluna** da tabela A:D e devolve a **4ª coluna** dela, o preço.",
                 "I learned with VLOOKUP, which exists in every spreadsheet version: **=VLOOKUP(F2,A2:D6,4,FALSE)**. It looks for F2 in the table's **first column** A:D and returns its **4th column**, the price."), quem="tamia",
               formula="=PROCV(F2;A2:D6;4;FALSO)"),
        cartao(P("Primeira armadilha: sem o **FALSO** no fim, o PROCV faz busca **aproximada**. Ele supõe que a primeira coluna está em ordem e para no maior valor menor ou igual. Com códigos fora de ordem, ele devolve o preço de outro produto, ou #N/D, **sem avisar que errou**.",
                 "First trap: without the **FALSE** at the end, VLOOKUP does an **approximate** match. It assumes the first column is sorted and stops at the largest value less than or equal. With codes out of order, it returns another product's price, or #N/A, **without warning you it got it wrong**."),
               titulo=P("O FALSO que salva", "The FALSE that saves you"),
               termo=(P("Correspondência exata", "Exact match"), P("Só aceita o valor idêntico ao procurado. No PROCV, é o FALSO (ou 0) no último argumento; no PROCX, é o padrão.", "Accepts only a value identical to the one sought. In VLOOKUP it's FALSE (or 0) in the last argument; in XLOOKUP it's the default."))),
        cartao(P("Segunda armadilha: o **4** está digitado. Se alguém inserir uma coluna \"Fornecedor\" no meio do cadastro, o preço vira a 5ª coluna e o PROCV passa a trazer a categoria. O PROCX aponta para a coluna do preço em si, então não quebra. E o PROCV só busca para a direita.",
                 "Second trap: the **4** is typed in. If someone inserts a \"Supplier\" column in the middle of the register, the price becomes the 5th column and VLOOKUP starts returning the category. XLOOKUP points at the price column itself, so it doesn't break. And VLOOKUP only looks to the right."), quem="hazel",
               titulo=P("O número da coluna é frágil", "The column number is fragile")),
    ],
    "exercicios": [
        esc(P("A Tâmia escreveu **=PROCV(F2;$A$2:$D$6;4)**, sem o último argumento. O que pode acontecer?", "Tâmia wrote **=VLOOKUP(F2,$A$2:$D$6,4)**, without the last argument. What can happen?"), [
            op("Trazer o preço de outro produto, ou #N/D, porque a busca vira aproximada e os códigos não estão em ordem", "Return another product's price, or #N/A, because the match becomes approximate and the codes aren't sorted", True, "Isso: o padrão do PROCV é aproximado. Com a primeira coluna fora de ordem, o resultado não é confiável.", "Right: VLOOKUP's default is approximate. With the first column unsorted, the result isn't reliable."),
            op("Nada: sem o último argumento a busca já é exata, e só aparece #N/D quando o código não existe na tabela", "Nothing: without the last argument the match is exact, and #N/A only shows when the code isn't in the table", False, "É o contrário: sem ele, o PROCV supõe busca aproximada.", "It's the opposite: without it, VLOOKUP assumes an approximate match."),
            op("Dá erro de sintaxe", "It gives a syntax error", False, "A fórmula é válida, e é por isso que o erro passa despercebido.", "The formula is valid, which is exactly why the mistake goes unnoticed.")],
            [P("Qual é o padrão do 4º argumento do PROCV?", "What is the default of VLOOKUP's 4th argument?"),
             P("Busca aproximada supõe a primeira coluna em ordem crescente.", "Approximate match assumes the first column is in ascending order."),
             P("Exemplo resolvido: N01, A02, M03, C04, P05 não estão em ordem, então a busca aproximada **pode errar** sem avisar.", "Worked example: N01, A02, M03, C04, P05 aren't sorted, so the approximate match **can be wrong** without warning.")],
            P("PROCV para códigos: sempre com FALSO no fim.", "VLOOKUP for codes: always with FALSE at the end.")),
        banc(P("Conserte os preços em **H2:H5**: escreva em **H2** um PROCV com correspondência exata, prendendo o cadastro, e copie até **H5**.", "Fix the prices in **H2:H5**: in **H2**, write a VLOOKUP with exact match, locking the register, and copy down to **H5**."),
             grade({**G_PROCV, "H2": "=PROCV(F2;$A$2:$D$6;4)", "H3": "=PROCV(F3;$A$2:$D$6;4)", "H4": "=PROCV(F4;$A$2:$D$6;4)", "H5": "=PROCV(F5;$A$2:$D$6;4)"}, 9, 6,
                   editaveis=["H2:H5"], solucao={"H2": "=PROCV(F2;$A$2:$D$6;4;FALSO)"}, preencher="H2:H5", variacoes=[{"D4": 8}], formatos={**FMT, "H": "moeda"}, chips=["PROCV(", "FALSO", "$"], exige={"funcao": "VLOOKUP"},
                   erros=[{"formula": "=PROCV(F2;$A$2:$D$6;4)", "fb": P("Ainda sem o último argumento: a busca continua aproximada. Acrescente ;FALSO.", "Still no last argument: the match is still approximate. Add ,FALSE.")},
                          {"formula": "=PROCV(F2;$A$2:$D$6;3;FALSO)", "fb": P("A coluna 3 é a categoria. O preço é a 4ª coluna da tabela A:D.", "Column 3 is the category. The price is the 4th column of the table A:D.")}]),
             [P("PROCV(o que procuro; tabela; nº da coluna; FALSO).", "VLOOKUP(what I look for, table, column no., FALSE)."),
              P("A tabela é $A$2:$D$6 e o preço é a 4ª coluna dela.", "The table is $A$2:$D$6 and the price is its 4th column."),
              P("Exemplo resolvido: H2 = **=PROCV(F2;$A$2:$D$6;4;FALSO)**, copiada até H5.", "Worked example: H2 = **=VLOOKUP(F2,$A$2:$D$6,4,FALSE)**, copied down to H5.")],
             P("Repare como estava antes: algumas linhas pareciam certas por sorte. É o erro mais perigoso, o que parece certo.", "Look at how it was before: some rows looked right by luck. That's the most dangerous kind of error, the one that looks right."),
             previsao=prev(P("Antes de consertar: a fórmula sem FALSO acertou o preço do **A02**?", "Before fixing: did the formula without FALSE get **A02**'s price right?"),
                           [P("Sim", "Yes"), P("Não", "No")], 1,
                           P("A busca aproximada parou antes de chegar ao A02 e devolveu #N/D. Em outra ordem, poderia ter trazido o preço errado.", "The approximate match stopped before reaching A02 and returned #N/A. In another order, it could have brought the wrong price."))),
        num(P("No cadastro com as colunas **Código | Fornecedor | Produto | Categoria | Preço**, qual número de coluna o PROCV precisa para trazer o **preço**?", "In a register with the columns **Code | Supplier | Product | Category | Price**, what column number does VLOOKUP need to return the **price**?"), 5,
            [P("Conte as colunas a partir da primeira da tabela.", "Count the columns from the table's first one."),
             P("Código é a 1, Fornecedor a 2…", "Code is 1, Supplier is 2…"),
             P("Exemplo resolvido: Código 1, Fornecedor 2, Produto 3, Categoria 4, **Preço 5**.", "Worked example: Code 1, Supplier 2, Product 3, Category 4, **Price 5**.")],
            P("Inserir uma coluna muda esse número, e o PROCV antigo passa a trazer a categoria. O PROCX não tem esse problema.", "Inserting a column changes this number, and the old VLOOKUP starts returning the category. XLOOKUP doesn't have this problem."),
            erros=[erro(4, "4 era antes da coluna Fornecedor entrar. Agora o preço andou uma casa.", "4 was before the Supplier column came in. Now the price has moved one place.")]),
    ],
    "diario": P("PROCV(procuro; tabela; nº coluna; FALSO). Sem FALSO a busca é aproximada e erra calada. O nº da coluna quebra quando se insere coluna. Prefira PROCX quando existir.", "VLOOKUP(look for, table, col no., FALSE). Without FALSE the match is approximate and fails silently. The col no. breaks when a column is inserted. Prefer XLOOKUP when available."),
}

# ---------------------------------------------------------------------------------------------------
G_ND = {**CADASTRO, **vendas(["A02", 10], ["X99", 3], ["N01", 4], ["Z12", 2], ["M03", 5])}
l_nd = {
    "id": "quando-nao-encontra", "mundo": "07", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Quando não encontra: #N/D", "When nothing is found: #N/A"),
    "seo": {"slug": "erro-nd-procx-excel", "titulo": P("Erro #N/D no PROCX e no PROCV: o que significa e como tratar (aula grátis)", "#N/A error in XLOOKUP and VLOOKUP: what it means and how to handle it (free lesson)"),
            "descricao": P("Entenda o erro #N/D, encontre códigos que faltam no cadastro e trate a busca sem esconder problemas, com PROCX e o argumento se não encontrado.",
                           "Understand the #N/A error, find codes missing from the register and handle the lookup without hiding problems, with XLOOKUP's if-not-found argument.")},
    "cartoes": [
        cartao(P("Duas vendas vieram com códigos que **não existem** no cadastro: X99 e Z12. O PROCX procura, não acha e mostra **#N/D** (não disponível). Não é defeito da fórmula: é uma pista de que os dados não batem.",
                 "Two sales came with codes that **don't exist** in the register: X99 and Z12. XLOOKUP searches, finds nothing and shows **#N/A** (not available). It's not a fault in the formula: it's a clue that the data doesn't match."), quem="hazel",
               bancada=ver({**G_ND, **{f"H{i}": f"=PROCX(F{i};$A$2:$A$6;$D$2:$D$6)" for i in range(2, 7)}}, 9, 6, formatos={**FMT, "H": "moeda"}, destaque=["H3", "H5"])),
        cartao(P("A Tâmia quis sumir com o erro: **=SEERRO(PROCX(…);0)**. A receita das vendas X99 e Z12 virou zero e ninguém percebeu que faltava cadastro. Esconder o erro trocou um aviso por um número errado.",
                 "Tâmia wanted the error gone: **=IFERROR(XLOOKUP(…),0)**. The revenue for X99 and Z12 became zero and nobody noticed the register was missing them. Hiding the error swapped a warning for a wrong number."), quem="tamia",
               titulo=P("Zero não é \"não sei\"", "Zero isn't \"I don't know\"")),
        cartao(P("O PROCX tem um 4º argumento só para isso: **se não encontrado**. **=PROCX(F2;$A$2:$A$6;$D$2:$D$6;\"Sem cadastro\")** deixa o problema visível, com uma palavra clara. E para listar os ausentes: **=CONT.SE($A$2:$A$6;F2)=0** dá VERDADEIRO para quem falta.",
                 "XLOOKUP has a 4th argument just for this: **if not found**. **=XLOOKUP(F2,$A$2:$A$6,$D$2:$D$6,\"Not registered\")** keeps the problem visible, with a clear word. And to list the missing ones: **=COUNTIF($A$2:$A$6,F2)=0** gives TRUE for those missing."),
               titulo=P("Avisar com clareza", "Warn clearly"), formula="=PROCX(F2;$A$2:$A$6;$D$2:$D$6;\"Sem cadastro\")"),
    ],
    "exercicios": [
        esc(P("O PROCX mostra **#N/D** para a venda do código **X99**. O que isso quer dizer?", "XLOOKUP shows **#N/A** for the sale with code **X99**. What does that mean?"), [
            op("O código X99 não está na coluna onde a fórmula procurou", "Code X99 isn't in the column where the formula searched", True, "Isso: ou falta cadastro, ou o código foi digitado diferente, ou a busca está no intervalo errado.", "Right: either it's missing from the register, or the code was typed differently, or the search is in the wrong range."),
            op("A venda tem quantidade zero", "The sale has zero quantity", False, "A quantidade não entra na busca.", "The quantity isn't part of the lookup."),
            op("A fórmula está com erro de digitação no nome PROCX", "The formula has a typo in the name XLOOKUP", False, "Nome errado daria #NOME?, não #N/D.", "A wrong name would give #NAME?, not #N/A.")],
            [P("#N/D = não disponível.", "#N/A = not available."),
             P("Procure X99 na coluna A do cadastro.", "Look for X99 in column A of the register."),
             P("Exemplo resolvido: X99 não aparece em A2:A6, então a busca **não encontrou**.", "Worked example: X99 doesn't appear in A2:A6, so the lookup **found nothing**.")],
            P("#N/D é a busca dizendo: procurei e não achei.", "#N/A is the lookup saying: I looked and didn't find it.")),
        banc(P("Em **H2**, o preço buscado no cadastro, mostrando **Sem cadastro** quando o código não existir. Copie até **H6**. Em **I2**, VERDADEIRO se o código de F2 **falta** no cadastro (use CONT.SE), copiada até **I6**.",
                  "In **H2**, the price looked up in the register, showing **Not registered** when the code doesn't exist. Copy down to **H6**. In **I2**, TRUE if F2's code is **missing** from the register (use COUNTIF), copied down to **I6**."),
             grade({**G_ND, "I1": P("Falta?", "Missing?")}, 9, 6, editaveis=["H2:H6", "I2:I6"],
                   solucao={"H2": P("=PROCX(F2;$A$2:$A$6;$D$2:$D$6;\"Sem cadastro\")", "=PROCX(F2;$A$2:$A$6;$D$2:$D$6;\"Not registered\")"), "I2": "=CONT.SE($A$2:$A$6;F2)=0"},
                   preencher=["H2:H6", "I2:I6"], variacoes=[{"F4": "Q77"}], formatos={**FMT, "H": "moeda"}, chips=["PROCX(", "CONT.SE(", "\"", "$"],
                   erros=[{"formula": "=SEERRO(PROCX(F2;$A$2:$A$6;$D$2:$D$6);0)", "fb": P("O zero esconde o problema: parece um produto de graça. Use o 4º argumento do PROCX com o texto Sem cadastro.", "The zero hides the problem: it looks like a free product. Use XLOOKUP's 4th argument with the text Not registered.")}]),
             [P("O 4º argumento do PROCX é o que mostrar quando não encontra.", "XLOOKUP's 4th argument is what to show when nothing is found."),
              P("Para a coluna I: quantas vezes o código aparece no cadastro? Zero quer dizer que falta.", "For column I: how many times does the code appear in the register? Zero means it's missing."),
              P("Exemplo resolvido: H2 = **=PROCX(F2;$A$2:$A$6;$D$2:$D$6;\"Sem cadastro\")**; I2 = **=CONT.SE($A$2:$A$6;F2)=0**; as duas copiadas até a linha 6.",
                "Worked example: H2 = **=XLOOKUP(F2,$A$2:$A$6,$D$2:$D$6,\"Not registered\")**; I2 = **=COUNTIF($A$2:$A$6,F2)=0**; both copied down to row 6.")],
             P("Agora a planilha aponta quais códigos cadastrar, em vez de esconder. Testei com um código novo inventado.", "Now the spreadsheet points out which codes to register, instead of hiding them. I tested it with a new made-up code.")),
        esc(P("Quando faz sentido usar **SEERRO** numa busca?", "When does it make sense to use **IFERROR** on a lookup?"), [
            op("Quando você sabe que a ausência é normal e o valor alternativo é verdadeiro (ex.: sem desconto cadastrado = desconto 0)", "When you know absence is normal and the fallback value is true (e.g. no discount registered = 0 discount)", True, "Isso: esconder só o erro que você entende e cujo substituto é correto.", "Right: hide only the error you understand and whose replacement is correct."),
            op("Sempre, para a planilha ficar limpa: quem lê o relatório não precisa saber que alguma busca não encontrou o valor", "Always, to keep the spreadsheet tidy: whoever reads the report doesn't need to know that a lookup found nothing", False, "Limpa e errada: o erro some e o problema fica.", "Tidy and wrong: the error vanishes and the problem stays."),
            op("Nunca", "Never", False, "Há casos legítimos, quando a ausência tem um valor verdadeiro conhecido.", "There are legitimate cases, when absence has a known true value.")],
            [P("O valor substituto é verdade ou é um disfarce?", "Is the replacement value true, or a disguise?"),
             P("Preço que falta não é zero; desconto que não existe é zero.", "A missing price isn't zero; a discount that doesn't exist is zero."),
             P("Exemplo resolvido: **=SEERRO(PROCX(F2;…descontos…);0)** está certo: quem não tem desconto cadastrado tem desconto 0.", "Worked example: **=IFERROR(XLOOKUP(F2,…discounts…),0)** is right: whoever has no discount registered has a discount of 0.")],
            P("Erro é informação. Troque por um valor só quando ele for verdadeiro.", "An error is information. Replace it with a value only when that value is true.")),
    ],
    "diario": P("#N/D = a busca não achou. Não esconda com SEERRO(…;0): use o 4º argumento do PROCX com um aviso claro, e CONT.SE(cadastro;código)=0 para listar os ausentes.", "#N/A = the lookup found nothing. Don't hide it with IFERROR(…,0): use XLOOKUP's 4th argument with a clear warning, and COUNTIF(register,code)=0 to list the missing ones."),
}

# ---------------------------------------------------------------------------------------------------
G_INDICE = {**CADASTRO, "F1": PROD, "G1": COD, "H1": PRECO, "F2": PIN, "F3": AMO, "F4": NOZ, "F5": CEN}
l_indice = {
    "id": "indice-e-corresp", "mundo": "07", "tipo": "licao", "minutos": 7, "quem": "hazel",
    "titulo": P("ÍNDICE e CORRESP", "INDEX and MATCH"),
    "seo": {"slug": "indice-corresp-excel", "titulo": P("ÍNDICE e CORRESP no Excel: a busca que olha para a esquerda (aula grátis)", "INDEX and MATCH in Excel: the lookup that looks to the left (free lesson)"),
            "descricao": P("Aprenda ÍNDICE e CORRESP juntos para buscar em qualquer direção no Excel, inclusive à esquerda, com exercícios grátis numa planilha de verdade.",
                           "Learn INDEX and MATCH together to look up in any direction in Excel, including to the left, with free exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("Agora recebi uma lista só com **nomes** de produtos e preciso do **código**. O código está à esquerda do nome no cadastro: o PROCV não olha para a esquerda. Existe uma dupla que funciona em qualquer planilha, antiga ou nova.",
                 "Now I got a list with just product **names** and I need the **code**. The code is to the left of the name in the register: VLOOKUP doesn't look left. There's a pair that works in any spreadsheet, old or new."), quem="hazel",
               bancada=ver(G_INDICE, 8, 6, formatos=FMT, destaque=["F2"])),
        cartao(P("**CORRESP(o que; onde; 0)** diz **em que posição** o valor está: **=CORRESP(\"Pinhões\";B2:B6;0)** dá **5**, a 5ª linha da lista. O 0 pede correspondência exata.",
                 "**MATCH(what, where, 0)** says **in which position** the value is: **=MATCH(\"Pine nuts\",B2:B6,0)** gives **5**, the list's 5th row. The 0 asks for an exact match."),
               titulo=P("CORRESP: em que posição?", "MATCH: in which position?"), formula="=CORRESP(\"Pinhões\";B2:B6;0)"),
        cartao(P("**ÍNDICE(lista; posição)** devolve o item daquela posição: **=ÍNDICE(A2:A6;5)** dá P05. Juntos: **=ÍNDICE($A$2:$A$6;CORRESP(F2;$B$2:$B$6;0))**. O CORRESP acha a linha pelo nome; o ÍNDICE pega o código dessa linha, de qualquer coluna, à esquerda ou à direita.",
                 "**INDEX(list, position)** returns the item at that position: **=INDEX(A2:A6,5)** gives P05. Together: **=INDEX($A$2:$A$6,MATCH(F2,$B$2:$B$6,0))**. MATCH finds the row by name; INDEX takes the code from that row, from any column, left or right."),
               titulo=P("A dupla", "The pair"), formula="=ÍNDICE($A$2:$A$6;CORRESP(F2;$B$2:$B$6;0))"),
    ],
    "exercicios": [
        num(P("Quanto dá **=CORRESP(\"Amoras\";B2:B6;0)** no cadastro?", "What does **=MATCH(\"Blackberries\",B2:B6,0)** give in the register?"), 3,
            [P("CORRESP devolve a posição dentro do intervalo, não a linha da planilha.", "MATCH returns the position within the range, not the spreadsheet row."),
             P("B2 é a posição 1.", "B2 is position 1."),
             P("Exemplo resolvido: Nozes 1, Avelãs 2, **Amoras 3**.", "Worked example: Walnuts 1, Hazelnuts 2, **Blackberries 3**.")],
            P("A posição conta a partir do começo do intervalo.", "The position counts from the start of the range."),
            erros=[erro(4, "4 é a linha da planilha. Dentro de B2:B6, Amoras é a 3ª.", "4 is the spreadsheet row. Within B2:B6, Blackberries is the 3rd.")], bancada=ver(CADASTRO, 4, 6, formatos=FMT)),
        banc(P("Em **G2**, o código do produto de **F2** (use ÍNDICE e CORRESP). Em **H2**, o preço, também com ÍNDICE e CORRESP. Copie as duas até a linha 5.", "In **G2**, the code for the product in **F2** (use INDEX and MATCH). In **H2**, the price, also with INDEX and MATCH. Copy both down to row 5."),
             grade(G_INDICE, 8, 6, editaveis=["G2:G5", "H2:H5"], solucao={"G2": "=ÍNDICE($A$2:$A$6;CORRESP(F2;$B$2:$B$6;0))", "H2": "=ÍNDICE($D$2:$D$6;CORRESP(F2;$B$2:$B$6;0))"},
                   preencher=["G2:G5", "H2:H5"], variacoes=[{"F3": AVE}, {"D5": 7}], formatos={**FMT, "H": "moeda"}, chips=["ÍNDICE(", "CORRESP(", "$"],
                   erros=[{"formula": "=ÍNDICE($A$2:$A$6;CORRESP(F2;$B$2:$B$6))", "fb": P("Faltou o 0 no CORRESP: sem ele, a busca é aproximada, como o PROCV sem FALSO.", "The 0 in MATCH is missing: without it, the match is approximate, like VLOOKUP without FALSE.")}]),
             [P("CORRESP(F2; nomes; 0) acha a posição do produto.", "MATCH(F2, names, 0) finds the product's position."),
              P("ÍNDICE(coluna que você quer; essa posição). Códigos estão em A, preços em D.", "INDEX(the column you want, that position). Codes are in A, prices in D."),
              P("Exemplo resolvido: G2 = **=ÍNDICE($A$2:$A$6;CORRESP(F2;$B$2:$B$6;0))**; H2 = **=ÍNDICE($D$2:$D$6;CORRESP(F2;$B$2:$B$6;0))**.", "Worked example: G2 = **=INDEX($A$2:$A$6,MATCH(F2,$B$2:$B$6,0))**; H2 = **=INDEX($D$2:$D$6,MATCH(F2,$B$2:$B$6,0))**.")],
             P("A mesma posição serve para qualquer coluna. Foi para a esquerda (código) e para a direita (preço) com a mesma busca.", "The same position works for any column. It went left (code) and right (price) with the same lookup."),
             previsao=prev(P("Para o produto **Pinhões**, que posição o CORRESP devolve?", "For the product **Pine nuts**, what position does MATCH return?"),
                           [P("5", "5"), P("6", "6"), P("P05", "P05")], 0, P("É a 5ª linha de B2:B6. P05 é o que o ÍNDICE devolve depois.", "It's the 5th row of B2:B6. P05 is what INDEX returns afterwards."))),
        esc(P("Qual destas buscas **não** consegue trazer um valor que está à **esquerda** da coluna procurada?", "Which of these lookups **can't** return a value to the **left** of the searched column?"), [
            op("PROCV", "VLOOKUP", True, "Isso: o PROCV procura na primeira coluna da tabela e só devolve colunas à direita dela.", "Right: VLOOKUP searches the table's first column and only returns columns to its right."),
            op("PROCX", "XLOOKUP", False, "O PROCX aceita qualquer coluna para devolver.", "XLOOKUP accepts any column to return from."),
            op("ÍNDICE com CORRESP", "INDEX with MATCH", False, "A dupla funciona em qualquer direção.", "The pair works in any direction.")],
            [P("Qual delas depende de a chave estar na primeira coluna?", "Which one depends on the key being in the first column?"),
             P("Pense no número da coluna: ele conta para a direita.", "Think about the column number: it counts to the right."),
             P("Exemplo resolvido: o **PROCV** só olha para a direita.", "Worked example: **VLOOKUP** only looks to the right.")],
            P("PROCX e ÍNDICE+CORRESP buscam em qualquer direção.", "XLOOKUP and INDEX+MATCH look up in any direction.")),
    ],
    "diario": P("CORRESP(o que; onde; 0) = posição. ÍNDICE(lista; posição) = valor. Juntos buscam em qualquer direção, em qualquer versão de planilha.", "MATCH(what, where, 0) = position. INDEX(list, position) = value. Together they look up in any direction, in any spreadsheet version."),
}

# ---------------------------------------------------------------------------------------------------
PED, REP = P("Pedido", "Order"), P("Repetido?", "Repeated?")
# a tabela de vendas começa em F: desloca as colunas A..F do tab() para F..K
_v = tab([PED, COD, QTD, CAT, REC, REP], ["P1", "N01", 4], ["P2", "A02", 10], ["P3", "M03", 5], ["P2", "A02", 10], ["P4", "X99", 3], ["P5", "N01", 2])
G_D7 = {**CADASTRO, **{chr(ord(k[0]) + 5) + k[1:]: v for k, v in _v.items()}, "F9": CAT, "G9": REC, "F10": SEM, "F11": FRU, "F12": RAI}
SEM_CAD = P("Sem cadastro", "Not registered")
d_lookup = {
    "id": "desafio-conciliacao-de-vendas", "mundo": "07", "tipo": "desafio", "minutos": 10, "quem": "hazel",
    "titulo": P("Desafio: a conciliação de vendas", "Challenge: the sales reconciliation"),
    "exercicios": [
        banc(P("A missão do armazém. Para cada venda (linhas 2 a 7): em **I**, a categoria do código, buscada no cadastro, com **Sem cadastro** se não existir; em **J**, a receita (quantidade × preço buscado, com 0 se não houver cadastro); em **K**, VERDADEIRO se o pedido já apareceu **antes** na lista (dica: CONT.SE de $F$2 até a linha atual). Escreva na linha 2 e copie até a 7.",
                  "The warehouse mission. For each sale (rows 2 to 7): in **I**, the code's category, looked up in the register, with **Not registered** if it doesn't exist; in **J**, the revenue (quantity × looked-up price, with 0 if not registered); in **K**, TRUE if the order already appeared **earlier** in the list (hint: COUNTIF from $F$2 down to the current row). Write on row 2 and copy down to row 7."),
             grade(G_D7, 11, 12, editaveis=["I2:I7", "J2:J7", "K2:K7"],
                   solucao={"I2": P("=PROCX(G2;$A$2:$A$6;$C$2:$C$6;\"Sem cadastro\")", "=PROCX(G2;$A$2:$A$6;$C$2:$C$6;\"Not registered\")"), "J2": "=H2*PROCX(G2;$A$2:$A$6;$D$2:$D$6;0)", "K2": "=CONT.SE($F$2:F2;F2)>1"},
                   preencher=["I2:I7", "J2:J7", "K2:K7"], variacoes=[{"H3": 7}, {"F5": "P6"}], formatos={**FMT, "J": "moeda", "G10": "moeda"}, chips=["PROCX(", "CONT.SE(", "$"],
                   erros=[{"formula": "=CONT.SE($F$2:$F$7;F2)>1", "fb": P("Assim as duas linhas do P2 ficam VERDADEIRO, e a gente perderia a venda inteira. Conte só até a linha atual: $F$2:F2, com o fim do intervalo andando.", "This way both P2 rows become TRUE, and we'd lose the sale entirely. Count only down to the current row: $F$2:F2, with the end of the range moving.")}]),
             [P("I: PROCX devolvendo a coluna de categorias, com o 4º argumento. J: quantidade × PROCX do preço, com 0 no 4º argumento.", "I: XLOOKUP returning the category column, with the 4th argument. J: quantity × XLOOKUP of the price, with 0 in the 4th argument."),
              P("K: um intervalo que começa preso ($F$2) e termina solto (F2) cresce quando copiado: na linha 5 vira $F$2:F5. Se o pedido aparece mais de 1 vez até ali, é repetido.", "K: a range that starts locked ($F$2) and ends loose (F2) grows when copied: on row 5 it becomes $F$2:F5. If the order appears more than once up to there, it's a repeat."),
              P("Exemplo resolvido: I2 = **=PROCX(G2;$A$2:$A$6;$C$2:$C$6;\"Sem cadastro\")**; J2 = **=H2*PROCX(G2;$A$2:$A$6;$D$2:$D$6;0)**; K2 = **=CONT.SE($F$2:F2;F2)>1**.",
                "Worked example: I2 = **=XLOOKUP(G2,$A$2:$A$6,$C$2:$C$6,\"Not registered\")**; J2 = **=H2*XLOOKUP(G2,$A$2:$A$6,$D$2:$D$6,0)**; K2 = **=COUNTIF($F$2:F2,F2)>1**.")],
             P("A segunda linha do P2 foi marcada como repetida, e o X99 aparece como Sem cadastro em vez de sumir.", "The second P2 row was flagged as a repeat, and X99 shows as Not registered instead of vanishing.")),
        banc(P("Agora o resumo: em **G10**, a receita da categoria de **F10**, somando só as vendas que **não** são repetidas (coluna K = FALSO). Copie até **G12**.", "Now the summary: in **G10**, the revenue for the category in **F10**, adding only the sales that are **not** repeats (column K = FALSE). Copy down to **G12**."),
             grade({**G_D7, **{f"I{i}": P(f"=PROCX(G{i};$A$2:$A$6;$C$2:$C$6;\"Sem cadastro\")", f"=PROCX(G{i};$A$2:$A$6;$C$2:$C$6;\"Not registered\")") for i in range(2, 8)},
                    **{f"J{i}": f"=H{i}*PROCX(G{i};$A$2:$A$6;$D$2:$D$6;0)" for i in range(2, 8)}, **{f"K{i}": f"=CONT.SE($F$2:F{i};F{i})>1" for i in range(2, 8)}},
                   11, 12, editaveis=["G10:G12"], solucao={"G10": "=SOMASES($J$2:$J$7;$I$2:$I$7;F10;$K$2:$K$7;FALSO)"}, preencher="G10:G12",
                   variacoes=[{"H2": 9}], formatos={**FMT, "J": "moeda", "G": "moeda"}, chips=["SOMASES(", "FALSO", "$"],
                   erros=[{"formula": "=SOMASE($I$2:$I$7;F10;$J$2:$J$7)", "fb": P("Assim o P2 entra duas vezes: Sementes fica com 20 a mais. Acrescente o critério da coluna K igual a FALSO, com SOMASES.", "This way P2 counts twice: Seeds gets 20 too many. Add the criterion column K equal to FALSE, with SUMIFS.")}]),
             [P("Dois critérios: a categoria (I igual a F10) e não repetido (K igual a FALSO).", "Two criteria: the category (I equal to F10) and not repeated (K equal to FALSE)."),
              P("SOMASES(o que somar; onde 1; critério 1; onde 2; critério 2).", "SUMIFS(what to sum, where 1, criterion 1, where 2, criterion 2)."),
              P("Exemplo resolvido: G10 = **=SOMASES($J$2:$J$7;$I$2:$I$7;F10;$K$2:$K$7;FALSO)**, copiada até G12.", "Worked example: G10 = **=SUMIFS($J$2:$J$7,$I$2:$I$7,F10,$K$2:$K$7,FALSE)**, copied down to G12.")],
             P("Receita por categoria sem duplicidade, e o código sem cadastro aparece em vez de sumir. É a missão demonstrativa do GDD, feita por você.", "Revenue by category with no duplicates, and the unregistered code shows up instead of vanishing. It's the GDD's demonstration mission, done by you.")),
        esc(P("Qual é uma **limitação** dessa conciliação que vale anotar para quem for usar a planilha?", "What is a **limitation** of this reconciliation worth noting for whoever uses the spreadsheet?"), [
            op("A venda X99 ficou com receita 0 até alguém cadastrar o código: o total está subestimado", "Sale X99 has 0 revenue until someone registers the code: the total is underestimated", True, "Isso: a planilha avisa (Sem cadastro), mas o número do resumo ainda não conta essa venda. Explicar a limitação faz parte da entrega.", "Right: the spreadsheet warns (Not registered), but the summary figure still doesn't include that sale. Explaining the limitation is part of the delivery."),
            op("Nenhuma: a planilha está perfeita, porque toda venda tem um valor e nenhuma célula mostra erro", "None: the spreadsheet is perfect, because every sale has an amount and no cell is showing any error", False, "Toda solução tem limites; dizer quais são é o que torna a planilha confiável.", "Every solution has limits; saying which is what makes the spreadsheet trustworthy."),
            op("PROCX só funciona com 6 linhas", "XLOOKUP only works with 6 rows", False, "Não há esse limite.", "There's no such limit.")],
            [P("O que acontece com a receita de um código sem cadastro?", "What happens to the revenue of an unregistered code?"),
             P("Ela entra no resumo?", "Does it go into the summary?"),
             P("Exemplo resolvido: a X99 vale **0** no resumo até ser cadastrada, então o total é menor do que o real.", "Worked example: X99 is worth **0** in the summary until it's registered, so the total is lower than the real one.")],
            P("Entregar uma planilha é também dizer o que ela não cobre.", "Delivering a spreadsheet also means saying what it doesn't cover.")),
    ],
}

LICOES = [l_procx, l_procv, l_nd, l_indice]
DESAFIO = d_lookup

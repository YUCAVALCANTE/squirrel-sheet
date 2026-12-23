"""Mundo 08 · Arrays: matrizes dinâmicas, ÚNICO e CLASSIFICAR, FILTRO, #DESPEJAR!."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, grade, ver, tab, NOZ, AVE, BOL, PIN, CAS

COR = "#3D6FB0"
TEMA = (P("Matrizes", "Arrays"),
        P("Uma fórmula só, muitos resultados: a planilha despeja a resposta nas células vizinhas. Você monta a lista de produtos sem repetição, em ordem, e filtra sozinho o que precisa de reposição.",
          "One formula, many results: the spreadsheet spills the answer into the neighbouring cells. You build the product list without repeats, in order, and filter out what needs restocking by itself."))

PROD, CAT, EST, MIN = P("Produto", "Product"), P("Categoria", "Category"), P("Estoque", "Stock"), P("Mínimo", "Minimum")
SEM, FRU, RAI = P("Sementes", "Seeds"), P("Frutas", "Fruit"), P("Raízes", "Roots")
AMO, MAC, CEN = P("Amoras", "Blackberries"), P("Maçãs", "Apples"), P("Cenouras", "Carrots")
ESTOQUE = tab([PROD, CAT, EST, MIN], [NOZ, SEM, 12, 20], [AVE, SEM, 30, 25], [AMO, FRU, 8, 15], [MAC, FRU, 40, 10],
              [CEN, RAI, 5, 10], [PIN, SEM, 15, 15], [BOL, SEM, 3, 20], [CAS, SEM, 40, 10])  # A1:D9

# ---------------------------------------------------------------------------------------------------
G_TOTAIS = tab([PROD, P("Qtd", "Qty"), P("Preço", "Price"), P("Total", "Total")], [NOZ, 12, 3], [AVE, 20, 2], [BOL, 35, 1], [PIN, 8, 5], [CAS, 10, 4])
l_varios = {
    "id": "uma-formula-varios-resultados", "mundo": "08", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Uma fórmula, vários resultados", "One formula, many results"),
    "seo": {"slug": "matriz-dinamica-excel", "titulo": P("Matrizes dinâmicas no Excel: uma fórmula que despeja vários resultados (aula grátis)", "Dynamic arrays in Excel: one formula that spills many results (free lesson)"),
            "descricao": P("Entenda as matrizes dinâmicas do Excel 365 e do Google Planilhas: como uma fórmula com intervalos devolve vários resultados de uma vez. Aula grátis com exercícios.",
                           "Understand dynamic arrays in Excel 365 and Google Sheets: how a formula with ranges returns many results at once. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Até agora, para calcular o total de cada produto, a gente escrevia **=B2*C2** e copiava para baixo: cinco fórmulas iguais. Nas planilhas de hoje dá para escrever **uma** fórmula que faz as cinco contas.",
                 "Until now, to work out each product's total, we wrote **=B2*C2** and copied it down: five identical formulas. In today's spreadsheets you can write **one** formula that does all five sums."), quem="hazel"),
        cartao(P("**=B2:B6*C2:C6** multiplica as duas colunas linha a linha e devolve **cinco** resultados. Eles não cabem numa célula, então **despejam** para baixo: D2 recebe a fórmula e D3 a D6 recebem só os valores. A moldura azul mostra até onde vai o despejo.",
                 "**=B2:B6*C2:C6** multiplies the two columns row by row and returns **five** results. They don't fit in one cell, so they **spill** downwards: D2 gets the formula and D3 to D6 get just the values. The blue border shows how far the spill goes."),
               titulo=P("O despejo", "The spill"), formula="=B2:B6*C2:C6",
               bancada=ver({**G_TOTAIS, "D2": "=B2:B6*C2:C6"}, 4, 6, formatos={"C": "moeda", "D": "moeda"}),
               termo=(P("Matriz dinâmica", "Dynamic array"), P("Resultado com várias células que sai de uma fórmula só e se ajusta sozinho quando os dados mudam de tamanho. No Excel 365 a conta despeja direto; no Google Planilhas, uma conta entre intervalos pede ARRAYFORMULA em volta: =ARRAYFORMULA(B2:B6*C2:C6).", "A multi-cell result from a single formula that adjusts itself when the data changes size. In Excel 365 the calculation spills directly; in Google Sheets, a calculation between ranges needs ARRAYFORMULA around it: =ARRAYFORMULA(B2:B6*C2:C6)."))),
        cartao(P("Clique em D4: a barra fx mostra a fórmula em cinza, porque ela mora em D2. Para mudar, edita-se a âncora. E se alguém digitar algo em D4, o despejo não tem para onde ir e D2 mostra **#DESPEJAR!**.",
                 "Click D4: the fx bar shows the formula in grey, because it lives in D2. To change it, you edit the anchor. And if someone types something in D4, the spill has nowhere to go and D2 shows **#SPILL!**."), quem="tamia",
               titulo=P("A âncora manda", "The anchor rules")),
    ],
    "exercicios": [
        esc(P("Quantas células a fórmula **=B2:B6*C2:C6** ocupa?", "How many cells does the formula **=B2:B6*C2:C6** occupy?"), [
            op("Cinco: a âncora e mais quatro abaixo", "Five: the anchor plus four below", True, "Isso: B2:B6 tem cinco linhas, então o resultado tem cinco.", "Right: B2:B6 has five rows, so the result has five."),
            op("Uma: só a célula onde foi escrita", "One: just the cell where it was written", False, "Nas planilhas antigas seria assim. Com matrizes dinâmicas, o resultado despeja.", "In old spreadsheets it would be. With dynamic arrays, the result spills."),
            op("Dez: duas colunas de cinco", "Ten: two columns of five", False, "As duas colunas são multiplicadas uma pela outra, linha a linha: viram uma coluna só.", "The two columns are multiplied together row by row: they become a single column.")],
            [P("Conte as linhas de B2:B6.", "Count the rows of B2:B6."),
             P("Cada linha dá um resultado.", "Each row gives one result."),
             P("Exemplo resolvido: 2, 3, 4, 5, 6 → **cinco** resultados, de D2 a D6.", "Worked example: 2, 3, 4, 5, 6 → **five** results, from D2 to D6.")],
            P("O tamanho do resultado vem do tamanho dos intervalos.", "The size of the result comes from the size of the ranges.")),
        banc(P("Em **D2**, escreva **uma** fórmula que calcula o total (qtd × preço) dos cinco produtos de uma vez. Não copie: deixe despejar.", "In **D2**, write **one** formula that works out the total (qty × price) for all five products at once. Don't copy: let it spill."),
             grade(G_TOTAIS, 4, 6, editaveis=["D2"], solucao={"D2": "=B2:B6*C2:C6"}, confere=["D3:D6"], variacoes=[{"B4": 50}], formatos={"C": "moeda", "D": "moeda"}, chips=[":", "*"],
                   erros=[{"formula": "=B2*C2", "fb": P("Assim só D2 fica pronta, e você não pode copiar aqui. Use os intervalos inteiros: B2:B6 vezes C2:C6.", "That only fills D2, and you can't copy here. Use the whole ranges: B2:B6 times C2:C6.")}]),
             [P("Em vez de B2, use a coluna toda das quantidades: B2:B6.", "Instead of B2, use the whole quantity column: B2:B6."),
              P("O mesmo para os preços: C2:C6.", "The same for the prices: C2:C6."),
              P("Exemplo resolvido: D2 = **=B2:B6*C2:C6**.", "Worked example: D2 = **=B2:B6*C2:C6**.")],
             P("Uma fórmula, cinco resultados. Se a quantidade mudar, a coluna inteira acompanha (testei com as bolotas).", "One formula, five results. If a quantity changes, the whole column follows (I tested it with the acorns)."),
             previsao=prev(P("Depois de escrever em D2, o que aparece em **D4**?", "After writing in D2, what appears in **D4**?"),
                           [P("Nada, só D2 é calculada", "Nothing, only D2 is calculated"), P("35, o total das bolotas", "35, the acorns' total"), P("A fórmula repetida", "The formula repeated")], 1,
                           P("O despejo leva o 3º resultado (35 × 1) para D4.", "The spill carries the 3rd result (35 × 1) into D4."))),
        esc(P("A Tâmia digitou **ok** em **D5**, dentro da área do despejo. O que acontece?", "Tâmia typed **ok** in **D5**, inside the spill area. What happens?"), [
            op("D2 mostra #DESPEJAR! e os cinco totais somem", "D2 shows #SPILL! and all five totals vanish", True, "Isso: o resultado precisa de todas as células livres. Apagando o ok, ele volta.", "Right: the result needs every cell free. Delete the ok and it comes back."),
            op("Só o total de D5 some", "Only D5's total vanishes", False, "O despejo é tudo ou nada: se não cabe inteiro, não aparece.", "The spill is all or nothing: if it doesn't fit whole, it doesn't show."),
            op("O ok é apagado sozinho", "The ok is deleted by itself", False, "A planilha não apaga o que você digitou: ela avisa com #DESPEJAR!.", "The spreadsheet doesn't delete what you typed: it warns with #SPILL!.")],
            [P("O despejo precisa de cinco células vazias.", "The spill needs five empty cells."),
             P("Uma delas agora está ocupada.", "One of them is now taken."),
             P("Exemplo resolvido: D5 ocupada → **#DESPEJAR!** em D2.", "Worked example: D5 taken → **#SPILL!** in D2.")],
            P("Despejo é tudo ou nada.", "A spill is all or nothing.")),
    ],
    "diario": P("Fórmula com intervalos devolve vários resultados e despeja nas células vizinhas. Só a âncora tem a fórmula. Célula ocupada no caminho = #DESPEJAR!.", "A formula with ranges returns many results and spills into the neighbouring cells. Only the anchor holds the formula. A taken cell in the way = #SPILL!."),
}

# ---------------------------------------------------------------------------------------------------
l_unico = {
    "id": "unico-e-classificar", "mundo": "08", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("ÚNICO e CLASSIFICAR", "UNIQUE and SORT"),
    "seo": {"slug": "unico-classificar-excel", "titulo": P("ÚNICO e CLASSIFICAR no Excel: lista sem repetição e em ordem (aula grátis)", "UNIQUE and SORT in Excel: a list without repeats and in order (free lesson)"),
            "descricao": P("Aprenda a tirar valores repetidos com ÚNICO e a ordenar com CLASSIFICAR, numa fórmula que se atualiza sozinha. Aula grátis de Excel com exercícios.",
                           "Learn to remove repeated values with UNIQUE and to sort with SORT, in a formula that updates itself. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("Quero a lista das categorias do estoque, sem repetir. A Tâmia copiou a coluna e apagou as repetidas à mão. Quando entrar um produto de categoria nova, a lista dela fica velha.",
                 "I want the list of stock categories, without repeats. Tâmia copied the column and deleted the repeats by hand. When a product from a new category comes in, her list goes stale."), quem="hazel",
               bancada=ver(ESTOQUE, 4, 9)),
        cartao(P("**=ÚNICO(B2:B9)** devolve cada categoria uma vez só, na ordem em que aparecem: Sementes, Frutas, Raízes. **=CLASSIFICAR(ÚNICO(B2:B9))** põe em ordem alfabética. Uma função dentro da outra: primeiro tira as repetidas, depois ordena.",
                 "**=UNIQUE(B2:B9)** returns each category once, in the order they appear: Seeds, Fruit, Roots. **=SORT(UNIQUE(B2:B9))** puts them in alphabetical order. One function inside the other: first remove the repeats, then sort."),
               titulo=P("Sem repetir, em ordem", "No repeats, in order"), formula="=CLASSIFICAR(ÚNICO(B2:B9))"),
        cartao(P("CLASSIFICAR também ordena uma tabela inteira: **=CLASSIFICAR(A2:C9;3;-1)** ordena as linhas pela **3ª coluna** (estoque), do maior para o menor (**-1**). Com 1, seria do menor para o maior. Os dados originais não mudam de lugar. **No Google Planilhas**, mesmo em português, os nomes são **SORT** e **UNIQUE**, e a ordem é VERDADEIRO (crescente) ou FALSO (decrescente): =SORT(A2:C9;3;FALSO).",
                 "SORT also sorts a whole table: **=SORT(A2:C9,3,-1)** sorts the rows by the **3rd column** (stock), largest to smallest (**-1**). With 1, smallest to largest. The original data doesn't move. **In Google Sheets**, the order is TRUE (ascending) or FALSE (descending) instead of 1 or -1: =SORT(A2:C9,3,FALSE)."),
               titulo=P("Ordenar a tabela sem bagunçar a original", "Sorting the table without messing up the original")),
    ],
    "exercicios": [
        num(P("Quantos resultados **=ÚNICO(B2:B9)** devolve no estoque?", "How many results does **=UNIQUE(B2:B9)** return in the stock table?"), 3,
            [P("Liste as categorias sem repetir.", "List the categories without repeats."),
             P("Sementes aparece 5 vezes, mas conta uma.", "Seeds appears 5 times, but counts once."),
             P("Exemplo resolvido: Sementes, Frutas, Raízes → **3**.", "Worked example: Seeds, Fruit, Roots → **3**.")],
            P("ÚNICO devolve uma linha por valor diferente.", "UNIQUE returns one row per different value."),
            erros=[erro(8, "8 são todas as linhas. ÚNICO tira as repetidas.", "8 is every row. UNIQUE removes the repeats.")], bancada=ver(ESTOQUE, 4, 9)),
        banc(P("Em **F2**, a lista das categorias sem repetição e em ordem alfabética, com uma fórmula só.", "In **F2**, the list of categories without repeats and in alphabetical order, with a single formula."),
             grade({**ESTOQUE, "F1": CAT}, 6, 9, editaveis=["F2"], solucao={"F2": "=CLASSIFICAR(ÚNICO(B2:B9))"}, confere=["F3:F4"], variacoes=[{"B5": P("Cogumelos", "Mushrooms")}], chips=["CLASSIFICAR(", "ÚNICO("],
                   erros=[{"formula": "=ÚNICO(B2:B9)", "fb": P("Sem repetição já está. Falta a ordem: envolva com CLASSIFICAR(...).", "No repeats is done. Order is missing: wrap it in SORT(...).")}]),
             [P("Primeiro ÚNICO(B2:B9).", "First UNIQUE(B2:B9)."),
              P("Depois, CLASSIFICAR em volta.", "Then SORT around it."),
              P("Exemplo resolvido: F2 = **=CLASSIFICAR(ÚNICO(B2:B9))**.", "Worked example: F2 = **=SORT(UNIQUE(B2:B9))**.")],
             P("Troquei a categoria das maçãs por Cogumelos e a lista ganhou uma linha sozinha.", "I changed the apples' category to Mushrooms and the list gained a row by itself."),
             previsao=prev(P("Se uma maçã virar **Cogumelos**, quantas linhas a lista terá?", "If an apple becomes **Mushrooms**, how many rows will the list have?"),
                           [P("3", "3"), P("4", "4")], 1, P("Frutas continua (as amoras), e Cogumelos entra: 4.", "Fruit stays (the blackberries), and Mushrooms comes in: 4."))),
        banc(P("Em **F2**, a tabela de produto, categoria e estoque (A2:C9) ordenada pelo **estoque, do maior para o menor**.", "In **F2**, the product, category and stock table (A2:C9) sorted by **stock, largest to smallest**."),
             grade(ESTOQUE, 8, 9, editaveis=["F2"], solucao={"F2": "=CLASSIFICAR(A2:C9;3;-1)"}, confere=["F3:H9"], variacoes=[{"C3": 1}], chips=["CLASSIFICAR(", "-1"],
                   erros=[{"formula": "=CLASSIFICAR(A2:C9;3)", "fb": P("Ordenou do menor para o maior. Para o maior primeiro, o 3º argumento é -1.", "It sorted smallest to largest. For the largest first, the 3rd argument is -1.")},
                          {"formula": "=CLASSIFICAR(A2:C9)", "fb": P("Sem dizer a coluna, ordena pela primeira (o nome). O estoque é a coluna 3.", "Without saying the column, it sorts by the first (the name). Stock is column 3.")}]),
             [P("CLASSIFICAR(tabela; nº da coluna; ordem).", "SORT(table, column no., order)."),
              P("Estoque é a 3ª coluna de A2:C9; maior primeiro é -1.", "Stock is the 3rd column of A2:C9; largest first is -1."),
              P("Exemplo resolvido: F2 = **=CLASSIFICAR(A2:C9;3;-1)**.", "Worked example: F2 = **=SORT(A2:C9,3,-1)**.")],
             P("Maçãs e castanhas no topo, bolotas no fim. A tabela original ficou como estava.", "Apples and chestnuts at the top, acorns at the bottom. The original table stayed as it was.")),
    ],
    "diario": P("ÚNICO(intervalo) tira repetidos; CLASSIFICAR(intervalo; coluna; 1 ou -1) ordena. Juntos: CLASSIFICAR(ÚNICO(...)). Os originais não mudam. No Google Planilhas: UNIQUE(intervalo) e SORT(intervalo; coluna; VERDADEIRO ou FALSO).", "UNIQUE(range) removes repeats; SORT(range, column, 1 or -1) sorts. Together: SORT(UNIQUE(...)). The originals don't change. In Google Sheets: SORT(range, column, TRUE or FALSE)."),
}

# ---------------------------------------------------------------------------------------------------
NADA = P("Nada a repor", "Nothing to restock")
l_filtro = {
    "id": "filtro-com-condicao", "mundo": "08", "tipo": "licao", "minutos": 7, "quem": "hazel",
    "titulo": P("FILTRO com condição", "FILTER with a condition"),
    "seo": {"slug": "funcao-filtro-excel", "titulo": P("Função FILTRO no Excel: filtrar com fórmula, com uma ou mais condições (aula grátis)", "FILTER function in Excel: filtering with a formula, with one or more conditions (free lesson)"),
            "descricao": P("Aprenda a usar FILTRO para listar só as linhas que atendem a uma condição, juntar condições com * e tratar o resultado vazio. Aula grátis de Excel com exercícios.",
                           "Learn to use FILTER to list only the rows that meet a condition, combine conditions with * and handle an empty result. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("Toda segunda, a Tâmia aplica o filtro do Excel na mão para ver o que repor e copia a lista para o pedido. Esquece um dia e o pedido sai incompleto.",
                 "Every Monday, Tâmia applies Excel's filter by hand to see what to restock and copies the list into the order. One day she forgets and the order goes out incomplete."), quem="tamia",
               bancada=ver(ESTOQUE, 4, 9)),
        cartao(P("**FILTRO(o que mostrar; condição)**. **=FILTRO(A2:A9;C2:C9<D2:D9)** compara estoque e mínimo linha a linha e devolve só os produtos em que a comparação dá VERDADEIRO. A lista despeja e muda sozinha quando o estoque muda.",
                 "**FILTER(what to show, condition)**. **=FILTER(A2:A9,C2:C9<D2:D9)** compares stock and minimum row by row and returns only the products where the comparison is TRUE. The list spills and changes by itself when the stock changes."),
               titulo=P("Um filtro que não esquece", "A filter that doesn't forget"), formula="=FILTRO(A2:A9;C2:C9<D2:D9)"),
        cartao(P("Duas condições ao mesmo tempo: multiplique. **(C2:C9<D2:D9)*(B2:B9=G1)** vale 1 só onde as duas são verdadeiras. E se nada passar, FILTRO mostra **#CALC!**: o 3º argumento diz o que mostrar no lugar, como **\"Nada a repor\"**. **No Google Planilhas**, o nome é **FILTER**, e o 3º argumento é mais uma condição. Para a lista vazia, que lá dá #N/A, use SEERRO em volta: =SEERRO(FILTER(...);\"Nada a repor\").",
                 "Two conditions at once: multiply. **(C2:C9<D2:D9)*(B2:B9=G1)** is 1 only where both are true. And if nothing passes, FILTER shows **#CALC!**: the 3rd argument says what to show instead, such as **\"Nothing to restock\"**. **In Google Sheets**, the 3rd argument is another condition. For an empty list, which gives #N/A there, wrap it in IFERROR: =IFERROR(FILTER(...),\"Nothing to restock\")."),
               titulo=P("E ao mesmo tempo, e quando vem vazio", "AND at once, and when it comes back empty")),
    ],
    "exercicios": [
        esc(P("Quais produtos **=FILTRO(A2:A9;C2:C9<D2:D9)** devolve?", "Which products does **=FILTER(A2:A9,C2:C9<D2:D9)** return?"), [
            op("Nozes, Amoras, Cenouras e Bolotas", "Walnuts, Blackberries, Carrots and Acorns", True, "Isso: os quatro com estoque abaixo do mínimo. Pinhões está igual ao mínimo, não abaixo.", "Right: the four with stock below the minimum. Pine nuts is equal to the minimum, not below."),
            op("Nozes, Amoras, Cenouras, Pinhões e Bolotas", "Walnuts, Blackberries, Carrots, Pine nuts and Acorns", False, "Pinhões tem 15 de 15: igual não é menor.", "Pine nuts has 15 of 15: equal isn't less."),
            op("Avelãs, Maçãs e Castanhas", "Hazelnuts, Apples and Chestnuts", False, "Esses estão acima do mínimo: seria a condição ao contrário.", "Those are above the minimum: that would be the opposite condition.")],
            [P("Compare C com D em cada linha.", "Compare C with D on each row."),
             P("Só entra quem tem estoque **menor** que o mínimo.", "Only those with stock **less** than the minimum count."),
             P("Exemplo resolvido: 12<20 ✓, 30<25 ✗, 8<15 ✓, 40<10 ✗, 5<10 ✓, 15<15 ✗, 3<20 ✓, 40<10 ✗ → **Nozes, Amoras, Cenouras, Bolotas**.", "Worked example: 12<20 ✓, 30<25 ✗, 8<15 ✓, 40<10 ✗, 5<10 ✓, 15<15 ✗, 3<20 ✓, 40<10 ✗ → **Walnuts, Blackberries, Carrots, Acorns**.")],
            P("A condição é calculada linha a linha; FILTRO fica com as VERDADEIRO.", "The condition is worked out row by row; FILTER keeps the TRUE ones."), bancada=ver(ESTOQUE, 4, 9)),
        banc(P("Em **F2**, a lista dos produtos com estoque **abaixo** do mínimo, mostrando **Nada a repor** se a lista vier vazia.", "In **F2**, the list of products with stock **below** the minimum, showing **Nothing to restock** if the list comes back empty."),
             grade({**ESTOQUE, "F1": P("Repor", "Restock")}, 6, 9, editaveis=["F2"], solucao={"F2": P("=FILTRO(A2:A9;C2:C9<D2:D9;\"Nada a repor\")", "=FILTRO(A2:A9;C2:C9<D2:D9;\"Nothing to restock\")")},
                   confere=["F3:F5"], variacoes=[{"C3": 2}, {"C2": 99, "C4": 99, "C6": 99, "C8": 99}], chips=["FILTRO(", "<", "\""],
                   erros=[{"formula": "=FILTRO(A2:A9;C2:C9<D2:D9)", "fb": P("A lista está certa hoje. Mas, se nada precisar de reposição, aparece #CALC!. Acrescente o 3º argumento com \"Nada a repor\".", "The list is right today. But if nothing needs restocking, #CALC! appears. Add the 3rd argument with \"Nothing to restock\".")}]),
             [P("O que mostrar: os nomes (A2:A9). A condição: estoque < mínimo.", "What to show: the names (A2:A9). The condition: stock < minimum."),
              P("3º argumento: o texto entre aspas.", "3rd argument: the text in quotes."),
              P("Exemplo resolvido: F2 = **=FILTRO(A2:A9;C2:C9<D2:D9;\"Nada a repor\")**.", "Worked example: F2 = **=FILTER(A2:A9,C2:C9<D2:D9,\"Nothing to restock\")**.")],
             P("Testei com tudo abastecido: aparece Nada a repor em vez de erro.", "I tested it with everything stocked: Nothing to restock appears instead of an error."),
             previsao=prev(P("Se as avelãs caírem para **2** de estoque, a lista ganha quantas linhas?", "If hazelnuts drop to **2** in stock, how many rows does the list gain?"),
                           [P("Nenhuma", "None"), P("Uma", "One")], 1, P("2 < 25: as avelãs entram, e a lista cresce sozinha.", "2 < 25: hazelnuts come in, and the list grows by itself."))),
        banc(P("Em **F2**, só os produtos abaixo do mínimo **e** da categoria escrita em **H1**.", "In **F2**, only the products below the minimum **and** in the category written in **H1**."),
             grade({**ESTOQUE, "F1": P("Repor", "Restock"), "G1": CAT, "H1": SEM}, 8, 9, editaveis=["F2"], solucao={"F2": "=FILTRO(A2:A9;(C2:C9<D2:D9)*(B2:B9=H1))"},
                   confere=["F3"], variacoes=[{"H1": FRU}], chips=["FILTRO(", "*", "="],
                   erros=[{"formula": "=FILTRO(A2:A9;C2:C9<D2:D9)", "fb": P("Falta a segunda condição: a categoria igual a H1. Junte as duas com *.", "The second condition is missing: category equal to H1. Join the two with *.")}]),
             [P("Condição 1: C2:C9<D2:D9. Condição 2: B2:B9=H1.", "Condition 1: C2:C9<D2:D9. Condition 2: B2:B9=H1."),
              P("Cada condição entre parênteses, multiplicadas.", "Each condition in brackets, multiplied."),
              P("Exemplo resolvido: F2 = **=FILTRO(A2:A9;(C2:C9<D2:D9)*(B2:B9=H1))**.", "Worked example: F2 = **=FILTER(A2:A9,(C2:C9<D2:D9)*(B2:B9=H1))**.")],
             P("Nozes e bolotas. Troquei H1 para Frutas e virou Amoras: o filtro lê a célula.", "Walnuts and acorns. I changed H1 to Fruit and it became Blackberries: the filter reads the cell.")),
    ],
    "diario": P("FILTRO(o que mostrar; condição; se vazio). Duas condições ao mesmo tempo: (cond1)*(cond2). Sem o 3º argumento, lista vazia dá #CALC!. No Google Planilhas: SEERRO(FILTER(intervalo; condição); se vazio).", "FILTER(what to show, condition, if empty). Two conditions at once: (cond1)*(cond2). Without the 3rd argument, an empty list gives #CALC!. In Google Sheets: IFERROR(FILTER(range, condition), if empty)."),
}

# ---------------------------------------------------------------------------------------------------
G_BLOQ = {**ESTOQUE, "F1": P("Repor", "Restock"), "F2": "=FILTRO(A2:A9;C2:C9<D2:D9)", "F4": P("ver depois", "check later")}
l_despejar = {
    "id": "despejar-e-como-resolver", "mundo": "08", "tipo": "licao", "minutos": 5, "quem": "tamia",
    "titulo": P("#DESPEJAR! e como resolver", "#SPILL! and how to fix it"),
    "seo": {"slug": "erro-despejar-spill-excel", "titulo": P("Erro #DESPEJAR! (#SPILL!) no Excel: o que é e como resolver (aula grátis)", "#SPILL! error in Excel: what it is and how to fix it (free lesson)"),
            "descricao": P("Entenda o erro #DESPEJAR! das matrizes dinâmicas, encontre a célula que bloqueia o resultado e resolva sem perder dados. Aula grátis de Excel com exercícios.",
                           "Understand the dynamic-array #SPILL! error, find the cell blocking the result and fix it without losing data. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("Deixei um lembrete \"ver depois\" na coluna F e, no dia seguinte, a lista de reposição tinha virado **#DESPEJAR!**. A fórmula estava certa!",
                 "I left a \"check later\" note in column F and, the next day, the restock list had turned into **#SPILL!**. The formula was right!"), quem="tamia",
               bancada=ver(G_BLOQ, 6, 9, destaque=["F2"])),
        cartao(P("O #DESPEJAR! quer dizer: **o resultado não cabe**. A fórmula em F2 precisa de 4 células (F2 a F5) e F4 está ocupada. Três saídas: apagar ou mudar de lugar o que está no caminho, mover a fórmula para um espaço livre, ou mudar a fórmula para devolver menos.",
                 "#SPILL! means: **the result doesn't fit**. The formula in F2 needs 4 cells (F2 to F5) and F4 is taken. Three ways out: delete or move what's in the way, move the formula to free space, or change the formula to return less."),
               titulo=P("O resultado não cabe", "The result doesn't fit"),
               termo=(P("Área de despejo", "Spill range"), P("As células que o resultado de uma matriz dinâmica precisa ocupar. Têm que estar vazias.", "The cells a dynamic array's result needs to fill. They must be empty."))),
    ],
    "exercicios": [
        banc(P("A lista em **F2** mostra #DESPEJAR!. Selecione a célula que está **bloqueando** o despejo.", "The list in **F2** shows #SPILL!. Select the cell that's **blocking** the spill."),
             grade(G_BLOQ, 6, 9, modo="apontar", resposta="F4", inicio="F2",
                   fbCerto=P("F4 tem o lembrete \"ver depois\". Apague ou mude de lugar e a lista volta.", "F4 holds the \"check later\" note. Delete it or move it and the list comes back."),
                   fbApontar={"F2": P("F2 é onde mora a fórmula (a âncora). O bloqueio está mais abaixo, no caminho do despejo.", "F2 is where the formula lives (the anchor). The block is further down, in the spill's path."),
                              "F3": P("F3 está vazia. Desça mais um pouco.", "F3 is empty. Go a little further down.")}),
             [P("O despejo vai de F2 para baixo.", "The spill goes from F2 downwards."),
              P("Procure a primeira célula com conteúdo no caminho.", "Look for the first cell with content in the way."),
              P("Exemplo resolvido: F3 vazia, **F4** com \"ver depois\".", "Worked example: F3 empty, **F4** with \"check later\".")],
             P("Achar o bloqueio é o primeiro passo; nunca é preciso mudar a fórmula para isso.", "Finding the block is the first step; you never need to change the formula for that."), quem="tamia"),
        esc(P("Qual destas **não** resolve o #DESPEJAR! sem perder nada?", "Which of these does **not** fix #SPILL! without losing anything?"), [
            op("Trocar a fórmula pelos valores, digitados à mão", "Replacing the formula with the values, typed by hand", True, "Isso some com o erro, mas a lista para de se atualizar: é trocar um aviso por um problema.", "That makes the error go away, but the list stops updating: it swaps a warning for a problem."),
            op("Mover o lembrete de F4 para outra coluna", "Moving the note from F4 to another column", False, "Resolve: o caminho fica livre e nada se perde.", "That fixes it: the path is clear and nothing is lost."),
            op("Escrever a fórmula numa coluna vazia", "Writing the formula in an empty column", False, "Resolve: o despejo cabe lá.", "That fixes it: the spill fits there.")],
            [P("Duas opções mantêm a fórmula viva; uma não.", "Two options keep the formula alive; one doesn't."),
             P("O que acontece com a lista amanhã, se o estoque mudar?", "What happens to the list tomorrow, if the stock changes?"),
             P("Exemplo resolvido: digitar os valores mata a atualização. **Não** resolve de verdade.", "Worked example: typing the values kills the updating. It **doesn't** really fix it.")],
            P("Abra espaço para o despejo; não desmonte a fórmula.", "Make room for the spill; don't dismantle the formula.")),
        num(P("A lista de reposição tem **4** produtos e começa em **F2**. Até que linha vai o despejo?", "The restock list has **4** products and starts at **F2**. Down to which row does the spill go?"), 5,
            [P("F2 é o primeiro.", "F2 is the first."),
             P("Mais três abaixo.", "Three more below."),
             P("Exemplo resolvido: F2, F3, F4, F5 → linha **5**.", "Worked example: F2, F3, F4, F5 → row **5**.")],
            P("Para saber se cabe, conte a partir da âncora.", "To know whether it fits, count from the anchor."),
            erros=[erro(6, "Com a âncora em F2, 4 resultados vão até F5.", "With the anchor in F2, 4 results go down to F5.")]),
    ],
    "diario": P("#DESPEJAR! = o resultado não cabe: algo ocupa a área de despejo. Libere o caminho ou mova a fórmula; não troque por valores digitados.", "#SPILL! = the result doesn't fit: something occupies the spill range. Clear the way or move the formula; don't swap it for typed values."),
}

# ---------------------------------------------------------------------------------------------------
d_arrays = {
    "id": "desafio-lista-de-reposicao", "mundo": "08", "tipo": "desafio", "minutos": 8, "quem": "hazel",
    "titulo": P("Desafio: a lista de reposição", "Challenge: the restock list"),
    "exercicios": [
        banc(P("O painel de segunda-feira, só com fórmulas que despejam. Em **F2**, as categorias sem repetição em ordem alfabética. Em **H2**, os produtos da categoria escrita em **J1** que estão **abaixo** do mínimo, em ordem alfabética, mostrando **Nada a repor** se não houver nenhum.",
                  "Monday's dashboard, only with formulas that spill. In **F2**, the categories without repeats in alphabetical order. In **H2**, the products in the category written in **J1** that are **below** the minimum, in alphabetical order, showing **Nothing to restock** if there are none."),
             grade({**ESTOQUE, "F1": CAT, "H1": P("Repor", "Restock"), "I1": CAT, "J1": SEM}, 10, 9, editaveis=["F2", "H2"],
                   solucao={"F2": "=CLASSIFICAR(ÚNICO(B2:B9))", "H2": P("=CLASSIFICAR(FILTRO(A2:A9;(C2:C9<D2:D9)*(B2:B9=J1);\"Nada a repor\"))", "=CLASSIFICAR(FILTRO(A2:A9;(C2:C9<D2:D9)*(B2:B9=J1);\"Nothing to restock\"))")},
                   confere=["F3:F4", "H3"], variacoes=[{"J1": RAI}, {"J1": P("Cogumelos", "Mushrooms")}], chips=["CLASSIFICAR(", "ÚNICO(", "FILTRO(", "*"]),
             [P("F2 é a fórmula da lição de ÚNICO. H2 é um FILTRO com duas condições e o 3º argumento, por dentro de um CLASSIFICAR.", "F2 is the formula from the UNIQUE lesson. H2 is a FILTER with two conditions and the 3rd argument, inside a SORT."),
              P("Condições: (C2:C9<D2:D9) e (B2:B9=J1), multiplicadas.", "Conditions: (C2:C9<D2:D9) and (B2:B9=J1), multiplied."),
              P("Exemplo resolvido: F2 = **=CLASSIFICAR(ÚNICO(B2:B9))**; H2 = **=CLASSIFICAR(FILTRO(A2:A9;(C2:C9<D2:D9)*(B2:B9=J1);\"Nada a repor\"))**.",
                "Worked example: F2 = **=SORT(UNIQUE(B2:B9))**; H2 = **=SORT(FILTER(A2:A9,(C2:C9<D2:D9)*(B2:B9=J1),\"Nothing to restock\"))**.")],
             P("Mudei a categoria em J1 para Raízes e para uma que não existe: a lista acompanhou e, no vazio, avisou com Nada a repor.", "I changed the category in J1 to Roots and to one that doesn't exist: the list kept up and, when empty, said Nothing to restock.")),
        esc(P("Por que essa lista é melhor do que o filtro que a Tâmia aplicava toda segunda?", "Why is this list better than the filter Tâmia applied every Monday?"), [
            op("Porque se refaz sozinha quando o estoque muda, e ninguém precisa lembrar de filtrar", "Because it redoes itself when the stock changes, and nobody needs to remember to filter", True, "Isso: a regra fica escrita na fórmula, e a lista nunca fica velha.", "Right: the rule is written in the formula, and the list never goes stale."),
            op("Porque é mais bonita", "Because it's prettier", False, "A aparência é a mesma; o ganho é que não depende de ninguém lembrar.", "It looks the same; the gain is that it doesn't depend on anyone remembering."),
            op("Porque apaga da planilha as linhas que não precisam de reposição, e o arquivo fica menor", "Because it deletes the rows that don't need restocking from the sheet, making the file smaller", False, "FILTRO não apaga nada dos dados originais.", "FILTER deletes nothing from the original data.")],
            [P("O que acontece se o estoque mudar na terça?", "What happens if the stock changes on Tuesday?"),
             P("Quem precisa fazer alguma coisa para a lista atualizar?", "Who needs to do anything for the list to update?"),
             P("Exemplo resolvido: ninguém. A fórmula **se refaz sozinha**.", "Worked example: nobody. The formula **redoes itself**.")],
            P("Regra escrita em fórmula não esquece.", "A rule written in a formula doesn't forget.")),
    ],
}

LICOES = [l_varios, l_unico, l_filtro, l_despejar]
DESAFIO = d_arrays

"""Mundo 06 · Criteria: CONT.SE, SOMASE, SOMASES e CONT.SES, critérios com comparação e curingas."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, grade, ver, tab, NOZ, AVE

COR = "#2E7D7A"
TEMA = (P("Critérios", "Criteria"),
        P("O livro de vendas do armazém cresceu e a Hazel quer saber quanto vendeu cada categoria em cada mês. Em vez de filtrar e somar à mão, você ensina a planilha a somar e contar só o que obedece a uma regra.",
          "The warehouse sales book has grown and Hazel wants to know how much each category sold each month. Instead of filtering and adding by hand, you teach the spreadsheet to sum and count only what follows a rule."))

MES, CAT, PROD, VALOR = P("Mês", "Month"), P("Categoria", "Category"), P("Produto", "Product"), P("Valor", "Amount")
SEM, FRU, RAI = P("Sementes", "Seeds"), P("Frutas", "Fruit"), P("Raízes", "Roots")
JAN, FEV, MAR = P("Jan", "Jan"), P("Fev", "Feb"), P("Mar", "Mar")
AMO, MAC, CEN = P("Amoras", "Blackberries"), P("Maçãs", "Apples"), P("Cenouras", "Carrots")
VENDAS = [[JAN, SEM, NOZ, 120], [JAN, FRU, AMO, 45], [JAN, SEM, AVE, 80], [FEV, FRU, MAC, 60], [FEV, SEM, NOZ, 150],
          [FEV, RAI, CEN, 30], [MAR, SEM, NOZ, 90], [MAR, FRU, AMO, 75], [MAR, RAI, CEN, 40]]
G_VENDAS = tab([MES, CAT, PROD, VALOR], *VENDAS)  # A1:D10
FMT = {"D": "moeda"}
RESUMO_CAT = {"F1": CAT, "F2": SEM, "F3": FRU, "F4": RAI}

# ---------------------------------------------------------------------------------------------------
l_contse = {
    "id": "cont-se", "mundo": "06", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("CONT.SE: contar com condição", "COUNTIF: counting with a condition"),
    "seo": {"slug": "cont-se-excel", "titulo": P("CONT.SE no Excel: como contar com condição (aula grátis)", "COUNTIF in Excel: how to count with a condition (free lesson)"),
            "descricao": P("Aprenda a usar CONT.SE para contar quantas vezes um item aparece numa lista do Excel, com exercícios grátis numa planilha de verdade.",
                           "Learn to use COUNTIF to count how many times an item appears in an Excel list, with free exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("Este é o livro de vendas do primeiro trimestre. Pergunta simples: quantas vendas foram de **Sementes**? Contar com o dedo funciona com 9 linhas. Com 900, não.",
                 "This is the sales book for the first quarter. Simple question: how many sales were **Seeds**? Counting with your finger works with 9 rows. With 900, it doesn't."), quem="hazel",
               bancada=ver(G_VENDAS, 4, 10, formatos=FMT)),
        cartao(P("**CONT.SE(intervalo; critério)** conta as células do intervalo que obedecem ao critério. **=CONT.SE(B2:B10;\"Sementes\")** olha a coluna de categorias e conta as que dizem Sementes: **4**.",
                 "**COUNTIF(range, criterion)** counts the cells in the range that meet the criterion. **=COUNTIF(B2:B10,\"Seeds\")** looks at the category column and counts those that say Seeds: **4**."),
               titulo=P("Contar só o que interessa", "Count only what matters"), formula="=CONT.SE(B2:B10;\"Sementes\")",
               termo=(P("Critério", "Criterion"), P("A regra que decide se uma célula entra na conta: um texto, um número ou uma comparação como \">100\".", "The rule that decides whether a cell counts: a text, a number or a comparison such as \">100\"."))),
        cartao(P("Melhor ainda: em vez de escrever \"Sementes\" dentro da fórmula, aponte para uma célula que tem o nome. **=CONT.SE($B$2:$B$10;F2)** pode ser copiada para baixo e conta cada categoria da lista. O intervalo fica preso com $; o critério anda.",
                 "Even better: instead of writing \"Seeds\" inside the formula, point to a cell that holds the name. **=COUNTIF($B$2:$B$10,F2)** can be copied down and counts each category in the list. The range is locked with $; the criterion moves."), quem="hazel",
               titulo=P("Critério numa célula", "The criterion in a cell"), formula="=CONT.SE($B$2:$B$10;F2)"),
    ],
    "exercicios": [
        num(P("No livro de vendas, quanto dá **=CONT.SE(B2:B10;\"Frutas\")**?", "In the sales book, what does **=COUNTIF(B2:B10,\"Fruit\")** give?"), 3,
            [P("Olhe só a coluna B, de categorias.", "Look only at column B, the categories."),
             P("Conte as linhas que dizem Frutas.", "Count the rows that say Fruit."),
             P("Exemplo resolvido: Amoras (jan), Maçãs (fev), Amoras (mar) → **3**.", "Worked example: Blackberries (Jan), Apples (Feb), Blackberries (Mar) → **3**.")],
            P("CONT.SE devolve quantas células batem, não a soma delas.", "COUNTIF returns how many cells match, not their sum."),
            erros=[erro(180, "180 é a soma dos valores das frutas. CONT.SE conta linhas.", "180 is the sum of the fruit amounts. COUNTIF counts rows.")],
            bancada=ver(G_VENDAS, 4, 10, formatos=FMT)),
        banc(P("Em **G2**, quantas vendas teve a categoria de **F2**. Prenda o intervalo e copie até **G4**.", "In **G2**, how many sales the category in **F2** had. Lock the range and copy down to **G4**."),
             grade({**G_VENDAS, **RESUMO_CAT, "G1": P("Vendas", "Sales")}, 7, 10, editaveis=["G2:G4"], solucao={"G2": "=CONT.SE($B$2:$B$10;F2)"}, preencher="G2:G4",
                   variacoes=[{"B3": SEM}], formatos=FMT, chips=["CONT.SE(", "$"], exige={"funcao": "COUNTIF"},
                   erros=[{"formula": "=CONT.SE(B2:B10;F2)", "fb": P("A primeira está certa, mas ao copiar o intervalo desceu (B3:B11). Prenda com $B$2:$B$10.", "The first one is right, but when copied the range moved down (B3:B11). Lock it with $B$2:$B$10.")}]),
             [P("Intervalo: as categorias, B2:B10. Critério: a categoria de F2.", "Range: the categories, B2:B10. Criterion: the category in F2."),
              P("O intervalo é o mesmo para todas as linhas: prenda com $.", "The range is the same for every row: lock it with $."),
              P("Exemplo resolvido: G2 = **=CONT.SE($B$2:$B$10;F2)**, copiada até G4.", "Worked example: G2 = **=COUNTIF($B$2:$B$10,F2)**, copied down to G4.")],
             P("4 + 3 + 2 = 9: todas as vendas foram contadas uma vez. Testei trocando a categoria de uma venda.", "4 + 3 + 2 = 9: every sale was counted once. I tested it by changing one sale's category."),
             previsao=prev(P("Se a fórmula de G2 for copiada **sem** $, o que G4 vai usar como intervalo?", "If G2's formula is copied **without** $, what range will G4 use?"),
                           [P("B2:B10", "B2:B10"), P("B4:B12", "B4:B12"), P("F4:F12", "F4:F12")], 1,
                           P("Sem $, o intervalo desce duas linhas junto com a fórmula e perde as primeiras vendas.", "Without $, the range moves down two rows with the formula and loses the first sales."))),
        esc(P("Para que serve **=CONT.SE(C2:C10;C2)>1** ao lado de cada linha?", "What is **=COUNTIF(C2:C10,C2)>1** next to each row for?"), [
            op("Marcar com VERDADEIRO os produtos que aparecem mais de uma vez", "Mark with TRUE the products that appear more than once", True, "Isso: conta quantas vezes o produto da linha aparece; mais de 1 é repetido.", "Right: it counts how many times the row's product appears; more than 1 means repeated."),
            op("Somar o valor do produto", "Add up the product's amount", False, "CONT.SE conta; para somar seria SOMASE.", "COUNTIF counts; summing would be SUMIF."),
            op("Contar quantas vendas da coluna C passam de 1 real de valor", "Count how many of the sales in column C are above 1 in value", False, "O critério é o nome do produto em C2, não um valor.", "The criterion is the product name in C2, not an amount.")],
            [P("O critério é a própria célula C2.", "The criterion is cell C2 itself."),
             P("CONT.SE devolve quantas vezes aparece; >1 compara.", "COUNTIF returns how many times it appears; >1 compares."),
             P("Exemplo resolvido: Nozes aparece 3 vezes → 3>1 → **VERDADEIRO**: é repetido.", "Worked example: Walnuts appears 3 times → 3>1 → **TRUE**: it's repeated.")],
            P("CONT.SE com a própria célula é o detector de repetidos mais usado.", "COUNTIF with the cell itself is the most common duplicate detector.")),
    ],
    "diario": P("CONT.SE(intervalo; critério) conta as células que batem. Critério numa célula + intervalo preso com $ = uma fórmula para a lista toda.", "COUNTIF(range, criterion) counts the matching cells. Criterion in a cell + range locked with $ = one formula for the whole list."),
}

# ---------------------------------------------------------------------------------------------------
l_somase = {
    "id": "somase", "mundo": "06", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("SOMASE: somar com condição", "SUMIF: summing with a condition"),
    "seo": {"slug": "somase-excel", "titulo": P("SOMASE no Excel: somar com condição, passo a passo (aula grátis)", "SUMIF in Excel: summing with a condition, step by step (free lesson)"),
            "descricao": P("Aprenda a usar SOMASE para somar valores por categoria no Excel sem filtrar à mão, com exercícios grátis numa planilha de verdade.",
                           "Learn to use SUMIF to total amounts by category in Excel without filtering by hand, with free exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("Contar já sei. Agora quero o **total vendido** de cada categoria. A Tâmia filtrou Sementes, selecionou os valores e escreveu 440 numa célula. No dia seguinte entrou uma venda nova e o 440 ficou velho.",
                 "I can count now. Next I want the **total sold** for each category. Tâmia filtered Seeds, selected the amounts and typed 440 into a cell. The next day a new sale came in and the 440 went stale."), quem="tamia"),
        cartao(P("**SOMASE(onde olhar; critério; o que somar)**. **=SOMASE(B2:B10;\"Sementes\";D2:D10)** olha as categorias e, em cada linha que diz Sementes, soma o valor da coluna D. Os dois intervalos têm o mesmo tamanho: andam lado a lado.",
                 "**SUMIF(where to look, criterion, what to sum)**. **=SUMIF(B2:B10,\"Seeds\",D2:D10)** looks at the categories and, on each row that says Seeds, adds the amount in column D. The two ranges are the same size: they move side by side."),
               titulo=P("Olhar numa coluna, somar em outra", "Look in one column, sum another"), formula="=SOMASE(B2:B10;\"Sementes\";D2:D10)",
               bancada=ver(G_VENDAS, 4, 10, formatos=FMT, destaque=["B2", "D2", "B4", "D4", "B6", "D6", "B8", "D8"])),
        cartao(P("Se o terceiro argumento ficar de fora, SOMASE soma o próprio intervalo do critério. Serve para **=SOMASE(D2:D10;\">100\")**: soma só as vendas acima de 100.",
                 "If the third argument is left out, SUMIF sums the criterion range itself. That works for **=SUMIF(D2:D10,\">100\")**: it adds only the sales above 100."),
               titulo=P("Sem o terceiro argumento", "Without the third argument")),
    ],
    "exercicios": [
        esc(P("Em **=SOMASE(B2:B10;F2;D2:D10)**, o que é o **D2:D10**?", "In **=SUMIF(B2:B10,F2,D2:D10)**, what is **D2:D10**?"), [
            op("Os valores que serão somados", "The amounts that will be added", True, "Isso: SOMASE olha em B, testa com F2 e soma em D.", "Right: SUMIF looks in B, tests against F2 and sums in D."),
            op("O lugar onde o critério é procurado", "Where the criterion is searched for", False, "Esse é o primeiro argumento, B2:B10.", "That's the first argument, B2:B10."),
            op("O critério", "The criterion", False, "O critério é o do meio, F2.", "The criterion is the middle one, F2.")],
            [P("Leia na ordem: onde olhar; o que procurar; o que somar.", "Read in order: where to look; what to look for; what to sum."),
             P("O terceiro é o que vira número no resultado.", "The third one is what becomes the number in the result."),
             P("Exemplo resolvido: B2:B10 = onde olhar; F2 = o que procurar; **D2:D10 = o que somar**.", "Worked example: B2:B10 = where to look; F2 = what to look for; **D2:D10 = what to sum**.")],
            P("SOMASE(onde olhar; critério; o que somar).", "SUMIF(where to look, criterion, what to sum).")),
        banc(P("Em **G2**, o total vendido da categoria de **F2**, e copie até **G4**. Não digite o nome da categoria na fórmula: aponte para F2.", "In **G2**, the total sold for the category in **F2**, then copy down to **G4**. Don't type the category name in the formula: point to F2."),
             grade({**G_VENDAS, **RESUMO_CAT, "G1": P("Total", "Total")}, 7, 10, editaveis=["G2:G4"], solucao={"G2": "=SOMASE($B$2:$B$10;F2;$D$2:$D$10)"}, preencher="G2:G4",
                   variacoes=[{"D5": 600}, {"B7": SEM}], formatos={**FMT, "G": "moeda"}, chips=["SOMASE(", "$"], exige={"funcao": "SUMIF"},
                   erros=[{"formula": "=SOMASE($B$2:$B$10;F2)", "fb": P("Sem o terceiro argumento, SOMASE tenta somar as categorias (texto) e dá 0. Acrescente o que somar: $D$2:$D$10.", "Without the third argument, SUMIF tries to sum the categories (text) and gets 0. Add what to sum: $D$2:$D$10.")},
                          {"formula": "=SOMASE(B2:B10;F2;D2:D10)", "fb": P("A primeira linha está certa, mas copiada os intervalos descem. Prenda os dois com $.", "The first row is right, but when copied the ranges move down. Lock both with $.")}]),
             [P("Onde olhar: as categorias. O que somar: os valores.", "Where to look: the categories. What to sum: the amounts."),
              P("Os dois intervalos ficam presos com $; F2 anda.", "Both ranges are locked with $; F2 moves."),
              P("Exemplo resolvido: G2 = **=SOMASE($B$2:$B$10;F2;$D$2:$D$10)**, copiada até G4.", "Worked example: G2 = **=SUMIF($B$2:$B$10,F2,$D$2:$D$10)**, copied down to G4.")],
             P("440 + 180 + 70 = 690, o total do livro. Testei mudando um valor e uma categoria.", "440 + 180 + 70 = 690, the book's total. I tested it by changing an amount and a category.")),
        num(P("Quanto dá **=SOMASE(D2:D10;\">100\")** no livro de vendas?", "What does **=SUMIF(D2:D10,\">100\")** give in the sales book?"), 270,
            [P("Sem terceiro argumento, soma o próprio D2:D10.", "With no third argument, it sums D2:D10 itself."),
             P("Quais vendas passam de 100? Cuidado: 100 não passa de 100.", "Which sales are above 100? Careful: 100 isn't above 100."),
             P("Exemplo resolvido: 120 + 150 = **270**.", "Worked example: 120 + 150 = **270**.")],
            P("\">100\" é estritamente maior; para incluir o 100, \">=100\".", "\">100\" means strictly greater; to include 100, \">=100\"."),
            erros=[erro(2, "2 é quantas vendas passam de 100 (isso seria CONT.SE). SOMASE soma os valores.", "2 is how many sales are above 100 (that would be COUNTIF). SUMIF adds the amounts.")],
            unidade=P("R$", "$"), bancada=ver(G_VENDAS, 4, 10, formatos=FMT)),
    ],
    "diario": P("SOMASE(onde olhar; critério; o que somar). Os dois intervalos com o mesmo tamanho e presos com $ quando a fórmula for copiada.", "SUMIF(where to look, criterion, what to sum). Both ranges the same size and locked with $ when the formula is copied."),
}

# ---------------------------------------------------------------------------------------------------
G_CRUZADA = {**G_VENDAS, "F1": P("Cat. \\ mês", "Cat. \\ month"), "G1": JAN, "H1": FEV, "I1": MAR, "F2": SEM, "F3": FRU, "F4": RAI}
l_somases = {
    "id": "somases-e-cont-ses", "mundo": "06", "tipo": "licao", "minutos": 7, "quem": "hazel",
    "titulo": P("SOMASES e CONT.SES: vários critérios", "SUMIFS and COUNTIFS: several criteria"),
    "seo": {"slug": "somases-cont-ses-excel", "titulo": P("SOMASES e CONT.SES no Excel: somar com vários critérios (aula grátis)", "SUMIFS and COUNTIFS in Excel: summing with several criteria (free lesson)"),
            "descricao": P("Monte uma tabela de vendas por categoria e por mês com SOMASES e referências mistas. Aula grátis do Excel com exercícios numa planilha de verdade.",
                           "Build a table of sales by category and month with SUMIFS and mixed references. Free Excel lesson with exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("A pergunta de verdade tem duas condições: quanto vendemos de Sementes **em fevereiro**? SOMASE só aceita uma. Para várias, existe a irmã com S no fim.",
                 "The real question has two conditions: how much did we sell of Seeds **in February**? SUMIF accepts only one. For several, there's its sister with an S at the end."), quem="hazel"),
        cartao(P("**SOMASES(o que somar; onde olhar 1; critério 1; onde olhar 2; critério 2; …)**. Atenção: aqui o que somar vem **primeiro**. **=SOMASES(D2:D10;B2:B10;\"Sementes\";A2:A10;\"Fev\")** dá **150**. Uma linha só entra se obedecer a todos os critérios.",
                 "**SUMIFS(what to sum, where to look 1, criterion 1, where to look 2, criterion 2, …)**. Note: here what to sum comes **first**. **=SUMIFS(D2:D10,B2:B10,\"Seeds\",A2:A10,\"Feb\")** gives **150**. A row only counts if it meets every criterion."),
               titulo=P("Todos os critérios ao mesmo tempo", "All the criteria at once"), formula="=SOMASES(D2:D10;B2:B10;\"Sementes\";A2:A10;\"Fev\")"),
        cartao(P("A tabela cruzada: categorias descendo em F, meses atravessando na linha 1. Uma fórmula só, com **referências mistas**: **$F2** prende a coluna da categoria e **G$1** prende a linha do mês. Copiada para a tabela toda, cada célula acha o seu par.",
                 "The cross table: categories going down in F, months going across in row 1. A single formula, with **mixed references**: **$F2** locks the category's column and **G$1** locks the month's row. Copied across the whole table, each cell finds its own pair."),
               titulo=P("Uma fórmula para a tabela inteira", "One formula for the whole table"), formula="=SOMASES($D$2:$D$10;$B$2:$B$10;$F2;$A$2:$A$10;G$1)",
               bancada=ver(G_CRUZADA, 9, 10, formatos=FMT, destaque=["F2", "G1"])),
    ],
    "exercicios": [
        esc(P("Qual é a diferença de ordem entre SOMASE e SOMASES?", "What's the difference in order between SUMIF and SUMIFS?"), [
            op("Em SOMASES o intervalo a somar vem primeiro; em SOMASE, por último", "In SUMIFS the range to sum comes first; in SUMIF, last", True, "Isso, e é a pegadinha mais comum entre as duas.", "Right, and it's the most common trap between the two."),
            op("Não há diferença: nas duas o intervalo a somar vem logo no começo", "There's no difference: in both, the range to sum comes first", False, "Há: em SOMASES o que somar abre a lista, porque os pares de critério podem ser muitos.", "There is: in SUMIFS what to sum opens the list, because there can be many criterion pairs."),
            op("SOMASES não precisa do intervalo a somar", "SUMIFS doesn't need the range to sum", False, "Precisa, e ele é o primeiro argumento.", "It does, and it's the first argument.")],
            [P("Compare as duas fórmulas dos cartões.", "Compare the two formulas on the cards."),
             P("SOMASE termina com D2:D10; SOMASES começa com D2:D10.", "SUMIF ends with D2:D10; SUMIFS starts with D2:D10."),
             P("Exemplo resolvido: SOMASES(**D2:D10**; B2:B10; …) × SOMASE(B2:B10; …; **D2:D10**).", "Worked example: SUMIFS(**D2:D10**, B2:B10, …) × SUMIF(B2:B10, …, **D2:D10**).")],
            P("SOMASES: o que somar primeiro, depois os pares (onde olhar; critério).", "SUMIFS: what to sum first, then the pairs (where to look, criterion).")),
        banc(P("Preencha a tabela de **G2:I4** com o total de cada categoria (coluna F) em cada mês (linha 1). Escreva uma fórmula em **G2** e copie para a tabela toda.", "Fill the table **G2:I4** with each category's total (column F) in each month (row 1). Write one formula in **G2** and copy it across the whole table."),
             grade(G_CRUZADA, 9, 10, editaveis=["G2:I4"], solucao={"G2": "=SOMASES($D$2:$D$10;$B$2:$B$10;$F2;$A$2:$A$10;G$1)"}, preencher="G2:I4",
                   variacoes=[{"D3": 10}, {"A4": FEV}], formatos={**FMT, "G": "moeda", "H": "moeda", "I": "moeda"}, chips=["SOMASES(", "$"], exige={"funcao": "SUMIFS"},
                   erros=[{"formula": "=SOMASES($D$2:$D$10;$B$2:$B$10;F2;$A$2:$A$10;G1)", "fb": P("A primeira célula está certa, mas copiada para o lado o critério da categoria anda para G, e para baixo o mês desce. Use $F2 e G$1.", "The first cell is right, but copied sideways the category criterion moves to G, and copied down the month moves down. Use $F2 and G$1.")}]),
             [P("O que somar: valores. Critério 1: categoria (F). Critério 2: mês (linha 1).", "What to sum: amounts. Criterion 1: category (F). Criterion 2: month (row 1)."),
              P("A categoria está sempre na coluna F: $F2. O mês está sempre na linha 1: G$1.", "The category is always in column F: $F2. The month is always in row 1: G$1."),
              P("Exemplo resolvido: G2 = **=SOMASES($D$2:$D$10;$B$2:$B$10;$F2;$A$2:$A$10;G$1)**, copiada até I4.", "Worked example: G2 = **=SUMIFS($D$2:$D$10,$B$2:$B$10,$F2,$A$2:$A$10,G$1)**, copied to I4.")],
             P("Nove células, uma fórmula. Testei mudando um valor e o mês de uma venda: a tabela acompanha.", "Nine cells, one formula. I tested it by changing an amount and a sale's month: the table keeps up."),
             previsao=prev(P("Quanto deve aparecer em **Sementes × Fev**?", "What should appear in **Seeds × Feb**?"),
                           [P("150", "150"), P("440", "440"), P("240", "240")], 0,
                           P("Só uma venda é de Sementes em fevereiro: Nozes, 150. 440 é Sementes no trimestre; 240, fevereiro inteiro.", "Only one sale is Seeds in February: Walnuts, 150. 440 is Seeds for the quarter; 240, all of February."))),
        num(P("Quanto dá **=CONT.SES(B2:B10;\"Frutas\";D2:D10;\">50\")**?", "What does **=COUNTIFS(B2:B10,\"Fruit\",D2:D10,\">50\")** give?"), 2,
            [P("Precisa ser Fruta **e** ter valor acima de 50.", "It must be Fruit **and** have an amount above 50."),
             P("As frutas são 45, 60 e 75.", "The fruit sales are 45, 60 and 75."),
             P("Exemplo resolvido: 60 e 75 passam; 45 não → **2**.", "Worked example: 60 and 75 pass; 45 doesn't → **2**.")],
            P("CONT.SES conta as linhas que obedecem a todos os critérios.", "COUNTIFS counts the rows that meet every criterion."),
            erros=[erro(3, "3 são todas as frutas. Falta o segundo critério: valor acima de 50.", "3 is all the fruit. The second criterion is missing: amount above 50."),
                   erro(135, "135 é a soma (60 + 75). CONT.SES conta.", "135 is the sum (60 + 75). COUNTIFS counts.")],
            bancada=ver(G_VENDAS, 4, 10, formatos=FMT)),
    ],
    "diario": P("SOMASES(o que somar; onde 1; critério 1; onde 2; critério 2). CONT.SES igual, sem o que somar. Tabela cruzada: $F2 e G$1.", "SUMIFS(what to sum, where 1, criterion 1, where 2, criterion 2). COUNTIFS the same, without what to sum. Cross table: $F2 and G$1."),
}

# ---------------------------------------------------------------------------------------------------
G_CRIT = {**G_VENDAS, "F1": P("Mínimo", "Minimum"), "G1": 80, "F2": P("Vendas ≥ mínimo", "Sales ≥ minimum"), "F3": P("Total ≥ mínimo", "Total ≥ minimum"), "F4": P("Produtos com N…", "Products with W…")}
l_curingas = {
    "id": "criterios-e-curingas", "mundo": "06", "tipo": "licao", "minutos": 7, "quem": "hazel",
    "titulo": P("Critérios com > e curingas", "Criteria with > and wildcards"),
    "seo": {"slug": "criterios-curingas-excel-cont-se", "titulo": P("Critérios no CONT.SE e SOMASE: maior que, diferente e curinga * (aula grátis)", "Criteria in COUNTIF and SUMIF: greater than, not equal and the * wildcard (free lesson)"),
            "descricao": P("Aprenda a escrever critérios com >, <>, & e curingas * e ? no CONT.SE, SOMASE e SOMASES do Excel, com exercícios grátis.",
                           "Learn to write criteria with >, <>, & and the * and ? wildcards in Excel's COUNTIF, SUMIF and SUMIFS, with free exercises.")},
    "cartoes": [
        cartao(P("Um critério pode ser mais que um nome. **\">100\"** (maior que 100), **\"<>Frutas\"** (tudo menos Frutas), **\"Noz*\"** (começa com Noz). O * vale qualquer sequência de caracteres e o ? vale um caractere só.",
                 "A criterion can be more than a name. **\">100\"** (greater than 100), **\"<>Fruit\"** (everything except Fruit), **\"Wal*\"** (starts with Wal). The * stands for any run of characters and the ? for a single character."),
               titulo=P("O critério é um pequeno texto", "The criterion is a little text"),
               termo=(P("Curinga", "Wildcard"), P("Sinal que vale por outros caracteres num critério: * qualquer quantidade, ? exatamente um.", "A symbol that stands for other characters in a criterion: * any number, ? exactly one."))),
        cartao(P("A armadilha: o mínimo está numa célula, a **G1**. A Tâmia escreveu **\">G1\"**, e a planilha procurou o texto G1, não o número. A comparação vai entre aspas e a célula fica de fora, colada com &: **\">=\"&G1**.",
                 "The trap: the minimum is in a cell, **G1**. Tâmia wrote **\">G1\"**, and the spreadsheet looked for the text G1, not the number. The comparison goes in quotes and the cell stays outside, glued with &: **\">=\"&G1**."), quem="tamia",
               titulo=P("Aspas no sinal, & na célula", "Quotes on the sign, & on the cell"), formula="=CONT.SE(D2:D10;\">=\"&G1)"),
    ],
    "exercicios": [
        esc(P("Qual critério conta as vendas **maiores ou iguais** ao valor de **G1**?", "Which criterion counts the sales **greater than or equal** to the value in **G1**?"), [
            op("\">=\"&G1", "\">=\"&G1", True, "Isso: o sinal é texto entre aspas e o número vem da célula.", "Right: the sign is text in quotes and the number comes from the cell."),
            op("\">=G1\"", "\">=G1\"", False, "Tudo entre aspas vira texto: a planilha compara com as letras G1.", "Everything in quotes becomes text: the spreadsheet compares with the letters G1."),
            op(">=G1", ">=G1", False, "Sem aspas, o sinal solto quebra a fórmula.", "Without quotes, the loose sign breaks the formula.")],
            [P("O que é fixo (o sinal) vai entre aspas.", "What's fixed (the sign) goes in quotes."),
             P("O que vem de uma célula é colado com &.", "What comes from a cell is glued with &."),
             P("Exemplo resolvido: **\">=\"&G1** vira \">=80\" quando G1 tem 80.", "Worked example: **\">=\"&G1** becomes \">=80\" when G1 holds 80.")],
            P("Critério com célula: \"sinal\"&célula.", "Criterion with a cell: \"sign\"&cell.")),
        banc(P("Com o mínimo em **G1**: em **G2**, quantas vendas têm valor **maior ou igual** ao mínimo; em **G3**, a soma dessas vendas.", "With the minimum in **G1**: in **G2**, how many sales have an amount **greater than or equal** to the minimum; in **G3**, the sum of those sales."),
             grade(G_CRIT, 7, 10, editaveis=["G2", "G3"], solucao={"G2": "=CONT.SE(D2:D10;\">=\"&G1)", "G3": "=SOMASE(D2:D10;\">=\"&G1)"},
                   variacoes=[{"G1": 100}, {"G1": 40}], formatos={**FMT, "G3": "moeda"}, chips=["CONT.SE(", "SOMASE(", "\">=\"", "&"],
                   erros=[{"formula": "=CONT.SE(D2:D10;\">=G1\")", "fb": P("Com G1 dentro das aspas, a planilha procura o texto G1. Feche as aspas antes e cole a célula: \">=\"&G1.", "With G1 inside the quotes, the spreadsheet looks for the text G1. Close the quotes first and glue the cell: \">=\"&G1.")},
                          {"formula": "=CONT.SE(D2:D10;\">=80\")", "fb": P("Dá certo hoje, mas o 80 está digitado. Se o mínimo mudar em G1, a conta não acompanha: use \">=\"&G1.", "It works today, but the 80 is typed in. If the minimum in G1 changes, the count won't follow: use \">=\"&G1.")}]),
             [P("Intervalo: os valores em D2:D10. Critério: \">=\" colado com G1.", "Range: the amounts in D2:D10. Criterion: \">=\" glued to G1."),
              P("G3 é a mesma ideia com SOMASE, sem terceiro argumento.", "G3 is the same idea with SUMIF, with no third argument."),
              P("Exemplo resolvido: G2 = **=CONT.SE(D2:D10;\">=\"&G1)**; G3 = **=SOMASE(D2:D10;\">=\"&G1)**.", "Worked example: G2 = **=COUNTIF(D2:D10,\">=\"&G1)**; G3 = **=SUMIF(D2:D10,\">=\"&G1)**.")],
             P("Mudei o mínimo para 100 e para 40 e as duas acompanharam.", "I changed the minimum to 100 and to 40 and both kept up."),
             previsao=prev(P("Com mínimo **80**, quantas vendas entram? (valores: 120, 45, 80, 60, 150, 30, 90, 75, 40)", "With a minimum of **80**, how many sales count? (amounts: 120, 45, 80, 60, 150, 30, 90, 75, 40)"),
                           [P("3", "3"), P("4", "4"), P("5", "5")], 1,
                           P("120, 80, 150 e 90: o 80 entra porque é maior **ou igual**.", "120, 80, 150 and 90: the 80 counts because it's greater **or equal**."))),
        banc(P("Em **G4**, quanto somam as vendas de produtos que **começam com N** (Nozes, e qualquer outro que comece com N no futuro). Use um curinga.", "In **G4**, the total of the sales of products that **start with W** (Walnuts, and any other starting with W in the future). Use a wildcard."),
             grade(G_CRIT, 7, 10, editaveis=["G4"], solucao={"G4": P("=SOMASE(C2:C10;\"N*\";D2:D10)", "=SOMASE(C2:C10;\"W*\";D2:D10)")}, variacoes=[{"D8": 10}], formatos={**FMT, "G4": "moeda"}, chips=["SOMASE(", "*"],
                   erros=[{"formula": P("=SOMASE(C2:C10;\"N\";D2:D10)", "=SOMASE(C2:C10;\"W\";D2:D10)"), "fb": P("Sem o *, o critério procura um produto chamado só \"N\". O * diz: N e depois qualquer coisa.", "Without the *, the criterion looks for a product called just \"W\". The * says: W and then anything.")}]),
             [P("Onde olhar: os produtos (C). O que somar: os valores (D).", "Where to look: the products (C). What to sum: the amounts (D)."),
              P("Começa com N: \"N*\".", "Starts with W: \"W*\"."),
              P("Exemplo resolvido: **=SOMASE(C2:C10;\"N*\";D2:D10)** = 120 + 150 + 90 = 360.", "Worked example: **=SUMIF(C2:C10,\"W*\",D2:D10)** = 120 + 150 + 90 = 360.")],
             P("Curinga não diferencia maiúsculas de minúsculas: \"n*\" daria o mesmo.", "Wildcards ignore case: \"w*\" would give the same.")),
    ],
    "diario": P("Critérios: \">100\", \"<>Frutas\", \"N*\" (* qualquer coisa, ? um caractere). Com célula: \">=\"&G1, sinal entre aspas e célula colada com &.", "Criteria: \">100\", \"<>Fruit\", \"W*\" (* anything, ? one character). With a cell: \">=\"&G1, sign in quotes and cell glued with &."),
}

# ---------------------------------------------------------------------------------------------------
G_D6 = {**tab([MES, CAT, PROD, VALOR], *VENDAS, [MAR, SEM, AVE, 110], [JAN, RAI, CEN, 25]),
        "F1": CAT, "G1": P("Vendas", "Sales"), "H1": P("Total", "Total"), "I1": P("Total Mar", "Mar total"), "F2": SEM, "F3": FRU, "F4": RAI, "I6": MAR}
d_criteria = {
    "id": "desafio-receita-por-categoria", "mundo": "06", "tipo": "desafio", "minutos": 8, "quem": "hazel",
    "titulo": P("Desafio: a receita por categoria", "Challenge: revenue by category"),
    "exercicios": [
        banc(P("O livro ganhou duas vendas novas. Monte o resumo para cada categoria da coluna F: em **G**, quantas vendas; em **H**, o total; em **I**, o total só do mês que está em **I6** (hoje, Mar). Escreva na linha 2 e copie até a 4.",
                  "The book got two new sales. Build the summary for each category in column F: in **G**, how many sales; in **H**, the total; in **I**, the total only for the month in **I6** (today, Mar). Write on row 2 and copy down to row 4."),
             grade(G_D6, 9, 12, editaveis=["G2:G4", "H2:H4", "I2:I4"],
                   solucao={"G2": "=CONT.SE($B$2:$B$12;F2)", "H2": "=SOMASE($B$2:$B$12;F2;$D$2:$D$12)", "I2": "=SOMASES($D$2:$D$12;$B$2:$B$12;F2;$A$2:$A$12;$I$6)"},
                   preencher=["G2:G4", "H2:H4", "I2:I4"], variacoes=[{"I6": JAN}, {"D11": 1}], formatos={**FMT, "H": "moeda", "I": "moeda"}, chips=["CONT.SE(", "SOMASE(", "SOMASES(", "$"]),
             [P("G: CONT.SE nas categorias. H: SOMASE nas categorias, somando os valores.", "G: COUNTIF on the categories. H: SUMIF on the categories, summing the amounts."),
              P("I: SOMASES com dois critérios, a categoria (F2) e o mês ($I$6, preso). Todos os intervalos com $ e indo até a linha 12.", "I: SUMIFS with two criteria, the category (F2) and the month ($I$6, locked). Every range with $ and going down to row 12."),
              P("Exemplo resolvido: G2 = **=CONT.SE($B$2:$B$12;F2)**; H2 = **=SOMASE($B$2:$B$12;F2;$D$2:$D$12)**; I2 = **=SOMASES($D$2:$D$12;$B$2:$B$12;F2;$A$2:$A$12;$I$6)**.",
                "Worked example: G2 = **=COUNTIF($B$2:$B$12,F2)**; H2 = **=SUMIF($B$2:$B$12,F2,$D$2:$D$12)**; I2 = **=SUMIFS($D$2:$D$12,$B$2:$B$12,F2,$A$2:$A$12,$I$6)**.")],
             P("Troque o mês em I6 e a coluna inteira se refaz. É o tipo de resumo que antes custava uma tarde de filtros.", "Change the month in I6 and the whole column redoes itself. It's the kind of summary that used to cost an afternoon of filters.")),
        esc(P("A Tâmia somou as três categorias da coluna H e o total deu **menos** que a soma da coluna D. Qual a causa mais provável?", "Tâmia added the three categories in column H and the total came out **less** than the sum of column D. What's the most likely cause?"), [
            op("Alguma venda tem uma categoria escrita diferente (\"Semente\", \"Frutas \") e não bateu com nenhum critério", "Some sale has a category spelt differently (\"Seed\", \"Fruit \") and didn't match any criterion", True, "Isso: critério de texto precisa bater exatamente. Uma conferência simples é comparar o total do resumo com o total geral.", "Right: a text criterion must match exactly. A simple check is to compare the summary's total with the grand total."),
            op("SOMASE arredonda os valores antes de somar, e os centavos de cada venda vão se perdendo no caminho", "SUMIF rounds the amounts before adding, and the cents of each sale get lost along the way", False, "SOMASE não arredonda.", "SUMIF doesn't round."),
            op("SOMASE só soma até 10 linhas", "SUMIF only adds up to 10 rows", False, "Não há esse limite.", "There's no such limit.")],
            [P("Se o resumo soma menos que o total, alguma linha ficou de fora.", "If the summary adds up to less than the total, some row was left out."),
             P("O que faria uma linha não bater com nenhuma categoria?", "What would make a row match no category?"),
             P("Exemplo resolvido: \"Frutas \" com um espaço no fim não é igual a \"Frutas\": essa venda **some** do resumo.", "Worked example: \"Fruit \" with a trailing space isn't equal to \"Fruit\": that sale **vanishes** from the summary.")],
            P("Conferência de sanidade: a soma das partes tem que dar o todo. O mundo 09 ensina a limpar esses espaços.", "Sanity check: the parts must add up to the whole. World 09 teaches how to clean those spaces.")),
    ],
}

LICOES = [l_contse, l_somase, l_somases, l_curingas]
DESAFIO = d_criteria

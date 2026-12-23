"""Mundo 12 · Query: transformações repetíveis no jeito do Power Query (importar, separar, tipar, mesclar, acrescentar, atualizar)."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, NOZ, AVE, BOL, PIN

COR = "#5B6B2E"
TEMA = (P("Consulta", "Query"),
        P("Todo mês o fornecedor manda o mesmo arquivo bagunçado, e todo mês alguém arruma à mão. Aqui você grava os passos uma vez, como no Power Query, e no mês seguinte é só Atualizar.",
          "Every month the supplier sends the same messy file, and every month someone tidies it by hand. Here you record the steps once, as in Power Query, and next month you just Refresh."))

COD, PROD, QTD, PRECO = P("Código", "Code"), P("Produto", "Product"), P("Qtd", "Qty"), P("Preço", "Price")
CODPROD = P("Código e produto", "Code and product")


def passo(id_, rotulo, acao, fb=None, fbOrdem=None):
    p = {"id": id_, "rotulo": rotulo, "acao": acao}
    if fb:
        p["fb"] = fb
    if fbOrdem:
        p["fbOrdem"] = fbOrdem
    return p


def cq(linhas, passos, meta, **kw):
    d = {"tipo": "consulta", "linhas": linhas, "passos": passos, "meta": meta}
    d.update({k: v for k, v in kw.items() if v is not None})
    return d


CAB = passo("cabecalho", P("Usar a primeira linha como cabeçalho", "Use first row as headers"), {"op": "cabecalho"},
            fbOrdem=P("O cabeçalho vem primeiro: antes dele, as colunas se chamam Coluna1, Coluna2…, e os outros passos não acham a coluna pelo nome.", "Headers come first: before that, the columns are called Column1, Column2…, and the other steps can't find the column by name."))

# ---------- lição 1: o arquivo de um fornecedor dos EUA (ponto decimal) ----------
EUA = [[COD, P("Item", "Item"), P("Preço (US$)", "Price (US$)")], ["N01", NOZ, "3.50"], ["A02", AVE, "4.25"], ["B03", BOL, "0.80"], ["P04", PIN, "12.00"]]
PRECO_US = "Preço (US$)"
P_EUA = [CAB,
         passo("tipo-en", P("Mudar o tipo de Preço para número (localidade: Inglês, EUA)", "Change Price type to number (locale: English, US)"), {"op": "tipo", "col": PRECO_US, "tipo": "numero", "local": "en"}),
         passo("tipo-pt", P("Mudar o tipo de Preço para número (localidade: Português)", "Change Price type to number (locale: Portuguese)"), {"op": "tipo", "col": PRECO_US, "tipo": "numero", "local": "pt"},
               fb=P("Com a localidade **Português**, o ponto é separador de milhar: 3.50 virou **350**. O arquivo veio dos EUA: use a localidade dele.", "With the **Portuguese** locale, the dot is a thousands separator: 3.50 became **350**. The file came from the US: use its locale.")),
         passo("vazias", P("Remover linhas em branco", "Remove blank rows"), {"op": "remover_vazias"},
               fb=P("Não há linha em branco neste arquivo: o passo não muda nada, só ocupa a lista.", "There's no blank row in this file: the step changes nothing, it just takes up space in the list."))]

l_csv = {
    "id": "importar-csv-sem-estragar", "mundo": "12", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Importar CSV sem estragar os dados", "Importing CSV without breaking the data"),
    "seo": {"slug": "importar-csv-excel-power-query", "titulo": P("Como importar CSV no Excel sem estragar números e datas (Power Query, aula grátis)", "How to import CSV into Excel without breaking numbers and dates (Power Query, free lesson)"),
            "descricao": P("Aprenda a importar um CSV no Excel com o Power Query, escolhendo o cabeçalho e a localidade certa para números com ponto ou vírgula. Aula grátis com exercícios.",
                           "Learn to import a CSV into Excel with Power Query, choosing the headers and the right locale for numbers with a dot or a comma. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Abri o CSV do fornecedor com dois cliques e o preço das nozes virou 350. Ninguém mexeu em nada!", "I opened the supplier's CSV with a double-click and the walnut price became 350. Nobody touched anything!"), quem="tamia"),
        cartao(P("O fornecedor é dos EUA: lá, **3.50** é três e cinquenta. Aqui, o ponto separa milhar, e o Excel leu **350**. Em vez de abrir com dois cliques, use **Dados › Obter Dados › De Texto/CSV**: o Power Query mostra uma prévia e você diz como ler cada coluna.",
                 "The supplier is in the US: there, **3.50** is three fifty. Here, the dot separates thousands, and Excel read **350**. Instead of opening with a double-click, use **Data › Get Data › From Text/CSV**: Power Query shows a preview and you say how to read each column."), quem="hazel",
               titulo=P("O mesmo texto, dois países", "The same text, two countries"),
               termo=(P("Localidade", "Locale"), P("O conjunto de regras de um país para ler números e datas: separador decimal, de milhar e ordem dia/mês.", "A country's set of rules for reading numbers and dates: decimal and thousands separators and day/month order."))),
        cartao(P("Cada coisa que você faz vira um **passo** na lista **Etapas aplicadas**. Os dados originais não mudam: a consulta guarda a receita. Tire um passo e veja o efeito; ponha de novo.",
                 "Everything you do becomes a **step** in the **Applied steps** list. The original data doesn't change: the query keeps the recipe. Remove a step and see the effect; add it back."),
               titulo=P("A receita fica guardada", "The recipe is saved"),
               termo=(P("Power Query", "Power Query"), P("Ferramenta do Excel (Dados › Obter Dados) que importa e transforma dados gravando cada passo, para repetir depois.", "An Excel tool (Data › Get Data) that imports and transforms data by recording each step, to repeat later."))),
    ],
    "exercicios": [
        esc(P("Um CSV dos EUA traz **1,250.00**. Lido com a localidade **Português**, o que pode acontecer?", "A US CSV contains **1,250.00**. Read with the **Portuguese** locale, what can happen?"), [
            op("Ser lido errado (a vírgula vira decimal) ou virar texto", "It's read wrong (the comma becomes the decimal) or becomes text", True, "Isso: no padrão brasileiro, vírgula é decimal e ponto é milhar, o contrário dos EUA.", "Right: in the Brazilian standard, the comma is decimal and the dot is thousands, the opposite of the US."),
            op("Nada: número é número em qualquer país, e a planilha entende sozinha", "Nothing: a number is a number in any country, and the sheet works it out", False, "O número sim; o jeito de escrever, não.", "The number is; the way it's written isn't."),
            op("Vira data", "It becomes a date", False, "Pode acontecer com 3.5 em alguns casos, mas aqui o problema é vírgula e ponto trocados.", "That can happen with 3.5 in some cases, but here the problem is the swapped comma and dot.")],
            [P("No Brasil, 1.250,00 é mil duzentos e cinquenta.", "In Brazil, 1.250,00 is one thousand two hundred and fifty."),
             P("E nos EUA, como se escreve?", "And in the US, how is it written?"),
             P("Exemplo resolvido: separadores **trocados** → lido errado ou texto.", "Worked example: **swapped** separators → read wrong or as text.")],
            P("Arquivo de fora: diga a localidade dele na importação.", "File from abroad: state its locale on import.")),
        banc(P("Monte a consulta que deixa o arquivo do fornecedor pronto: **cabeçalho** certo e **Preço** como número **certo**.", "Build the query that gets the supplier's file ready: the right **headers** and **Price** as a **correct** number."),
             cq(EUA, P_EUA, ["cabecalho", "tipo-en"], legenda=P("Arquivo precos.csv, do fornecedor dos EUA", "File prices.csv, from the US supplier")),
             [P("Primeiro, a linha 1 tem os nomes das colunas.", "First, row 1 has the column names."),
              P("Depois, o preço: qual país escreveu esse arquivo?", "Then, the price: which country wrote this file?"),
              P("Exemplo resolvido: **Usar a primeira linha como cabeçalho** e **Mudar o tipo de Preço (localidade: Inglês, EUA)**.", "Worked example: **Use first row as headers** and **Change Price type (locale: English, US)**.")],
             P("Nozes a 3,50, como o fornecedor queria dizer. E a receita fica salva.", "Walnuts at 3.50, as the supplier meant. And the recipe is saved."),
             previsao=prev(P("Se você mudar o tipo usando a localidade **Português**, o preço das nozes vai aparecer como…", "If you change the type using the **Portuguese** locale, the walnut price will show as…"), [P("3,5", "3.5"), P("350", "350"), P("Erro", "Error")], 1,
                           P("O ponto vira separador de milhar: 3.50 → 350.", "The dot becomes a thousands separator: 3.50 → 350."))),
        num(P("Depois da consulta certa, quanto custam **10 kg de pinhões** (preço por kg)?", "After the right query, how much do **10 kg of pine nuts** cost (price per kg)?"), 120,
            [P("Ache o preço dos pinhões na prévia.", "Find the pine nut price in the preview."),
             P("12.00 lido do jeito americano é 12.", "12.00 read the American way is 12."),
             P("Exemplo resolvido: 10 × 12 = **120**.", "Worked example: 10 × 12 = **120**.")],
            P("Com a localidade errada seria 10 × 1.200 = 12.000. Um passo, e a conta fica certa.", "With the wrong locale it would be 10 × 1,200 = 12,000. One step, and the maths is right."),
            erros=[erro(12000, "Isso é com o preço lido errado (1.200). Use o preço do arquivo dos EUA: 12.", "That's with the price read wrong (1,200). Use the US file's price: 12.")], unidade=P("US$", "US$")),
    ],
    "diario": P("Importe por Dados › Obter Dados › De Texto/CSV, use a 1ª linha como cabeçalho e diga a localidade do arquivo. Cada ação vira um passo guardado.", "Import via Data › Get Data › From Text/CSV, use the 1st row as headers and state the file's locale. Each action becomes a saved step."),
}

# ---------- lição 2: separar e tipar ----------
MAR = [[CODPROD, QTD, PRECO], [P("N01 - Nozes", "N01 - Walnuts"), "120", "3,50"], [P("A02 - Avelãs  ", "A02 - Hazelnuts  "), "80", "4,00"],
       [P("B03 - Bolotas", "B03 - Acorns"), "1.200", "0,25"], [P("P04 -  Pinhões", "P04 -  Pine nuts"), "40", "12,00"]]
DIVIDIR = passo("dividir", P("Dividir \"Código e produto\" pelo delimitador \" - \"", "Split \"Code and product\" by delimiter \" - \""), {"op": "dividir", "col": "Código e produto", "sep": " - ", "nomes": [COD, PROD]},
                fbOrdem=P("Dividir só funciona depois do cabeçalho, quando a coluna já se chama \"Código e produto\".", "Split only works after the headers, when the column is already called \"Code and product\"."))
APARAR = passo("aparar", P("Aparar espaços em Produto", "Trim spaces in Product"), {"op": "arrumar", "col": "Produto"},
               fbOrdem=P("Aparar Produto só depois de dividir: antes disso a coluna Produto nem existe.", "Trim Product only after splitting: before that the Product column doesn't even exist."))
T_QTD = passo("tipo-qtd", P("Mudar o tipo de Qtd para número inteiro", "Change Qty type to whole number"), {"op": "tipo", "col": "Qtd", "tipo": "numero", "local": "pt"})
T_PRECO = passo("tipo-preco", P("Mudar o tipo de Preço para número decimal", "Change Price type to decimal number"), {"op": "tipo", "col": "Preço", "tipo": "numero", "local": "pt"})
P_SEP = [CAB, DIVIDIR, APARAR, T_QTD, T_PRECO,
         passo("tipo-qtd-en", P("Mudar o tipo de Qtd para número (localidade: Inglês, EUA)", "Change Qty type to number (locale: English, US)"), {"op": "tipo", "col": "Qtd", "tipo": "numero", "local": "en"},
               fb=P("Este arquivo é brasileiro: 1.200 é mil e duzentos. Com a localidade dos EUA ele vira 1,2.", "This file is Brazilian: 1.200 is one thousand two hundred. With the US locale it becomes 1.2."))]
META_SEP = ["cabecalho", "dividir", "aparar", "tipo-qtd", "tipo-preco"]

l_separar = {
    "id": "separar-e-tipar-colunas", "mundo": "12", "tipo": "licao", "minutos": 7, "quem": "hazel",
    "titulo": P("Separar e tipar colunas", "Splitting and typing columns"),
    "seo": {"slug": "dividir-coluna-power-query-excel", "titulo": P("Dividir coluna por delimitador e mudar o tipo de dados no Power Query (aula grátis)", "Splitting a column by delimiter and changing data types in Power Query (free lesson)"),
            "descricao": P("Aprenda a dividir uma coluna em duas, aparar espaços e mudar o tipo de texto para número no Power Query do Excel, com passos que se repetem. Aula grátis.",
                           "Learn to split a column in two, trim spaces and change the type from text to number in Excel's Power Query, with steps that repeat. Free lesson.")},
    "cartoes": [
        cartao(P("O arquivo de março tem tudo numa coluna só: \"N01 - Nozes\". E os números vieram como **texto** (o ícone **ABC** no cabeçalho). Repare também nos ␣: são espaços sobrando.",
                 "March's file has everything in a single column: \"N01 - Walnuts\". And the numbers came as **text** (the **ABC** icon in the header). Notice the ␣ too: they're extra spaces."), quem="hazel",
               bancada={"tipo": "tabela", "colunas": [CODPROD, QTD, PRECO], "linhas": [[r[0], r[1], r[2]] for r in MAR[1:]], "legenda": P("O arquivo de março, como chegou", "March's file, as it arrived")}),
        cartao(P("**Dividir coluna › Por delimitador** separa no \" - \": uma coluna vira duas. **Aparar** tira os espaços das pontas, como o ARRUMAR. **Tipo de dados** diz se a coluna é texto, número inteiro, decimal ou data; o ícone do cabeçalho muda de ABC para 1.2.",
                 "**Split column › By delimiter** splits at \" - \": one column becomes two. **Trim** removes spaces at the ends, like TRIM. **Data type** says whether the column is text, whole number, decimal or date; the header icon changes from ABC to 1.2."),
               titulo=P("Dividir, aparar, tipar", "Split, trim, type"),
               termo=(P("Delimitador", "Delimiter"), P("O caractere (ou trecho) que separa as partes de um texto, como ; , ou \" - \".", "The character (or snippet) that separates the parts of a text, such as ; , or \" - \"."))),
    ],
    "exercicios": [
        esc(P("Qual delimitador separa \"N01 - Nozes\" em código e produto sem sobrar hífen?", "Which delimiter splits \"N01 - Walnuts\" into code and product with no leftover hyphen?"), [
            op("\" - \" (espaço, hífen, espaço)", "\" - \" (space, hyphen, space)", True, "Isso: o trecho inteiro some, e cada parte fica limpa.", "Right: the whole snippet disappears, and each part stays clean."),
            op("\"-\" (só o hífen)", "\"-\" (just the hyphen)", False, "Funciona, mas deixa um espaço no fim do código e outro no começo do produto.", "It works, but leaves a space at the end of the code and another at the start of the product."),
            op("\" \" (só o espaço)", "\" \" (just the space)", False, "Dividiria em três partes, e produtos com duas palavras quebrariam de novo.", "It would split into three parts, and two-word products would break again.")],
            [P("O que fica entre o código e o nome?", "What sits between the code and the name?"),
             P("O delimitador pode ter mais de um caractere.", "The delimiter can have more than one character."),
             P("Exemplo resolvido: **\" - \"**.", "Worked example: **\" - \"**.")],
            P("Delimitador bem escolhido = menos passos de limpeza depois.", "A well-chosen delimiter = fewer cleanup steps later.")),
        banc(P("Deixe o arquivo de março pronto: cabeçalho, **Código** e **Produto** separados e sem espaços sobrando, **Qtd** e **Preço** como números.", "Get March's file ready: headers, **Code** and **Product** separated with no extra spaces, **Qty** and **Price** as numbers."),
             cq(MAR, P_SEP, META_SEP, legenda=P("Arquivo fornecedor-marco.csv", "File supplier-march.csv")),
             [P("O cabeçalho vem antes de tudo.", "Headers come before everything."),
              P("Dividir antes de aparar: o Produto só existe depois da divisão.", "Split before trimming: Product only exists after the split."),
              P("Exemplo resolvido: **cabeçalho → dividir → aparar Produto → Qtd inteiro → Preço decimal**.", "Worked example: **headers → split → trim Product → Qty whole number → Price decimal**.")],
             P("Quatro colunas limpas, números com 1.2 no cabeçalho. Agora dá para somar.", "Four clean columns, numbers with 1.2 in the header. Now you can sum."),
             previsao=prev(P("Se a Qtd for tipada com a localidade dos EUA, as bolotas (1.200) viram…", "If Qty is typed with the US locale, the acorns (1.200) become…"), [P("1.200", "1,200"), P("1,2", "1.2"), P("Erro", "Error")], 1,
                           P("No padrão dos EUA o ponto é decimal: 1.200 → 1,2.", "In the US standard the dot is the decimal: 1.200 → 1.2."))),
        num(P("Com Qtd e Preço como números, quanto vale o estoque de **bolotas** (Qtd × Preço)?", "With Qty and Price as numbers, what is the **acorns** stock worth (Qty × Price)?"), 300,
            [P("Qtd das bolotas: 1.200. Preço: 0,25.", "Acorns Qty: 1,200. Price: 0.25."),
             P("1.200 × 0,25.", "1,200 × 0.25."),
             P("Exemplo resolvido: 1.200 × 0,25 = **300**.", "Worked example: 1,200 × 0.25 = **300**.")],
            P("Com texto no lugar do número, essa conta daria #VALOR! ou zero.", "With text instead of the number, this sum would give #VALUE! or zero."),
            erros=[erro(0.3, "Isso é 1,2 × 0,25: a Qtd foi lida com a localidade errada.", "That's 1.2 × 0.25: Qty was read with the wrong locale.")], unidade=P("R$", "$")),
    ],
    "diario": P("Dividir por delimitador, Aparar e Tipo de dados (ícone ABC → 1.2). Ordem: cabeçalho, dividir, aparar, tipar.", "Split by delimiter, Trim and Data type (ABC icon → 1.2). Order: headers, split, trim, type."),
}

# ---------- lição 3: acrescentar e mesclar ----------
TAB_PRODUTOS = [["N01", NOZ], ["A02", AVE], ["B03", BOL], ["P04", PIN]]
P_JUNTAR = [
    passo("acrescentar", P("Acrescentar a consulta Abril (mesmas colunas)", "Append the April query (same columns)"), {"op": "acrescentar", "linhas": [["N01", 90], ["P04", 30], ["B03", 150]]},
          fbOrdem=P("Acrescente abril **antes** de mesclar: assim as linhas de abril também ganham o nome do produto.", "Append April **before** merging: that way April's rows also get the product name.")),
    passo("mesclar", P("Mesclar com a tabela Produtos pela coluna Código", "Merge with the Products table on the Code column"), {"op": "mesclar", "col": "Código", "tabela": TAB_PRODUTOS, "nome": PROD}),
    passo("mesclar-qtd", P("Mesclar com a tabela Produtos pela coluna Qtd", "Merge with the Products table on the Qty column"), {"op": "mesclar", "col": "Qtd", "tabela": TAB_PRODUTOS, "nome": P("Produto (Qtd)", "Product (Qty)")},
          fb=P("Qtd não é a chave: nenhuma quantidade bate com um código, e a coluna nova vem toda **null**. A chave é a coluna que as duas tabelas têm em comum: Código.", "Qty isn't the key: no quantity matches a code, and the new column comes back all **null**. The key is the column both tables share: Code.")),
]
l_juntar = {
    "id": "mesclar-e-acrescentar-tabelas", "mundo": "12", "tipo": "licao", "minutos": 7, "quem": "hazel",
    "titulo": P("Mesclar e acrescentar tabelas", "Merging and appending tables"),
    "seo": {"slug": "mesclar-acrescentar-consultas-power-query", "titulo": P("Mesclar e acrescentar consultas no Power Query: juntar tabelas no Excel (aula grátis)", "Merging and appending queries in Power Query: combining tables in Excel (free lesson)"),
            "descricao": P("Entenda a diferença entre acrescentar (empilhar linhas de meses diferentes) e mesclar (trazer colunas de outra tabela por uma chave, como o PROCX) no Power Query. Aula grátis.",
                           "Understand the difference between appending (stacking rows from different months) and merging (bringing columns from another table by a key, like XLOOKUP) in Power Query. Free lesson.")},
    "cartoes": [
        cartao(P("Dois verbos parecidos, duas coisas diferentes. **Acrescentar** empilha: março embaixo, abril em cima, mesmas colunas, mais **linhas**. **Mesclar** encosta: para cada código, busca o nome na tabela Produtos e traz mais **colunas**, como o PROCX faz.",
                 "Two similar verbs, two different things. **Append** stacks: March below, April on top, same columns, more **rows**. **Merge** joins side by side: for each code, it looks up the name in the Products table and brings more **columns**, as XLOOKUP does."), quem="hazel",
               termo=(P("Mesclar consultas", "Merge queries"), P("Juntar duas tabelas lado a lado por uma coluna em comum (a chave), trazendo colunas de uma para a outra.", "Joining two tables side by side on a shared column (the key), bringing columns from one into the other."))),
        cartao(P("Quando a chave não acha par, o Power Query escreve **null**: é o #N/D dele. Um null numa mesclagem quer dizer código novo, digitado errado ou chave errada.",
                 "When the key finds no match, Power Query writes **null**: it's its #N/A. A null in a merge means a new code, a typo or the wrong key."), quem="tamia",
               titulo=P("null é o #N/D da consulta", "null is the query's #N/A")),
    ],
    "exercicios": [
        esc(P("Você tem as vendas de março e as de abril, com as mesmas colunas, e quer uma tabela só. Qual operação?", "You have March's and April's sales, with the same columns, and want a single table. Which operation?"), [
            op("Acrescentar", "Append", True, "Isso: mesmas colunas, uma embaixo da outra.", "Right: same columns, one below the other."),
            op("Mesclar", "Merge", False, "Mesclar encosta colunas pela chave; aqui são linhas novas.", "Merge joins columns by a key; here they're new rows."),
            op("Dividir coluna", "Split column", False, "Dividir separa uma coluna em duas.", "Split separates one column into two.")],
            [P("Vão ficar mais linhas ou mais colunas?", "Will there be more rows or more columns?"),
             P("Mais linhas = empilhar.", "More rows = stack."),
             P("Exemplo resolvido: **Acrescentar**.", "Worked example: **Append**.")],
            P("Acrescentar = mais linhas. Mesclar = mais colunas.", "Append = more rows. Merge = more columns.")),
        banc(P("Junte março e abril numa tabela só e traga o **nome do produto** de cada código.", "Combine March and April into one table and bring in the **product name** for each code."),
             cq([["N01", 120], ["A02", 80], ["B03", 200]], P_JUNTAR, ["acrescentar", "mesclar"], colunas=[COD, QTD],
                legenda=P("Consulta Março (já limpa). A tabela Produtos tem Código e Produto.", "March query (already clean). The Products table has Code and Product.")),
             [P("Primeiro as linhas de abril.", "First April's rows."),
              P("Depois a mesclagem, pela coluna que as duas tabelas têm em comum.", "Then the merge, on the column both tables share."),
              P("Exemplo resolvido: **Acrescentar Abril** e **Mesclar com Produtos pela coluna Código**.", "Worked example: **Append April** and **Merge with Products on the Code column**.")],
             P("Seis linhas, cada uma com o nome do produto. Nenhum null.", "Six rows, each with the product name. No nulls."),
             previsao=prev(P("Depois de acrescentar abril, quantas linhas a tabela terá?", "After appending April, how many rows will the table have?"), [P("3", "3"), P("6", "6"), P("9", "9")], 1,
                           P("3 de março + 3 de abril.", "3 from March + 3 from April."))),
        num(P("Na tabela junta, quantas unidades de **bolotas** (B03) há somando março e abril?", "In the combined table, how many units of **acorns** (B03) are there adding March and April?"), 350,
            [P("Ache as linhas com B03.", "Find the rows with B03."),
             P("200 em março, 150 em abril.", "200 in March, 150 in April."),
             P("Exemplo resolvido: 200 + 150 = **350**.", "Worked example: 200 + 150 = **350**.")],
            P("Depois de acrescentar, um SOMASE ou uma tabela dinâmica soma tudo de uma vez.", "After appending, a SUMIF or a pivot table adds it all up at once."),
            erros=[erro(200, "Só março. Abril também tem bolotas.", "Only March. April has acorns too.")]),
    ],
    "diario": P("Acrescentar empilha linhas (mesmas colunas). Mesclar traz colunas por uma chave, como PROCX; null = sem par.", "Append stacks rows (same columns). Merge brings columns by a key, like XLOOKUP; null = no match."),
}

# ---------- lição 4: atualizar com o arquivo novo ----------
ABR = [[CODPROD, QTD, PRECO], [P("N01 - Nozes ", "N01 - Walnuts "), "95", "3,60"], [P("A02 - Avelãs", "A02 - Hazelnuts"), "1.050", "4,10"],
       [P("B03 -   Bolotas", "B03 -   Acorns"), "300", "0,25"], [P("P04 - Pinhões", "P04 - Pine nuts"), "35", "12,50"], [P("C05 - Castanhas", "C05 - Chestnuts"), "60", "6,00"]]
l_repetir = {
    "id": "passos-que-se-repetem", "mundo": "12", "tipo": "licao", "minutos": 5, "quem": "tamia",
    "titulo": P("Passos que se repetem sozinhos", "Steps that repeat themselves"),
    "seo": {"slug": "atualizar-consulta-power-query", "titulo": P("Atualizar consulta do Power Query: o arquivo novo arrumado em um clique (aula grátis)", "Refreshing a Power Query query: the new file tidied in one click (free lesson)"),
            "descricao": P("Veja como os passos gravados no Power Query se repetem sozinhos quando chega o arquivo do mês seguinte, e o que pode quebrar uma consulta. Aula grátis de Excel.",
                           "See how the steps recorded in Power Query repeat themselves when next month's file arrives, and what can break a query. Free Excel lesson.")},
    "cartoes": [
        cartao(P("Chegou o arquivo de abril, tão bagunçado quanto o de março. Vou ter que fazer tudo de novo?", "April's file arrived, as messy as March's. Do I have to do everything again?"), quem="tamia"),
        cartao(P("Não: os passos estão gravados. Salve o arquivo novo no mesmo lugar e com o mesmo nome e clique em **Atualizar** (Dados › Atualizar Tudo). Cada passo roda de novo, na ordem, nos dados novos.",
                 "No: the steps are recorded. Save the new file in the same place with the same name and click **Refresh** (Data › Refresh All). Each step runs again, in order, on the new data."), quem="hazel",
               titulo=P("Grave uma vez, atualize sempre", "Record once, refresh always")),
        cartao(P("O que quebra uma consulta: o fornecedor **renomear uma coluna** (o passo procura \"Qtd\" e não acha) ou **mudar o formato** (ponto no lugar de vírgula). Quando o Atualizar der erro, o primeiro lugar para olhar é o passo que ficou com alerta.",
                 "What breaks a query: the supplier **renaming a column** (the step looks for \"Qty\" and can't find it) or **changing the format** (a dot instead of a comma). When Refresh errors, the first place to look is the step with the warning."),
               titulo=P("O que quebra a receita", "What breaks the recipe"),
               termo=(P("Atualizar consulta", "Refresh query"), P("Rodar de novo todos os passos gravados sobre os dados de origem atuais.", "Running all the recorded steps again on the current source data."))),
    ],
    "exercicios": [
        esc(P("O arquivo de abril chegou com o mesmo formato. O que fazer para ter a tabela limpa?", "April's file arrived in the same format. What do you do to get the clean table?"), [
            op("Salvar no mesmo lugar e Atualizar", "Save it in the same place and Refresh", True, "Isso: a receita roda sozinha nos dados novos.", "Right: the recipe runs by itself on the new data."),
            op("Refazer os passos um por um", "Redo the steps one by one", False, "É exatamente o trabalho que a consulta evita.", "That's exactly the work the query avoids."),
            op("Copiar e colar os valores de abril em cima da tabela limpa", "Copy and paste April's values over the clean table", False, "Os dados viriam bagunçados, sem passar pelos passos.", "The data would come in messy, without going through the steps.")],
            [P("Onde estão guardados os passos?", "Where are the steps saved?"),
             P("Os passos leem o arquivo de origem.", "The steps read the source file."),
             P("Exemplo resolvido: **mesmo lugar + Atualizar**.", "Worked example: **same place + Refresh**.")],
            P("Mesmo caminho, mesmo nome, Atualizar.", "Same path, same name, Refresh.")),
        banc(P("A consulta de março já está pronta. Chegou o arquivo de abril: faça a tabela mostrar os dados **de abril**, limpos.", "March's query is ready. April's file arrived: make the table show **April's** data, clean."),
             cq(MAR, P_SEP, META_SEP, inicial=META_SEP, novos=ABR, legenda=P("Consulta Fornecedor, com 5 passos gravados", "Supplier query, with 5 recorded steps")),
             [P("Primeiro, registre a chegada do arquivo novo.", "First, record the new file's arrival."),
              P("A prévia ainda mostra março; os passos esperam o Atualizar.", "The preview still shows March; the steps wait for Refresh."),
              P("Exemplo resolvido: **Chegou o arquivo do mês seguinte** e depois **Atualizar**.", "Worked example: **Next month's file arrived** and then **Refresh**.")],
             P("Cinco linhas de abril limpas, inclusive o produto novo (castanhas), sem refazer nada.", "Five clean April rows, including the new product (chestnuts), without redoing anything."),
             previsao=prev(P("Abril tem um produto a mais (castanhas). A consulta vai…", "April has one more product (chestnuts). The query will…"), [P("ignorar a linha nova", "ignore the new row"), P("arrumar a linha nova também", "tidy the new row too"), P("dar erro", "error")], 1,
                           P("Os passos valem para todas as linhas, quantas vierem.", "The steps apply to every row, however many come."))),
        num(P("Depois de atualizar, qual é a **Qtd de avelãs** em abril?", "After refreshing, what is the **hazelnut Qty** in April?"), 1050,
            [P("Ache a linha A02 na prévia de abril.", "Find row A02 in April's preview."),
             P("O arquivo trazia \"1.050\" como texto.", "The file had \"1.050\" as text."),
             P("Exemplo resolvido: o passo de tipo leu **1050**.", "Worked example: the type step read **1050**.")],
            P("O passo de tipo, gravado em março, leu certo o número de abril.", "The type step, recorded in March, read April's number correctly."),
            erros=[erro(80, "80 era março. Atualize para ver abril.", "80 was March. Refresh to see April."), erro(1.05, "Seria com a localidade dos EUA; o arquivo é brasileiro.", "That would be with the US locale; the file is Brazilian.")]),
    ],
    "diario": P("Passos gravados + arquivo novo no mesmo lugar = Atualizar e pronto. Coluna renomeada ou formato novo quebram a receita.", "Recorded steps + new file in the same place = Refresh and done. A renamed column or a new format breaks the recipe."),
}

# ---------- desafio ----------
SUJO = [[CODPROD, QTD, PRECO], [P("N01 - Nozes", "N01 - Walnuts"), "120", "3,50"], ["", "", ""], [P("A02 - Avelãs ", "A02 - Hazelnuts "), "80", "4,00"],
        [P("A02 - Avelãs ", "A02 - Hazelnuts "), "80", "4,00"], [P("B03 - Bolotas", "B03 - Acorns"), "1.200", "0,25"], ["TOTAL", "1.400", ""]]
P_DESAFIO = [CAB,
             passo("vazias", P("Remover linhas em branco", "Remove blank rows"), {"op": "remover_vazias"}),
             passo("total", P("Remover linhas onde Código e produto = TOTAL", "Remove rows where Code and product = TOTAL"), {"op": "remover_linhas", "col": "Código e produto", "valor": "TOTAL"}),
             passo("duplicadas", P("Remover duplicatas", "Remove duplicates"), {"op": "duplicatas"}),
             DIVIDIR, APARAR, T_QTD, T_PRECO,
             passo("tirar-preco", P("Remover a coluna Preço", "Remove the Price column"), {"op": "remover_coluna", "col": "Preço"},
                   fb=P("O preço é preciso para o valor do estoque: não remova a coluna.", "The price is needed for the stock value: don't remove the column."))]
d_query = {
    "id": "desafio-arquivo-do-fornecedor", "mundo": "12", "tipo": "desafio", "minutos": 8, "quem": "hazel",
    "titulo": P("Desafio: o arquivo do fornecedor", "Challenge: the supplier's file"),
    "exercicios": [
        banc(P("O arquivo de maio veio com tudo de ruim: linha em branco, linha de TOTAL, uma linha repetida, código e produto juntos, espaços e números como texto. Monte a consulta que deixa **só os 3 produtos**, limpos e com números.", "May's file came with everything bad: a blank row, a TOTAL row, a repeated row, code and product together, spaces and numbers as text. Build the query that leaves **only the 3 products**, clean and with numbers."),
             cq(SUJO, P_DESAFIO, ["cabecalho", "vazias", "total", "duplicadas", "dividir", "aparar", "tipo-qtd", "tipo-preco"], legenda=P("Arquivo fornecedor-maio.csv", "File supplier-may.csv")),
             [P("Comece pelo cabeçalho e tire as linhas que não são produto.", "Start with the headers and remove the rows that aren't products."),
              P("Depois a repetida, a divisão, os espaços e os tipos.", "Then the repeated one, the split, the spaces and the types."),
              P("Exemplo resolvido: **cabeçalho → em branco → TOTAL → duplicatas → dividir → aparar → Qtd → Preço**.", "Worked example: **headers → blank → TOTAL → duplicates → split → trim → Qty → Price**.")],
             P("Três produtos, quatro colunas, números de verdade. Em junho, é só Atualizar.", "Three products, four columns, real numbers. In June, just Refresh.")),
        esc(P("Por que a linha **TOTAL** do arquivo tem que sair da consulta?", "Why must the file's **TOTAL** row leave the query?"), [
            op("Porque qualquer soma ou tabela dinâmica feita depois contaria tudo duas vezes", "Because any sum or pivot table built afterwards would count everything twice", True, "Isso: dado é uma linha por registro; total se calcula depois.", "Right: data is one row per record; totals are calculated afterwards."),
            op("Porque ocupa espaço", "Because it takes up space", False, "O problema não é espaço: é o total entrar nas contas.", "The problem isn't space: it's the total entering the maths."),
            op("Não precisa sair: as somas e tabelas dinâmicas reconhecem a palavra TOTAL e pulam a linha", "It doesn't need to leave: sums and pivot tables recognise the word TOTAL and skip that row", False, "Com ela, a soma da Qtd daria o dobro.", "With it, the Qty sum would be double.")],
            [P("O que é a linha TOTAL: um registro ou uma conta?", "What is the TOTAL row: a record or a calculation?"),
             P("O que acontece se somar a coluna com ela dentro?", "What happens if you sum the column with it inside?"),
             P("Exemplo resolvido: ficaria **contado duas vezes**.", "Worked example: it would be **counted twice**.")],
            P("Totais nascem das fórmulas e das tabelas dinâmicas, não do arquivo.", "Totals are born from formulas and pivot tables, not from the file.")),
    ],
}

LICOES = [l_csv, l_separar, l_juntar, l_repetir]
DESAFIO = d_query

"""Mundo 10 · Pivot: tabelas dinâmicas (linhas, colunas, valores, filtros), agrupar datas e atualizar."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, NOZ, AVE, PIN

COR = "#B0573A"
TEMA = (P("Tabela dinâmica", "Pivot table"),
        P("Um trimestre de vendas, e a Hazel quer ver por categoria, por canal e por mês. Em vez de uma fórmula por pergunta, você monta tabelas dinâmicas: escolhe os campos e o resumo aparece, e aprende a atualizar quando os dados mudam.",
          "A quarter of sales, and Hazel wants to see it by category, by channel and by month. Instead of one formula per question, you build pivot tables: choose the fields and the summary appears, and you learn to refresh when the data changes."))

DATA, CANAL, CAT, PROD, QTD, VAL = P("Data", "Date"), P("Canal", "Channel"), P("Categoria", "Category"), P("Produto", "Product"), P("Qtd", "Qty"), P("Valor", "Amount")
FEI, ENT = P("Feira", "Market"), P("Entrega", "Delivery")
SEM, FRU, RAI = P("Sementes", "Seeds"), P("Frutas", "Fruit"), P("Raízes", "Roots")
AMO, MAC, CEN = P("Amoras", "Blackberries"), P("Maçãs", "Apples"), P("Cenouras", "Carrots")
I_DATA, I_CANAL, I_CAT, I_PROD, I_QTD, I_VAL = range(6)
COLUNAS = [DATA, CANAL, CAT, PROD, QTD, VAL]
LINHAS = [
    ["2026-01-05", FEI, SEM, NOZ, 10, 30], ["2026-01-12", ENT, FRU, AMO, 5, 20], ["2026-01-20", FEI, SEM, AVE, 15, 30],
    ["2026-02-03", ENT, SEM, NOZ, 20, 60], ["2026-02-10", FEI, RAI, CEN, 30, 30], ["2026-02-18", FEI, FRU, MAC, 12, 24],
    ["2026-03-02", ENT, SEM, PIN, 4, 20], ["2026-03-09", FEI, FRU, AMO, 8, 32], ["2026-03-16", ENT, RAI, CEN, 25, 25],
    ["2026-03-23", FEI, SEM, NOZ, 12, 36],
]
NOVAS = [["2026-03-27", ENT, FRU, MAC, 10, 20], ["2026-03-30", FEI, SEM, AVE, 10, 20]]


def din(meta, **kw):
    """Bancada de tabela dinâmica com as vendas do trimestre."""
    d = {"tipo": "dinamica", "colunas": COLUNAS, "linhas": LINHAS, "datas": [I_DATA], "formato": "moeda", "meta": meta}
    d.update(kw)
    return d


def tabela_vendas(n=None):
    return {"tipo": "tabela", "colunas": COLUNAS, "linhas": [[f"{l[0][8:]}/{l[0][5:7]}/{l[0][:4]}", *l[1:]] for l in LINHAS[:n]],
            "legenda": P("Vendas do trimestre (uma linha por venda)", "Quarter's sales (one row per sale)")}


# ---------------------------------------------------------------------------------------------------
l_oque = {
    "id": "o-que-e-tabela-dinamica", "mundo": "10", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("O que é uma tabela dinâmica", "What a pivot table is"),
    "seo": {"slug": "o-que-e-tabela-dinamica-excel", "titulo": P("O que é tabela dinâmica no Excel e como fazer a primeira (aula grátis)", "What a pivot table is in Excel and how to make your first one (free lesson)"),
            "descricao": P("Entenda para que serve a tabela dinâmica do Excel e do Google Planilhas e monte a primeira, somando vendas por categoria sem escrever fórmula. Aula grátis com exercícios.",
                           "Understand what Excel and Google Sheets pivot tables are for and build your first, totalling sales by category without writing a formula. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Este é o livro de vendas do trimestre: uma linha por venda. Toda semana alguém me pergunta uma coisa diferente: por categoria, por canal, por mês. Escrever um SOMASES para cada pergunta cansa.",
                 "This is the quarter's sales book: one row per sale. Every week someone asks me something different: by category, by channel, by month. Writing a SUMIFS for each question gets tiring."), quem="hazel",
               bancada=tabela_vendas()),
        cartao(P("A **tabela dinâmica** resume uma tabela grande escolhendo campos: o que vira **linha** (cada categoria), o que vira **valor** (a soma das vendas) e como resumir (somar, contar, tirar a média). Ela não muda os dados: monta um resumo ao lado. No Excel: Inserir › Tabela Dinâmica.",
                 "A **pivot table** summarises a big table by choosing fields: what becomes a **row** (each category), what becomes a **value** (the sum of sales) and how to summarise (sum, count, average). It doesn't change the data: it builds a summary alongside. In Excel: Insert › PivotTable."),
               titulo=P("Um resumo que se monta escolhendo", "A summary you build by choosing"),
               termo=(P("Tabela dinâmica", "Pivot table"), P("Resumo de uma tabela de dados montado escolhendo campos para linhas, colunas, valores e filtros, sem fórmulas.", "A summary of a data table built by choosing fields for rows, columns, values and filters, without formulas."))),
        cartao(P("Para funcionar, os dados precisam estar **em formato de tabela**: uma linha por venda, um cabeçalho por coluna, sem linhas de total no meio e sem células mescladas. É o que os mundos anteriores deixaram arrumado.",
                 "To work, the data must be **in table form**: one row per sale, one header per column, no total rows in the middle and no merged cells. That's what the previous worlds left tidy."), quem="tamia",
               titulo=P("Dados arrumados primeiro", "Tidy data first")),
    ],
    "exercicios": [
        esc(P("Para saber **quanto** vendeu **cada categoria**, o que vai em Linhas e o que vai em Valores?", "To know **how much** **each category** sold, what goes in Rows and what goes in Values?"), [
            op("Linhas: Categoria. Valores: Valor (soma)", "Rows: Category. Values: Amount (sum)", True, "Isso: uma linha por categoria, somando o valor das vendas.", "Right: one row per category, summing the sales amount."),
            op("Linhas: Valor. Valores: Categoria", "Rows: Amount. Values: Category", False, "Ao contrário: valores soltos virariam linhas, e categoria não se soma.", "The other way round: loose amounts would become rows, and you can't sum a category."),
            op("Linhas: Data. Valores: Qtd", "Rows: Date. Values: Qty", False, "Isso responderia \"quantas unidades por dia\", outra pergunta.", "That would answer \"how many units per day\", a different question.")],
            [P("\"Cada categoria\" diz o que vira linha.", "\"Each category\" says what becomes a row."),
             P("\"Quanto vendeu\" diz o que é somado.", "\"How much it sold\" says what's summed."),
             P("Exemplo resolvido: **Linhas = Categoria**; **Valores = soma de Valor**.", "Worked example: **Rows = Category**; **Values = sum of Amount**.")],
            P("\"Por\" algo = Linhas. \"Quanto\" = Valores.", "\"By\" something = Rows. \"How much\" = Values.")),
        banc(P("Monte a tabela dinâmica que mostra **quanto vendeu cada categoria** no trimestre.", "Build the pivot table that shows **how much each category sold** in the quarter."),
             din({"linhas": I_CAT, "colunas": None, "valores": I_VAL, "resumo": "soma"}, abrirOrigem=True),
             [P("Escolha o campo das Linhas pela palavra \"cada\".", "Choose the Rows field by the word \"each\"."),
              P("Nos Valores, o campo com o dinheiro; resumo, Soma.", "In Values, the money field; summary, Sum."),
              P("Exemplo resolvido: **Linhas = Categoria**, **Valores = Valor**, **Resumir por = Soma**.", "Worked example: **Rows = Category**, **Values = Amount**, **Summarise by = Sum**.")],
             P("Três campos e o resumo saiu, com total geral. Nenhuma fórmula escrita.", "Three fields and the summary appeared, with a grand total. No formula written."),
             previsao=prev(P("Qual categoria vai aparecer com o **maior** total?", "Which category will show the **largest** total?"),
                           [P("Sementes", "Seeds"), P("Frutas", "Fruit"), P("Raízes", "Roots")], 0,
                           P("Sementes tem 5 das 10 vendas, incluindo a maior (60).", "Seeds has 5 of the 10 sales, including the biggest (60)."))),
        num(P("Na tabela dinâmica que você montou, quanto vendeu a categoria **Sementes**?", "In the pivot table you built, how much did the **Seeds** category sell?"), 176,
            [P("Some as vendas de Sementes.", "Add up the Seeds sales."),
             P("São 30, 30, 60, 20 e 36.", "They're 30, 30, 60, 20 and 36."),
             P("Exemplo resolvido: 30 + 30 + 60 + 20 + 36 = **176**.", "Worked example: 30 + 30 + 60 + 20 + 36 = **176**.")],
            P("A tabela dinâmica faz o mesmo que SOMASE por categoria, de uma vez.", "The pivot table does the same as SUMIF per category, all at once."),
            erros=[erro(5, "5 é o número de vendas (seria Contagem). A pergunta é quanto vendeu.", "5 is the number of sales (that would be Count). The question is how much was sold.")], unidade=P("R$", "$")),
    ],
    "diario": P("Tabela dinâmica: escolha Linhas (\"por\" o quê), Valores (\"quanto\") e o resumo (soma, contagem, média). Os dados precisam ser uma tabela: uma linha por registro, sem totais no meio.", "Pivot table: choose Rows (\"by\" what), Values (\"how much\") and the summary (sum, count, average). The data must be a table: one row per record, no totals in the middle."),
}

# ---------------------------------------------------------------------------------------------------
l_lcv = {
    "id": "linhas-colunas-e-valores", "mundo": "10", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Linhas, colunas e valores", "Rows, columns and values"),
    "seo": {"slug": "tabela-dinamica-linhas-colunas-valores", "titulo": P("Tabela dinâmica: linhas, colunas, valores e contagem (aula grátis)", "Pivot table: rows, columns, values and count (free lesson)"),
            "descricao": P("Aprenda a cruzar dois campos numa tabela dinâmica, colocando um nas linhas e outro nas colunas, e a trocar soma por contagem e média. Aula grátis com exercícios.",
                           "Learn to cross two fields in a pivot table, putting one in rows and another in columns, and to switch sum for count and average. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Agora a pergunta tem dois \"por\": quanto vendeu cada categoria **em cada canal** (feira e entrega)? Um campo vai nas **Linhas**, o outro nas **Colunas**, e a tabela vira uma grade cruzada, como a do SOMASES com $F2 e G$1, só que montada em segundos.",
                 "Now the question has two \"by\"s: how much did each category sell **in each channel** (market and delivery)? One field goes in **Rows**, the other in **Columns**, and the table becomes a cross grid, like the SUMIFS one with $F2 and G$1, only built in seconds."), quem="hazel"),
        cartao(P("O **resumo** muda a pergunta. **Soma de Valor**: quanto dinheiro. **Contagem de Valor**: quantas vendas (conta as linhas). **Média de Valor**: o tíquete médio. Mesmo campo, três respostas diferentes.",
                 "The **summary** changes the question. **Sum of Amount**: how much money. **Count of Amount**: how many sales (it counts the rows). **Average of Amount**: the average ticket. Same field, three different answers."),
               titulo=P("Somar, contar, tirar a média", "Sum, count, average"),
               termo=(P("Tíquete médio", "Average ticket"), P("O valor médio de cada venda: total vendido dividido pelo número de vendas.", "The average value of each sale: total sold divided by the number of sales."))),
    ],
    "exercicios": [
        banc(P("Monte a grade de **quanto vendeu cada categoria em cada canal**: categorias descendo, canais atravessando.", "Build the grid of **how much each category sold in each channel**: categories going down, channels going across."),
             din({"linhas": I_CAT, "colunas": I_CANAL, "valores": I_VAL, "resumo": "soma"}),
             [P("\"Descendo\" é Linhas; \"atravessando\" é Colunas.", "\"Going down\" is Rows; \"going across\" is Columns."),
              P("Valores: o dinheiro, somado.", "Values: the money, summed."),
              P("Exemplo resolvido: **Linhas = Categoria**, **Colunas = Canal**, **Valores = Valor (Soma)**.", "Worked example: **Rows = Category**, **Columns = Channel**, **Values = Amount (Sum)**.")],
             P("Cada célula é um SOMASES de dois critérios, e os totais de linha e de coluna vêm de brinde.", "Each cell is a two-criteria SUMIFS, and the row and column totals come free.")),
        esc(P("A pergunta é \"**quantas vendas** teve cada canal\". Qual resumo usar?", "The question is \"**how many sales** did each channel have\". Which summary should you use?"), [
            op("Contagem", "Count", True, "Isso: contar as linhas de cada canal.", "Right: count each channel's rows."),
            op("Soma", "Sum", False, "Soma de Valor diz quanto dinheiro, não quantas vendas.", "Sum of Amount says how much money, not how many sales."),
            op("Média", "Average", False, "Média daria o valor médio de cada venda.", "Average would give the average value of each sale.")],
            [P("\"Quantas\" é diferente de \"quanto\".", "\"How many\" is different from \"how much\"."),
             P("Cada venda é uma linha.", "Each sale is a row."),
             P("Exemplo resolvido: **Contagem** de linhas por canal.", "Worked example: **Count** of rows per channel.")],
            P("Quantas = Contagem; quanto = Soma; em média = Média.", "How many = Count; how much = Sum; on average = Average.")),
        banc(P("Agora monte a tabela que mostra **quantas vendas** teve cada **canal**.", "Now build the table that shows **how many sales** each **channel** had."),
             din({"linhas": I_CANAL, "colunas": None, "valores": I_VAL, "resumo": "contagem"}),
             [P("Linhas: o canal.", "Rows: the channel."),
              P("Valores: qualquer campo numérico serve para contar; use Valor. Resumo: Contagem.", "Values: any numeric field works for counting; use Amount. Summary: Count."),
              P("Exemplo resolvido: **Linhas = Canal**, **Valores = Valor**, **Resumir por = Contagem**.", "Worked example: **Rows = Channel**, **Values = Amount**, **Summarise by = Count**.")],
             P("Feira 6, Entrega 4. Mesmo campo de antes, outra pergunta respondida.", "Market 6, Delivery 4. Same field as before, another question answered."),
             previsao=prev(P("Quantas vendas a **Feira** teve?", "How many sales did the **Market** have?"), [P("4", "4"), P("6", "6"), P("10", "10")], 1,
                           P("6 das 10 vendas foram na feira.", "6 of the 10 sales were at the market."))),
    ],
    "diario": P("Dois \"por\": um em Linhas, outro em Colunas. O resumo muda a pergunta: Soma (quanto), Contagem (quantas), Média (em média).", "Two \"by\"s: one in Rows, the other in Columns. The summary changes the question: Sum (how much), Count (how many), Average (on average)."),
}

# ---------------------------------------------------------------------------------------------------
l_agrupar = {
    "id": "agrupar-por-mes-e-filtrar", "mundo": "10", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Agrupar por mês e filtrar", "Grouping by month and filtering"),
    "seo": {"slug": "tabela-dinamica-agrupar-por-mes-filtro", "titulo": P("Tabela dinâmica: agrupar datas por mês e usar filtro (aula grátis)", "Pivot table: grouping dates by month and using a filter (free lesson)"),
            "descricao": P("Aprenda a agrupar datas por mês numa tabela dinâmica e a filtrar só uma categoria, para ver a evolução das vendas. Aula grátis de Excel com exercícios.",
                           "Learn to group dates by month in a pivot table and to filter just one category, to see how sales evolve. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("Se eu ponho a **Data** nas Linhas, aparece uma linha por dia: dez linhas para dez vendas, nenhum resumo. O que eu quero ver é **o mês**. A tabela dinâmica sabe **agrupar** as datas por mês (no Excel: clique com o botão direito numa data › Agrupar).",
                 "If I put **Date** in Rows, I get one row per day: ten rows for ten sales, no summary. What I want to see is **the month**. The pivot table can **group** dates by month (in Excel: right-click a date › Group)."), quem="hazel",
               termo=(P("Agrupar", "Group"), P("Juntar valores de um campo em faixas, como datas em meses ou idades em faixas etárias, para resumir.", "Combining a field's values into bands, such as dates into months or ages into age ranges, to summarise."))),
        cartao(P("O **filtro** responde \"só de\": quanto vendeu **só Sementes**, mês a mês? Escolha o campo Categoria no filtro e mostre só Sementes. A tabela continua com os mesmos campos, mas olha para menos linhas.",
                 "The **filter** answers \"only for\": how much did **only Seeds** sell, month by month? Pick the Category field in the filter and show only Seeds. The table keeps the same fields, but looks at fewer rows."),
               titulo=P("O filtro: \"só de\"", "The filter: \"only for\"")),
    ],
    "exercicios": [
        esc(P("Com a **Data** nas Linhas e **sem** agrupar, quantas linhas a tabela dinâmica mostra (fora o total)?", "With **Date** in Rows and **without** grouping, how many rows does the pivot table show (apart from the total)?"), [
            op("10, uma por dia de venda", "10, one per sale day", True, "Isso: cada data diferente vira uma linha, e o resumo não resume nada.", "Right: each different date becomes a row, and the summary summarises nothing."),
            op("3, uma por mês", "3, one per month", False, "Só depois de agrupar por mês.", "Only after grouping by month."),
            op("1, o total", "1, the total", False, "O total vem a mais; as datas viram linhas.", "The total is extra; the dates become rows.")],
            [P("Quantas datas diferentes há nos dados?", "How many different dates are in the data?"),
             P("Cada venda foi num dia diferente.", "Each sale was on a different day."),
             P("Exemplo resolvido: 10 datas diferentes → **10 linhas**.", "Worked example: 10 different dates → **10 rows**.")],
            P("Datas soltas nas linhas raramente resumem: agrupe.", "Loose dates in rows rarely summarise anything: group them.")),
        banc(P("Monte a tabela de **quanto vendeu, mês a mês, só a categoria Sementes**.", "Build the table of **how much was sold, month by month, for the Seeds category only**."),
             din({"linhas": I_DATA, "colunas": None, "valores": I_VAL, "resumo": "soma", "agrupar": True, "filtro": {"campo": I_CAT, "valor": SEM}}),
             [P("Linhas: a Data, agrupada por mês.", "Rows: the Date, grouped by month."),
              P("Filtro: Categoria, mostrando só Sementes.", "Filter: Category, showing only Seeds."),
              P("Exemplo resolvido: **Linhas = Data** + **Agrupar por mês**, **Valores = Valor (Soma)**, **Filtro = Categoria: Sementes**.", "Worked example: **Rows = Date** + **Group by month**, **Values = Amount (Sum)**, **Filter = Category: Seeds**.")],
             P("Jan 60, fev 60, mar 56: sementes estáveis no trimestre.", "Jan 60, Feb 60, Mar 56: seeds steady over the quarter."),
             previsao=prev(P("Sem o filtro, qual mês vendeu mais no total?", "Without the filter, which month sold the most in total?"), [P("Janeiro", "January"), P("Fevereiro", "February"), P("Março", "March")], 1,
                           P("Jan 80, fev 114, mar 113: fevereiro por pouco.", "Jan 80, Feb 114, Mar 113: February, just."))),
        num(P("No resultado (Sementes por mês), quanto foi vendido em **março**?", "In the result (Seeds by month), how much was sold in **March**?"), 56,
            [P("Vendas de Sementes em março: pinhões e nozes.", "Seeds sales in March: pine nuts and walnuts."),
             P("Pinhões 20, nozes 36.", "Pine nuts 20, walnuts 36."),
             P("Exemplo resolvido: 20 + 36 = **56**.", "Worked example: 20 + 36 = **56**.")],
            P("Agrupar + filtrar responde \"quanto de X, por mês\" sem fórmula.", "Group + filter answers \"how much of X, by month\" without a formula."),
            erros=[erro(113, "113 é o total de março, todas as categorias. O filtro pede só Sementes.", "113 is March's total, all categories. The filter asks for Seeds only.")], unidade=P("R$", "$")),
    ],
    "diario": P("Datas nas linhas: agrupe por mês. Filtro = \"só de\": o mesmo resumo olhando menos linhas.", "Dates in rows: group by month. Filter = \"only for\": the same summary looking at fewer rows."),
}

# ---------------------------------------------------------------------------------------------------
l_atualizar = {
    "id": "atualizar-sem-refazer", "mundo": "10", "tipo": "licao", "minutos": 5, "quem": "tamia",
    "titulo": P("Atualizar sem refazer", "Refreshing without redoing"),
    "seo": {"slug": "atualizar-tabela-dinamica-excel", "titulo": P("Por que a tabela dinâmica não atualiza sozinha e como atualizar (aula grátis)", "Why the pivot table doesn't refresh by itself and how to refresh it (free lesson)"),
            "descricao": P("Entenda o cache da tabela dinâmica no Excel, por que ela mostra números velhos depois de novos dados e como atualizar sem refazer. Aula grátis com exercícios.",
                           "Understand the pivot table cache in Excel, why it shows old numbers after new data arrives and how to refresh without redoing it. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Lancei duas vendas novas e a tabela dinâmica continuou com o total antigo. Achei que tinha quebrado e quase montei tudo de novo.",
                 "I entered two new sales and the pivot table kept the old total. I thought it was broken and nearly rebuilt it all."), quem="tamia"),
        cartao(P("No Excel, a tabela dinâmica guarda uma **cópia** dos dados (o cache). Fórmula se recalcula sozinha; tabela dinâmica, não: é preciso **Atualizar** (Dados › Atualizar Tudo, ou botão direito › Atualizar). No Google Planilhas ela atualiza sozinha, mas no Excel não, e é aí que o relatório sai velho.",
                 "In Excel, the pivot table keeps a **copy** of the data (the cache). A formula recalculates by itself; a pivot table doesn't: you need to **Refresh** (Data › Refresh All, or right-click › Refresh). In Google Sheets it refreshes by itself, but not in Excel, and that's when the report goes out stale."),
               titulo=P("A cópia que precisa de Atualizar", "The copy that needs Refresh"),
               termo=(P("Cache", "Cache"), P("A cópia dos dados que a tabela dinâmica guarda. Só muda quando você atualiza.", "The copy of the data the pivot table keeps. It only changes when you refresh."))),
        cartao(P("Outra armadilha: se as linhas novas entram **fora** do intervalo de origem, nem o Atualizar as vê. Transforme os dados em **Tabela** (Ctrl+T, ou Inserir › Tabela): ela cresce sozinha com as linhas novas, e a tabela dinâmica acompanha ao atualizar.",
                 "Another trap: if the new rows land **outside** the source range, not even Refresh sees them. Turn the data into a **Table** (Ctrl+T, or Insert › Table): it grows by itself with new rows, and the pivot table follows when refreshed."), quem="hazel",
               titulo=P("Fonte que cresce sozinha", "A source that grows by itself")),
    ],
    "exercicios": [
        esc(P("Você mudou um valor nos dados de origem. O que acontece com a tabela dinâmica no **Excel**?", "You changed an amount in the source data. What happens to the pivot table in **Excel**?"), [
            op("Continua com o número antigo até alguém clicar em Atualizar", "It keeps the old number until someone clicks Refresh", True, "Isso: ela lê o cache, não os dados ao vivo.", "Right: it reads the cache, not the live data."),
            op("Muda na hora, como uma fórmula, porque a tabela dinâmica lê os dados", "It changes instantly, like a formula, because the pivot table reads the data", False, "Fórmulas sim; a tabela dinâmica do Excel não.", "Formulas do; Excel's pivot table doesn't."),
            op("Dá erro", "It shows an error", False, "Não dá erro: mostra o número velho sem avisar, que é pior.", "No error: it shows the old number without warning, which is worse.")],
            [P("A tabela dinâmica lê uma cópia.", "The pivot table reads a copy."),
             P("Quando a cópia é refeita?", "When is the copy redone?"),
             P("Exemplo resolvido: só ao **Atualizar**.", "Worked example: only on **Refresh**.")],
            P("Antes de enviar um relatório com tabela dinâmica: Atualizar Tudo.", "Before sending a report with a pivot table: Refresh All.")),
        banc(P("Já está montada a tabela de vendas por categoria. Registre as **2 vendas novas** e faça a tabela dinâmica mostrar os números certos.", "The sales-by-category table is already built. Record the **2 new sales** and make the pivot table show the right numbers."),
             din({"linhas": I_CAT, "colunas": None, "valores": I_VAL, "resumo": "soma", "atualizada": True}, novas=NOVAS, inicial={"linhas": I_CAT, "valores": I_VAL}),
             [P("Primeiro, o botão que registra as vendas novas.", "First, the button that records the new sales."),
              P("Os dados mudaram; a tabela dinâmica ainda não.", "The data changed; the pivot table hasn't yet."),
              P("Exemplo resolvido: **Registrar 2 vendas novas** e depois **Atualizar**.", "Worked example: **Record 2 new sales** and then **Refresh**.")],
             P("Total geral de 307 para 347: agora o relatório pode sair.", "Grand total from 307 to 347: now the report can go out."),
             previsao=prev(P("Logo depois de registrar as vendas novas, **antes** de atualizar, o total geral mostra…", "Right after recording the new sales, **before** refreshing, the grand total shows…"),
                           [P("307, o antigo", "307, the old one"), P("347, o novo", "347, the new one")], 0, P("O cache ainda é o antigo: 307 até o Atualizar.", "The cache is still the old one: 307 until Refresh."))),
        esc(P("Por que transformar os dados em **Tabela** (Ctrl+T) antes de criar a tabela dinâmica?", "Why turn the data into a **Table** (Ctrl+T) before creating the pivot table?"), [
            op("Porque a Tabela cresce com as linhas novas, e a tabela dinâmica as inclui ao atualizar", "Because the Table grows with new rows, and the pivot table includes them on refresh", True, "Isso: com um intervalo fixo (A1:F11), a linha 12 ficaria de fora para sempre.", "Right: with a fixed range (A1:F11), row 12 would be left out forever."),
            op("Porque fica colorida", "Because it gets coloured", False, "A cor é o de menos.", "The colour is the least of it."),
            op("Porque a Tabela dispensa o Atualizar: a tabela dinâmica passa a mudar assim que você digita", "Because the Table removes the need to Refresh: the pivot table then changes as soon as you type", False, "Ainda é preciso atualizar; a Tabela só garante que as linhas novas entram.", "You still need to refresh; the Table only makes sure new rows are included.")],
            [P("O que acontece com uma linha nova abaixo de um intervalo fixo?", "What happens to a new row below a fixed range?"),
             P("A Tabela estende o próprio tamanho.", "The Table extends its own size."),
             P("Exemplo resolvido: Tabela = **fonte que cresce**; Atualizar = **cópia refeita**.", "Worked example: Table = **a source that grows**; Refresh = **copy redone**.")],
            P("Fonte em Tabela + Atualizar antes de enviar.", "Source as a Table + Refresh before sending.")),
    ],
    "diario": P("A tabela dinâmica do Excel lê um cache: mudou os dados, Atualizar. Fonte como Tabela (Ctrl+T) para as linhas novas entrarem.", "Excel's pivot table reads a cache: data changed, Refresh. Source as a Table (Ctrl+T) so new rows get in."),
}

# ---------------------------------------------------------------------------------------------------
d_pivot = {
    "id": "desafio-resumo-do-trimestre", "mundo": "10", "tipo": "desafio", "minutos": 7, "quem": "hazel",
    "titulo": P("Desafio: o resumo do trimestre", "Challenge: the quarter's summary"),
    "exercicios": [
        banc(P("A reunião pede: **quantas unidades** de cada **produto** saíram **em cada mês**, só no canal **Feira**. Monte a tabela dinâmica.", "The meeting asks: **how many units** of each **product** went out **each month**, only in the **Market** channel. Build the pivot table."),
             din({"linhas": I_PROD, "colunas": I_DATA, "valores": I_QTD, "resumo": "soma", "agrupar": True, "filtro": {"campo": I_CANAL, "valor": FEI}}),
             [P("Linhas: o que é \"cada\". Colunas: a data, agrupada por mês.", "Rows: what \"each\" is. Columns: the date, grouped by month."),
              P("Unidades é a Qtd, somada. \"Só Feira\" é filtro.", "Units is Qty, summed. \"Only Market\" is a filter."),
              P("Exemplo resolvido: **Linhas = Produto**, **Colunas = Data + Agrupar por mês**, **Valores = Qtd (Soma)**, **Filtro = Canal: Feira**.", "Worked example: **Rows = Product**, **Columns = Date + Group by month**, **Values = Qty (Sum)**, **Filter = Channel: Market**.")],
             P("Uma grade completa, com totais, montada em segundos. A Hazel leva para a reunião.", "A complete grid, with totals, built in seconds. Hazel takes it to the meeting.")),
        esc(P("Quando é melhor usar **SOMASES** do que uma tabela dinâmica?", "When is it better to use **SUMIFS** than a pivot table?"), [
            op("Quando o número precisa ficar num lugar fixo de um relatório e se atualizar sozinho, sem ninguém clicar em Atualizar", "When the figure must sit in a fixed spot in a report and update itself, with nobody clicking Refresh", True, "Isso: fórmula é viva e fica onde você põe; tabela dinâmica é ótima para explorar e mudar de pergunta rápido.", "Right: a formula is live and stays where you put it; a pivot table is great for exploring and switching questions fast."),
            op("Nunca: tabela dinâmica é sempre melhor, porque soma mais rápido, aceita mais critérios e não precisa de nenhuma fórmula", "Never: a pivot table is always better, because it adds faster, takes more criteria and needs no formula", False, "Ela precisa de Atualizar e muda de forma quando os dados mudam; num relatório fixo, isso atrapalha.", "It needs Refresh and changes shape when the data changes; in a fixed report, that gets in the way."),
            op("Quando os dados têm mais de 100 linhas", "When the data has more than 100 rows", False, "O tamanho não decide: as duas aguentam muito mais.", "Size doesn't decide it: both handle far more.")],
            [P("Qual das duas se recalcula sozinha?", "Which of the two recalculates by itself?"),
             P("Qual muda de pergunta com dois cliques?", "Which switches question with two clicks?"),
             P("Exemplo resolvido: **relatório fixo e vivo → SOMASES**; **explorar → tabela dinâmica**.", "Worked example: **fixed, live report → SUMIFS**; **exploring → pivot table**.")],
            P("Explorar com tabela dinâmica; fixar com fórmula.", "Explore with a pivot table; pin down with a formula.")),
    ],
}

LICOES = [l_oque, l_lcv, l_agrupar, l_atualizar]
DESAFIO = d_pivot

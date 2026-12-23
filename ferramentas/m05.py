"""Mundo 05 · Text: juntar e recortar textos, datas como números, prazos e dias úteis."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, grade, ver, tab, NOZ, AVE, BOL, PIN, CAS

COR = "#7A5C99"
TEMA = (P("Texto e datas", "Text and dates"),
        P("Os fornecedores mandam códigos cada um de um jeito e as datas de entrega chegam soltas. Você aprende a juntar e recortar textos e a fazer conta com datas, que no fundo são números.",
          "Suppliers send codes each in their own way and the delivery dates arrive loose. You learn to join and cut text and to do maths with dates, which deep down are numbers."))

FORN, NUM_, COD = P("Fornecedor", "Supplier"), P("Número", "Number"), P("Código", "Code")

# ---------------------------------------------------------------------------------------------------
G_JUNTAR = tab([FORN, NUM_, COD], ["ROB", 42], ["CAR", 7], ["PIC", 130], ["ROB", 58])
l_juntar = {
    "id": "juntar-textos", "mundo": "05", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("Juntar textos com &", "Joining text with &"),
    "seo": {"slug": "concatenar-excel-e-comercial", "titulo": P("Como juntar textos no Excel com & e CONCAT (aula grátis)", "How to join text in Excel with & and CONCAT (free lesson)"),
            "descricao": P("Aprenda a juntar o conteúdo de células no Excel com o & e com CONCAT, incluindo espaços e traços, numa planilha de verdade com exercícios grátis.",
                           "Learn to join cell contents in Excel with & and CONCAT, including spaces and dashes, in a real spreadsheet with free exercises.")},
    "cartoes": [
        cartao(P("Cada fornecedor tem uma sigla (coluna A) e cada pedido tem um número (coluna B). O código que eu uso no armazém é os dois juntos, com um traço no meio: **ROB-42**.",
                 "Each supplier has an abbreviation (column A) and each order has a number (column B). The code I use in the warehouse is both together, with a dash in between: **ROB-42**."), quem="hazel",
               bancada=ver(G_JUNTAR, 3, 5, destaque=["A2", "B2"])),
        cartao(P("O **&** (e comercial) cola textos: **=A2&B2** dá ROB42. O que fica entre aspas entra igualzinho, então **=A2&\"-\"&B2** dá ROB-42. Número também vira texto quando é colado.",
                 "The **&** (ampersand) glues text together: **=A2&B2** gives ROB42. Whatever is in quotes goes in exactly as written, so **=A2&\"-\"&B2** gives ROB-42. Numbers become text too when glued."),
               titulo=P("O & cola", "The & glues"), formula="=A2&\"-\"&B2",
               termo=(P("Concatenar", "Concatenate"), P("Juntar textos num só. No Excel, com & ou com a função CONCAT.", "To join pieces of text into one. In Excel, with & or with the CONCAT function."))),
        cartao(P("A Tâmia escreveu **=A2&-&B2** e deu erro: o traço sem aspas parece uma conta de menos. Texto digitado dentro da fórmula sempre vai entre aspas. Espaço também: **=A2&\" \"&B2**.",
                 "Tâmia wrote **=A2&-&B2** and got an error: a dash without quotes looks like a minus sign. Text typed inside the formula always goes in quotes. Spaces too: **=A2&\" \"&B2**."), quem="tamia",
               titulo=P("Aspas em volta do que é texto", "Quotes around what is text")),
    ],
    "exercicios": [
        esc(P("Em A2 está **ROB** e em B2 está **42**. O que **=A2&\" \"&B2** mostra?", "A2 holds **ROB** and B2 holds **42**. What does **=A2&\" \"&B2** show?"), [
            op("ROB 42", "ROB 42", True, "Isso: o espaço entre aspas entrou no meio.", "Right: the space in quotes went in the middle."),
            op("ROB42", "ROB42", False, "Esse seria =A2&B2. O \" \" acrescenta um espaço.", "That would be =A2&B2. The \" \" adds a space."),
            op("A2 B2", "A2 B2", False, "Sem aspas, A2 é endereço: a fórmula usa o que está dentro da célula.", "Without quotes, A2 is an address: the formula uses what's inside the cell."),
            op("84", "84", False, "O & não soma: ele cola os textos.", "The & doesn't add: it glues the text together.")],
            [P("O & cola um pedaço no outro, na ordem.", "The & glues one piece to the next, in order."),
             P("O que está entre aspas entra igualzinho.", "What's in quotes goes in exactly as written."),
             P("Exemplo resolvido: ROB, depois um espaço, depois 42 → **ROB 42**.", "Worked example: ROB, then a space, then 42 → **ROB 42**.")],
            P("& cola; aspas guardam o texto fixo, inclusive espaços.", "& glues; quotes keep the fixed text, spaces included.")),
        banc(P("Monte os códigos: em **C2**, a sigla, um traço e o número (ROB-42). Depois copie até **C5**.", "Build the codes: in **C2**, the abbreviation, a dash and the number (ROB-42). Then copy down to **C5**."),
             grade(G_JUNTAR, 3, 5, editaveis=["C2:C5"], solucao={"C2": "=A2&\"-\"&B2"}, preencher="C2:C5", variacoes=[{"B3": 9, "A4": "NOZ"}], chips=["&", "\"-\""],
                   erros=[{"formula": "=A2&B2", "fb": P("Quase: faltou o traço no meio. Cole um \"-\" entre a sigla e o número.", "Almost: the dash in the middle is missing. Glue a \"-\" between the abbreviation and the number.")}]),
             [P("A sigla está em A2 e o número em B2.", "The abbreviation is in A2 and the number in B2."),
              P("O traço é texto fixo: vai entre aspas, colado com & dos dois lados.", "The dash is fixed text: it goes in quotes, glued with & on both sides."),
              P("Exemplo resolvido: C2 = **=A2&\"-\"&B2**, copiada até C5.", "Worked example: C2 = **=A2&\"-\"&B2**, copied down to C5.")],
             P("Se a sigla ou o número mudar, o código muda junto. Eu testei trocando um número e uma sigla.", "If the abbreviation or the number changes, the code changes too. I tested it by changing a number and an abbreviation."),
             previsao=prev(P("Se **B3** mudar de 7 para 9, o que acontece com **C3**?", "If **B3** changes from 7 to 9, what happens to **C3**?"),
                           [P("Continua CAR-7", "It stays CAR-7"), P("Vira CAR-9", "It becomes CAR-9"), P("Dá erro", "It shows an error")], 1,
                           P("A fórmula cola o que está na célula agora, então acompanha a mudança.", "The formula glues whatever is in the cell now, so it follows the change."))),
        esc(P("Qual fórmula escreve **Nozes - 12 kg** a partir de A2 (Nozes) e B2 (12)?", "Which formula writes **Walnuts - 12 kg** from A2 (Walnuts) and B2 (12)?"), [
            op("=A2&\" - \"&B2&\" kg\"", "=A2&\" - \"&B2&\" kg\"", True, "Isso: cada pedaço fixo vai entre aspas, com os espaços dentro delas.", "Right: each fixed piece goes in quotes, with the spaces inside them."),
            op("=A2&\" - \"&B2&kg", "=A2&\" - \"&B2&kg", False, "kg sem aspas parece um nome de função ou célula: dá #NOME?.", "kg without quotes looks like a function or cell name: it gives #NAME?."),
            op("=A2+\" - \"+B2+\" kg\"", "=A2+\" - \"+B2+\" kg\"", False, "O + tenta somar texto e dá #VALOR!. Para colar, use &.", "The + tries to add text and gives #VALUE!. To glue, use &.")],
            [P("Quantos pedaços tem o resultado? Nome, \" - \", número, \" kg\".", "How many pieces does the result have? Name, \" - \", number, \" kg\"."),
             P("Todo pedaço fixo vai entre aspas.", "Every fixed piece goes in quotes."),
             P("Exemplo resolvido: **=A2&\" - \"&B2&\" kg\"**.", "Worked example: **=A2&\" - \"&B2&\" kg\"**.")],
            P("Para colar, &; para somar, +. Texto fixo, sempre entre aspas.", "To glue, &; to add, +. Fixed text, always in quotes.")),
    ],
    "diario": P("& junta textos: =A2&\"-\"&B2. O que é fixo (traço, espaço, palavra) vai entre aspas. CONCAT(A2;\"-\";B2) faz o mesmo.", "& joins text: =A2&\"-\"&B2. Whatever is fixed (dash, space, word) goes in quotes. CONCAT(A2,\"-\",B2) does the same."),
}

# ---------------------------------------------------------------------------------------------------
G_CORTAR = tab([COD, P("Sigla", "Abbrev."), P("Estado", "State"), NUM_], ["ROB-0042-SP"], ["CAR-0007-MG"], ["PIC-0130-RS"], ["ROB-0058-SP"])
l_cortar = {
    "id": "recortar-textos", "mundo": "05", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Recortar textos", "Cutting text"),
    "seo": {"slug": "esquerda-direita-ext-texto-excel", "titulo": P("ESQUERDA, DIREITA e EXT.TEXTO no Excel: recortar textos (aula grátis)", "LEFT, RIGHT and MID in Excel: cutting text (free lesson)"),
            "descricao": P("Aprenda a separar partes de um código no Excel com ESQUERDA, DIREITA e EXT.TEXTO, com exercícios grátis numa planilha de verdade.",
                           "Learn to split parts of a code in Excel with LEFT, RIGHT and MID, with free exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("Agora o contrário: o sistema do fornecedor manda tudo grudado, **ROB-0042-SP**. Eu preciso da sigla, do número e do estado em colunas separadas para poder somar e filtrar.",
                 "Now the opposite: the supplier's system sends everything stuck together, **ROB-0042-SP**. I need the abbreviation, the number and the state in separate columns so I can sum and filter."), quem="hazel",
               bancada=ver(G_CORTAR, 4, 5, destaque=["A2"])),
        cartao(P("**ESQUERDA(A2;3)** pega os 3 primeiros caracteres: ROB. **DIREITA(A2;2)** pega os 2 últimos: SP. **EXT.TEXTO(A2;5;4)** começa no 5º caractere e pega 4: 0042. Conte os caracteres a partir do 1, incluindo os traços.",
                 "**LEFT(A2,3)** takes the first 3 characters: ROB. **RIGHT(A2,2)** takes the last 2: SP. **MID(A2,5,4)** starts at the 5th character and takes 4: 0042. Count the characters from 1, dashes included."),
               titulo=P("Três tesouras", "Three pairs of scissors"), formula="=EXT.TEXTO(A2;5;4)",
               termo=(P("Caractere", "Character"), P("Cada letra, número, espaço ou sinal de um texto. ROB-0042-SP tem 11.", "Each letter, digit, space or symbol in a text. ROB-0042-SP has 11."))),
        cartao(P("Um detalhe que engana: o que essas funções devolvem é **texto**, mesmo quando parece número. 0042 recortado fica \"0042\", com os zeros. Para fazer conta, **VALOR(EXT.TEXTO(A2;5;4))** transforma em 42.",
                 "A catch: what these functions return is **text**, even when it looks like a number. 0042 cut out stays \"0042\", zeros included. To do maths, **VALUE(MID(A2,5,4))** turns it into 42."), quem="tamia",
               titulo=P("Recorte é texto", "A cut-out is text")),
    ],
    "exercicios": [
        esc(P("Em A2 está **CAR-0007-MG**. O que **=EXT.TEXTO(A2;5;4)** mostra?", "A2 holds **CAR-0007-MG**. What does **=MID(A2,5,4)** show?"), [
            op("0007", "0007", True, "Isso: a partir do 5º caractere (depois de CAR-), quatro caracteres.", "Right: from the 5th character (after CAR-), four characters."),
            op("-000", "-000", False, "Esse começaria no 4º caractere. Conte: C(1) A(2) R(3) -(4) 0(5).", "That would start at the 4th character. Count: C(1) A(2) R(3) -(4) 0(5)."),
            op("7", "7", False, "Recorte é texto: os zeros da frente ficam.", "A cut-out is text: the leading zeros stay."),
            op("0007-", "0007-", False, "São só 4 caracteres a partir do 5º.", "It's only 4 characters from the 5th.")],
            [P("Conte os caracteres de A2 a partir do 1, incluindo o traço.", "Count A2's characters from 1, including the dash."),
             P("O 5º caractere é o primeiro zero.", "The 5th character is the first zero."),
             P("Exemplo resolvido: C-A-R-(-) são 1 a 4; do 5º, quatro caracteres → **0007**.", "Worked example: C-A-R-(-) are 1 to 4; from the 5th, four characters → **0007**.")],
            P("EXT.TEXTO(texto; início; quantos): o início conta do 1.", "MID(text, start, how many): the start counts from 1.")),
        banc(P("Separe o código: em **B2**, a sigla (3 primeiros caracteres); em **C2**, o estado (2 últimos). Copie as duas até a linha 5.", "Split the code: in **B2**, the abbreviation (first 3 characters); in **C2**, the state (last 2). Copy both down to row 5."),
             grade(G_CORTAR, 4, 5, editaveis=["B2:B5", "C2:C5"], solucao={"B2": "=ESQUERDA(A2;3)", "C2": "=DIREITA(A2;2)"}, preencher=["B2:B5", "C2:C5"],
                   variacoes=[{"A3": "NOZ-0011-BA"}], chips=["ESQUERDA(", "DIREITA(", "EXT.TEXTO("],
                   erros=[{"formula": "=ESQUERDA(A2;2)", "fb": P("A sigla tem 3 letras: ESQUERDA(A2;3).", "The abbreviation has 3 letters: LEFT(A2,3).")},
                          {"formula": "=DIREITA(A2;3)", "fb": P("Com 3, vem o traço junto (-SP). O estado são os 2 últimos.", "With 3, the dash comes along (-SP). The state is the last 2.")}]),
             [P("A sigla está no começo do texto (esquerda); o estado, no fim (direita).", "The abbreviation is at the start of the text (left); the state, at the end (right)."),
              P("ESQUERDA(texto; quantos) e DIREITA(texto; quantos).", "LEFT(text, how many) and RIGHT(text, how many)."),
              P("Exemplo resolvido: B2 = **=ESQUERDA(A2;3)**, C2 = **=DIREITA(A2;2)**, as duas copiadas até a linha 5.", "Worked example: B2 = **=LEFT(A2,3)**, C2 = **=RIGHT(A2,2)**, both copied down to row 5.")],
             P("Agora dá para filtrar por estado e por fornecedor. Testei com um código novo (NOZ-0011-BA).", "Now you can filter by state and by supplier. I tested it with a new code (NOZ-0011-BA).")),
        banc(P("Em **D2**, o número do pedido como **número** de verdade (42, sem os zeros), e copie até **D5**. Use EXT.TEXTO para recortar e VALOR para transformar.", "In **D2**, the order number as a real **number** (42, without the zeros), and copy down to **D5**. Use MID to cut and VALUE to convert."),
             grade({**G_CORTAR, "B2": "=ESQUERDA(A2;3)", "C2": "=DIREITA(A2;2)", "B3": "=ESQUERDA(A3;3)", "C3": "=DIREITA(A3;2)", "B4": "=ESQUERDA(A4;3)", "C4": "=DIREITA(A4;2)", "B5": "=ESQUERDA(A5;3)", "C5": "=DIREITA(A5;2)"},
                   4, 5, editaveis=["D2:D5"], solucao={"D2": "=VALOR(EXT.TEXTO(A2;5;4))"}, preencher="D2:D5", variacoes=[{"A2": "ROB-0099-SP"}], chips=["VALOR(", "EXT.TEXTO("],
                   erros=[{"formula": "=EXT.TEXTO(A2;5;4)", "fb": P("O recorte está certo, mas ficou texto (0042). Envolva com VALOR(...) para virar o número 42.", "The cut is right, but it stayed text (0042). Wrap it in VALUE(...) to become the number 42.")}]),
             [P("Primeiro recorte: o número começa no 5º caractere e tem 4.", "First cut: the number starts at the 5th character and has 4."),
              P("Depois transforme: VALOR(recorte).", "Then convert: VALUE(cut)."),
              P("Exemplo resolvido: D2 = **=VALOR(EXT.TEXTO(A2;5;4))**, copiada até D5.", "Worked example: D2 = **=VALUE(MID(A2,5,4))**, copied down to D5.")],
             P("Número de verdade fica à direita da célula e entra em SOMA e MÉDIA.", "A real number sits on the right of the cell and works in SUM and AVERAGE.")),
    ],
    "diario": P("ESQUERDA(t;n) os n primeiros; DIREITA(t;n) os n últimos; EXT.TEXTO(t;início;n) do meio. O resultado é texto: VALOR(...) transforma em número.", "LEFT(t,n) the first n; RIGHT(t,n) the last n; MID(t,start,n) from the middle. The result is text: VALUE(...) turns it into a number."),
}

# ---------------------------------------------------------------------------------------------------
PEDIDO, PEDIDO_EM, CHEGOU, DIAS_ = P("Pedido", "Order"), P("Pedido em", "Ordered on"), P("Chegou em", "Arrived on"), P("Dias", "Days")
G_DATAS = tab([PEDIDO, PEDIDO_EM, CHEGOU, DIAS_], ["ROB-42", "2026-03-02", "2026-03-09"], ["CAR-7", "2026-03-05", "2026-03-20"], ["PIC-130", "2026-03-10", "2026-03-12"], ["ROB-58", "2026-03-25", "2026-04-06"])
FMT_DATAS = {"B": "data", "C": "data"}
l_datas = {
    "id": "datas-sao-numeros", "mundo": "05", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Datas são números", "Dates are numbers"),
    "seo": {"slug": "calcular-dias-entre-datas-excel", "titulo": P("Como calcular dias entre duas datas no Excel (aula grátis)", "How to calculate days between two dates in Excel (free lesson)"),
            "descricao": P("Entenda por que datas são números no Excel, como subtrair datas para contar dias e usar DATA, ANO e MÊS, com exercícios grátis numa planilha de verdade.",
                           "Understand why dates are numbers in Excel, how to subtract dates to count days and use DATE, YEAR and MONTH, with free exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("Quero saber quantos dias cada pedido levou para chegar. Fazer na mão, contando no calendário, é pedir para errar. A boa notícia: a planilha sabe fazer conta com datas.",
                 "I want to know how many days each order took to arrive. Doing it by hand, counting on the calendar, is asking for mistakes. The good news: the spreadsheet knows how to do maths with dates."), quem="hazel",
               bancada=ver(G_DATAS, 4, 5, formatos=FMT_DATAS)),
        cartao(P("Por trás do formato, toda data é um **número de série**: um contador de dias em que 1 é 01/01/1900. Para datas de hoje, é o mesmo que contar os dias desde **30/12/1899**. 02/03/2026 é 46083; 09/03/2026 é 46090. Então **=C2-B2** dá **7**: sete dias.",
                 "Behind the format, every date is a **serial number**: a day counter where 1 is 1 Jan 1900. For present-day dates, it's the same as counting the days since **30 Dec 1899**. 2 Mar 2026 is 46083; 9 Mar 2026 is 46090. So **=C2-B2** gives **7**: seven days."),
               titulo=P("Uma data é um dia contado", "A date is a counted day"), formula="=C2-B2",
               termo=(P("Número de série", "Serial number"), P("O número que a planilha guarda por trás de uma data: na prática, dias desde 30/12/1899. O formato só muda a aparência.", "The number the spreadsheet keeps behind a date: in practice, days since 30 Dec 1899. The format only changes how it looks."))),
        cartao(P("Como é número, dá para somar: **=B2+30** é a data 30 dias depois. E dá para desmontar: **ANO(B2)** dá 2026, **MÊS(B2)** dá 3, **DIA(B2)** dá 2. Para montar uma data a partir das partes: **DATA(2026;3;2)**.",
                 "Since it's a number, you can add to it: **=B2+30** is the date 30 days later. And you can take it apart: **YEAR(B2)** gives 2026, **MONTH(B2)** gives 3, **DAY(B2)** gives 2. To build a date from its parts: **DATE(2026,3,2)**."),
               titulo=P("Somar, desmontar, montar", "Add, take apart, build")),
    ],
    "exercicios": [
        esc(P("A célula B2 mostra **05/03/2026**. O que **=B2+30** mostra, com formato de data?", "Cell B2 shows **5 Mar 2026**. What does **=B2+30** show, formatted as a date?"), [
            op("04/04/2026", "Apr 4, 2026", True, "Isso: março tem 31 dias, então 30 dias depois de 5 de março é 4 de abril.", "Right: March has 31 days, so 30 days after 5 March is 4 April."),
            op("05/04/2026", "Apr 5, 2026", False, "Somar 30 dias não é o mesmo que somar um mês: março tem 31 dias.", "Adding 30 days isn't the same as adding a month: March has 31 days."),
            op("35/03/2026", "Mar 35, 2026", False, "A planilha conta dias de verdade e vira o mês sozinha.", "The spreadsheet counts real days and rolls the month over by itself."),
            op("#VALOR!", "#VALUE!", False, "Data é número, então dá para somar sem erro.", "A date is a number, so you can add to it without an error.")],
            [P("A data é um número de dias. Somar 30 é andar 30 dias.", "The date is a number of days. Adding 30 means moving 30 days."),
             P("Março tem 31 dias: do dia 5 ao 31 são 26; faltam 4.", "March has 31 days: from the 5th to the 31st is 26; 4 to go."),
             P("Exemplo resolvido: 5/3 + 26 = 31/3; mais 4 = **04/04/2026**.", "Worked example: 5 Mar + 26 = 31 Mar; plus 4 = **4 Apr 2026**.")],
            P("Data + número = outra data. Data − data = dias.", "Date + number = another date. Date − date = days.")),
        banc(P("Em **D2**, quantos dias o pedido levou para chegar (chegada menos pedido). Copie até **D5**.", "In **D2**, how many days the order took to arrive (arrival minus order). Copy down to **D5**."),
             grade(G_DATAS, 4, 5, editaveis=["D2:D5"], solucao={"D2": "=C2-B2"}, preencher="D2:D5", variacoes=[{"C3": "2026-03-31"}], formatos=FMT_DATAS,
                   erros=[{"formula": "=B2-C2", "fb": P("A conta saiu negativa: é a chegada (mais tarde) menos o pedido (mais cedo), =C2-B2.", "The result came out negative: it's the arrival (later) minus the order (earlier), =C2-B2.")}]),
             [P("Datas se subtraem como números.", "Dates subtract like numbers."),
              P("A data mais tarde vem primeiro na conta.", "The later date comes first in the sum."),
              P("Exemplo resolvido: D2 = **=C2-B2** (7 dias), copiada até D5.", "Worked example: D2 = **=C2-B2** (7 days), copied down to D5.")],
             P("O CAR-7 levou 15 dias: dá para cobrar o fornecedor com o número na mão.", "CAR-7 took 15 days: now you can chase the supplier with the number in hand."),
             previsao=prev(P("Quantos dias o pedido **PIC-130** levou (10/03 a 12/03)?", "How many days did order **PIC-130** take (10 Mar to 12 Mar)?"),
                           [P("2", "2"), P("3", "3"), P("12", "12")], 0, P("12 − 10 = 2: conta-se a diferença, não os dois dias das pontas.", "12 − 10 = 2: you count the difference, not both end days."))),
        num(P("Qual é o **MÊS** de 25/03/2026 + 10 dias? (responda com o número do mês)", "What is the **MONTH** of 25 Mar 2026 + 10 days? (answer with the month's number)"), 4,
            [P("Some 10 dias primeiro; depois veja o mês.", "Add 10 days first; then look at the month."),
             P("De 25/03 até 31/03 são 6 dias; sobram 4.", "From 25 Mar to 31 Mar is 6 days; 4 left over."),
             P("Exemplo resolvido: 25/03 + 10 = 04/04/2026; MÊS(...) = **4**.", "Worked example: 25 Mar + 10 = 4 Apr 2026; MONTH(...) = **4**.")],
            P("MÊS(data) devolve o número do mês, de 1 a 12.", "MONTH(date) returns the month's number, from 1 to 12."),
            erros=[erro(3, "Março acaba no dia 31: 25 + 10 passa para abril.", "March ends on the 31st: 25 + 10 rolls into April.")], formula="=MÊS(DATA(2026;3;25)+10)"),
    ],
    "diario": P("Data é número de série (na prática, dias desde 30/12/1899). Data − data = dias; data + n = n dias depois. ANO, MÊS, DIA desmontam; DATA(a;m;d) monta.", "A date is a serial number (in practice, days since 30 Dec 1899). Date − date = days; date + n = n days later. YEAR, MONTH, DAY take it apart; DATE(y,m,d) builds it."),
}

# ---------------------------------------------------------------------------------------------------
G_PRAZO = {**tab([PEDIDO, PEDIDO_EM, P("Dias úteis", "Working days"), P("Entrega", "Delivery")], ["ROB-42", "2026-03-02", 5], ["CAR-7", "2026-03-05", 3], ["PIC-130", "2026-03-27", 5], ["ROB-58", "2026-04-01", 2]),
           "F1": P("Feriados", "Holidays"), "F2": "2026-04-03", "F3": "2026-04-21"}
FMT_PRAZO = {"B": "data", "D": "data", "F": "data"}
l_prazos = {
    "id": "prazos-e-dias-uteis", "mundo": "05", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Prazos e dias úteis", "Deadlines and working days"),
    "seo": {"slug": "dias-uteis-excel-diatrabalho", "titulo": P("Dias úteis no Excel: DIATRABALHO e DIATRABALHOTOTAL (aula grátis)", "Working days in Excel: WORKDAY and NETWORKDAYS (free lesson)"),
            "descricao": P("Aprenda a calcular prazos em dias úteis no Excel, pulando fins de semana e feriados, com DIATRABALHO e DIATRABALHOTOTAL. Exercícios grátis numa planilha de verdade.",
                           "Learn to calculate deadlines in working days in Excel, skipping weekends and holidays, with WORKDAY and NETWORKDAYS. Free exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("O fornecedor promete entregar em **5 dias úteis**. A Tâmia somou **=B2+5** e marcou a entrega para um sábado. Fornecedor não entrega no fim de semana, nem no feriado.",
                 "The supplier promises delivery in **5 working days**. Tâmia added **=B2+5** and set the delivery on a Saturday. Suppliers don't deliver at weekends, nor on holidays."), quem="tamia",
               bancada=ver(G_PRAZO, 6, 5, formatos=FMT_PRAZO, destaque=["B2", "C2"])),
        cartao(P("**DIATRABALHO(início; dias; feriados)** anda só pelos dias úteis: pula sábado, domingo e as datas da lista de feriados. **=DIATRABALHO(B2;C2;$F$2:$F$3)** dá a data certa de entrega. Os feriados ficam presos com $ porque a lista é a mesma para todos.",
                 "**WORKDAY(start, days, holidays)** moves only through working days: it skips Saturday, Sunday and the dates in the holiday list. **=WORKDAY(B2,C2,$F$2:$F$3)** gives the right delivery date. The holidays are locked with $ because the list is the same for everyone."),
               titulo=P("Contar só dias de trabalho", "Counting only working days"), formula="=DIATRABALHO(B2;C2;$F$2:$F$3)"),
        cartao(P("O caminho inverso: quantos dias úteis existem entre duas datas? **DIATRABALHOTOTAL(início; fim; feriados)** conta, incluindo as duas pontas. De segunda 02/03 a sexta 13/03 são **10** dias úteis.",
                 "The reverse: how many working days are there between two dates? **NETWORKDAYS(start, end, holidays)** counts them, including both ends. From Monday 2 Mar to Friday 13 Mar there are **10** working days."),
               titulo=P("E quantos dias úteis cabem?", "And how many working days fit?"),
               termo=(P("Dia útil", "Working day"), P("Segunda a sexta, menos os feriados que você listar.", "Monday to Friday, minus the holidays you list."))),
    ],
    "exercicios": [
        esc(P("O pedido saiu numa **sexta-feira**, com prazo de **1 dia útil**. Quando chega?", "The order went out on a **Friday**, with a deadline of **1 working day**. When does it arrive?"), [
            op("Na segunda-feira", "On Monday", True, "Isso: sábado e domingo não contam.", "Right: Saturday and Sunday don't count."),
            op("No sábado", "On Saturday", False, "Esse é o =B2+1, que conta o fim de semana.", "That's =B2+1, which counts the weekend."),
            op("Na própria sexta", "That same Friday", False, "O dia de saída não conta: o prazo começa no dia seguinte.", "The day it leaves doesn't count: the deadline starts the next day.")],
            [P("Quais dias depois da sexta são úteis?", "Which days after Friday are working days?"),
             P("Sábado e domingo são pulados.", "Saturday and Sunday are skipped."),
             P("Exemplo resolvido: sexta + 1 dia útil = **segunda-feira** (se não for feriado).", "Worked example: Friday + 1 working day = **Monday** (if it isn't a holiday).")],
            P("Prazo em dias úteis pede DIATRABALHO, não soma simples.", "A deadline in working days calls for WORKDAY, not a simple addition.")),
        banc(P("Em **D2**, a data de entrega: a data do pedido mais os dias úteis, pulando fins de semana e os feriados de **F2:F3**. Copie até **D5**.", "In **D2**, the delivery date: the order date plus the working days, skipping weekends and the holidays in **F2:F3**. Copy down to **D5**."),
             grade(G_PRAZO, 6, 5, editaveis=["D2:D5"], solucao={"D2": "=DIATRABALHO(B2;C2;$F$2:$F$3)"}, preencher="D2:D5", variacoes=[{"F2": "2026-03-04"}, {"C3": 6}],
                   formatos=FMT_PRAZO, chips=["DIATRABALHO(", "$"], exige={"funcao": "WORKDAY"},
                   erros=[{"formula": "=B2+C2", "fb": P("Soma simples conta sábado e domingo. Use DIATRABALHO(B2;C2;$F$2:$F$3).", "A plain addition counts Saturday and Sunday. Use WORKDAY(B2,C2,$F$2:$F$3).")},
                          {"formula": "=DIATRABALHO(B2;C2)", "fb": P("Faltaram os feriados: acrescente $F$2:$F$3 como terceiro argumento.", "The holidays are missing: add $F$2:$F$3 as the third argument.")},
                          {"formula": "=DIATRABALHO(B2;C2;F2:F3)", "fb": P("A primeira está certa, mas ao copiar a lista de feriados andou junto. Prenda com $F$2:$F$3.", "The first one is right, but when copied the holiday list moved along. Lock it with $F$2:$F$3.")}]),
             [P("DIATRABALHO(início; dias; feriados).", "WORKDAY(start, days, holidays)."),
              P("Os feriados são sempre F2:F3: prenda com $.", "The holidays are always F2:F3: lock them with $."),
              P("Exemplo resolvido: D2 = **=DIATRABALHO(B2;C2;$F$2:$F$3)**, copiada até D5.", "Worked example: D2 = **=WORKDAY(B2,C2,$F$2:$F$3)**, copied down to D5.")],
             P("Repare no PIC-130: o feriado de 03/04 empurrou a entrega. Eu testei mudando um feriado e um prazo.", "Look at PIC-130: the 3 April holiday pushed the delivery back. I tested it by changing a holiday and a deadline."),
             previsao=prev(P("O **ROB-42** saiu na segunda 02/03 com 5 dias úteis. Em que dia chega?", "**ROB-42** went out on Monday 2 Mar with 5 working days. What day does it arrive?"),
                           [P("Sábado 07/03", "Saturday 7 Mar"), P("Segunda 09/03", "Monday 9 Mar"), P("Sexta 06/03", "Friday 6 Mar")], 1,
                           P("Terça a sexta são 4 dias úteis; o 5º é a segunda seguinte.", "Tuesday to Friday is 4 working days; the 5th is the following Monday."))),
        num(P("Quantos dias úteis há de **segunda 02/03/2026** a **sexta 13/03/2026**, sem feriados, contando as duas pontas?", "How many working days are there from **Monday 2 Mar 2026** to **Friday 13 Mar 2026**, with no holidays, counting both ends?"), 10,
            [P("São duas semanas de segunda a sexta.", "It's two weeks, Monday to Friday."),
             P("Cada semana tem 5 dias úteis.", "Each week has 5 working days."),
             P("Exemplo resolvido: 5 + 5 = **10**, que é o que =DIATRABALHOTOTAL(…) devolve.", "Worked example: 5 + 5 = **10**, which is what =NETWORKDAYS(…) returns.")],
            P("DIATRABALHOTOTAL conta os dias úteis incluindo o primeiro e o último.", "NETWORKDAYS counts the working days including the first and the last."),
            erros=[erro(12, "12 é a diferença em dias corridos (13 − 2 + 1 = 12 inclui o fim de semana). Tire sábado e domingo.", "12 is the difference in calendar days (13 − 2 + 1 = 12 includes the weekend). Take out Saturday and Sunday."),
                   erro(11, "11 é 13 − 2, em dias corridos. Conte só de segunda a sexta.", "11 is 13 − 2, in calendar days. Count only Monday to Friday.")],
            formula="=DIATRABALHOTOTAL(DATA(2026;3;2);DATA(2026;3;13))"),
    ],
    "diario": P("DIATRABALHO(início;dias;feriados) dá a data depois de n dias úteis. DIATRABALHOTOTAL(início;fim;feriados) conta os dias úteis entre duas datas. Prenda a lista de feriados com $.", "WORKDAY(start,days,holidays) gives the date after n working days. NETWORKDAYS(start,end,holidays) counts the working days between two dates. Lock the holiday list with $."),
}

# ---------------------------------------------------------------------------------------------------
G_DESAF = tab([P("Código bruto", "Raw code"), PEDIDO_EM, CHEGOU, P("Sigla", "Abbrev."), P("Etiqueta", "Label"), DIAS_],
              ["rob-0042-SP", "2026-03-02", "2026-03-09"], ["car-0007-MG", "2026-03-05", "2026-03-20"], ["pic-0130-RS", "2026-03-10", "2026-03-12"], ["rob-0058-SP", "2026-03-25", "2026-04-06"])
d_text = {
    "id": "desafio-codigos-e-prazos", "mundo": "05", "tipo": "desafio", "minutos": 8, "quem": "hazel",
    "titulo": P("Desafio: códigos e prazos", "Challenge: codes and deadlines"),
    "exercicios": [
        banc(P("O sistema mandou as siglas em minúsculas. Em **D2**, a sigla em MAIÚSCULAS (os 3 primeiros caracteres). Em **E2**, a etiqueta: sigla maiúscula, traço e estado (ROB-SP). Em **F2**, os dias que o pedido levou. Copie as três até a linha 5.",
                  "The system sent the abbreviations in lower case. In **D2**, the abbreviation in CAPITALS (the first 3 characters). In **E2**, the label: capital abbreviation, dash and state (ROB-SP). In **F2**, the days the order took. Copy all three down to row 5."),
             grade(G_DESAF, 6, 5, editaveis=["D2:D5", "E2:E5", "F2:F5"], solucao={"D2": "=MAIÚSCULA(ESQUERDA(A2;3))", "E2": "=D2&\"-\"&DIREITA(A2;2)", "F2": "=C2-B2"},
                   preencher=["D2:D5", "E2:E5", "F2:F5"], variacoes=[{"A3": "noz-0011-BA", "C4": "2026-03-17"}], formatos={"B": "data", "C": "data"},
                   chips=["MAIÚSCULA(", "ESQUERDA(", "DIREITA(", "&"]),
             [P("MAIÚSCULA(texto) põe tudo em maiúsculas; dá para usar por fora do ESQUERDA.", "UPPER(text) puts everything in capitals; you can wrap it around LEFT."),
              P("A etiqueta pode reaproveitar D2: D2 & \"-\" & os 2 últimos de A2. Os dias são chegada menos pedido.", "The label can reuse D2: D2 & \"-\" & the last 2 of A2. The days are arrival minus order."),
              P("Exemplo resolvido: D2 = **=MAIÚSCULA(ESQUERDA(A2;3))**; E2 = **=D2&\"-\"&DIREITA(A2;2)**; F2 = **=C2-B2**; as três copiadas até a linha 5.",
                "Worked example: D2 = **=UPPER(LEFT(A2,3))**; E2 = **=D2&\"-\"&RIGHT(A2,2)**; F2 = **=C2-B2**; all three copied down to row 5.")],
             P("Códigos padronizados e prazos medidos: o caderno da Hazel já fala a mesma língua do fornecedor.", "Standardised codes and measured deadlines: Hazel's book now speaks the supplier's language.")),
        esc(P("A Tâmia quer o prazo de um pedido que sai hoje com **10 dias úteis** e escreveu **=HOJE()+10**. O que está errado?", "Tâmia wants the deadline for an order leaving today with **10 working days** and wrote **=TODAY()+10**. What's wrong?"), [
            op("Conta 10 dias corridos, com fins de semana; o certo é DIATRABALHO(HOJE();10)", "It counts 10 calendar days, weekends included; the right one is WORKDAY(TODAY(),10)", True, "Isso: dias úteis pedem DIATRABALHO, e os feriados podem entrar no terceiro argumento.", "Right: working days call for WORKDAY, and holidays can go in the third argument."),
            op("HOJE() não pode entrar em conta: é preciso digitar a data de hoje à mão e depois somar", "TODAY() can't be used in maths: you need to type today's date by hand and then add 10", False, "Pode: HOJE() devolve o número de série de hoje.", "It can: TODAY() returns today's serial number."),
            op("Nada: dá no mesmo", "Nothing: it's the same", False, "Dez dias corridos são só uns 8 dias úteis: a entrega ficaria cedo demais.", "Ten calendar days are only about 8 working days: the delivery would be too early.")],
            [P("10 dias úteis são 2 semanas de trabalho.", "10 working days are 2 working weeks."),
             P("=HOJE()+10 inclui sábados e domingos.", "=TODAY()+10 includes Saturdays and Sundays."),
             P("Exemplo resolvido: **=DIATRABALHO(HOJE();10)** pula os fins de semana.", "Worked example: **=WORKDAY(TODAY(),10)** skips the weekends.")],
            P("HOJE() muda todo dia: ótimo para prazos vivos, ruim para registros que não podem mudar.", "TODAY() changes every day: great for live deadlines, bad for records that must not change.")),
    ],
}

LICOES = [l_juntar, l_cortar, l_datas, l_prazos]
DESAFIO = d_text

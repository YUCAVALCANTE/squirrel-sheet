"""Mundo 09 · Clean: espaços sobrando, duplicatas, texto que parece número, validação e listas suspensas."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, grade, ver, tab

COR = "#4A7F3C"
TEMA = (P("Limpeza", "Cleaning"),
        P("A planilha de vendas veio do sistema antigo cheia de espaços invisíveis, linhas repetidas e números que são texto. Antes de confiar em qualquer total, você limpa os dados e põe regras para os erros não voltarem.",
          "The sales sheet came from the old system full of invisible spaces, repeated rows and numbers that are text. Before trusting any total, you clean the data and set rules so the errors don't come back."))

CLI, CLI_L, VAL, LIMPO = P("Cliente", "Customer"), P("Cliente limpo", "Clean customer"), P("Valor", "Amount"), P("Valor limpo", "Clean amount")

# ---------------------------------------------------------------------------------------------------
G_ESP = {**tab([CLI, CLI_L], ["  Bosque Alto"], ["Bosque  Alto "], ["Vila Musgo"], [" vila musgo"], ["Toca da Lebre  "]), "D1": P("Pedidos do Bosque Alto", "Bosque Alto orders")}
l_arrumar = {
    "id": "arrumar-espacos", "mundo": "09", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("ARRUMAR e espaços invisíveis", "TRIM and invisible spaces"),
    "seo": {"slug": "arrumar-excel-tirar-espacos", "titulo": P("Como tirar espaços extras no Excel com ARRUMAR (aula grátis)", "How to remove extra spaces in Excel with TRIM (free lesson)"),
            "descricao": P("Aprenda a limpar espaços sobrando no começo, no fim e no meio de textos com ARRUMAR, e a padronizar nomes com PRI.MAIÚSCULA. Aula grátis de Excel com exercícios.",
                           "Learn to clean extra spaces at the start, end and middle of text with TRIM, and to standardise names with PROPER. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("Contei os pedidos do cliente **Bosque Alto** com CONT.SE e deu 0. Mas ele está ali, duas vezes! O problema não aparece na tela: são **espaços** sobrando no começo, no fim ou dobrados no meio.",
                 "I counted the orders from customer **Bosque Alto** with COUNTIF and got 0. But it's right there, twice! The problem doesn't show on screen: it's extra **spaces** at the start, the end or doubled in the middle."), quem="hazel",
               bancada=ver(G_ESP, 2, 6)),
        cartao(P("**ARRUMAR(texto)** tira os espaços do começo e do fim e deixa um espaço só entre as palavras. **=ARRUMAR(A2)** transforma \"  Bosque Alto\" em \"Bosque Alto\". Para descobrir um espaço escondido, **NÚM.CARACT(A2)** conta os caracteres: \"Bosque Alto\" tem 11.",
                 "**TRIM(text)** removes spaces at the start and end and leaves a single space between words. **=TRIM(A2)** turns \"  Bosque Alto\" into \"Bosque Alto\". To find a hidden space, **LEN(A2)** counts the characters: \"Bosque Alto\" has 11."),
               titulo=P("ARRUMAR põe ordem", "TRIM tidies up"), formula="=ARRUMAR(A2)",
               termo=(P("Limpeza de dados", "Data cleaning"), P("Corrigir o formato dos dados (espaços, maiúsculas, tipos, repetidos) antes de calcular, para as fórmulas não errarem caladas.", "Fixing the format of the data (spaces, capitals, types, repeats) before calculating, so formulas don't fail silently."))),
        cartao(P("Às vezes o problema é maiúscula: \"vila musgo\" e \"Vila Musgo\". CONT.SE não liga para maiúsculas, mas um relatório fica feio. **PRI.MAIÚSCULA(ARRUMAR(A2))** limpa e ainda põe a primeira letra de cada palavra em maiúscula.",
                 "Sometimes the problem is capitals: \"vila musgo\" and \"Vila Musgo\". COUNTIF ignores case, but a report looks messy. **PROPER(TRIM(A2))** cleans up and capitalises the first letter of each word too."),
               titulo=P("E as maiúsculas", "And the capitals")),
    ],
    "exercicios": [
        num(P("Quantos caracteres tem **\"  Bosque Alto\"** (dois espaços antes)?", "How many characters does **\"  Bosque Alto\"** have (two spaces before)?"), 13,
            [P("\"Bosque Alto\" tem 11 caracteres, contando o espaço do meio.", "\"Bosque Alto\" has 11 characters, counting the space in the middle."),
             P("Some os espaços do começo.", "Add the spaces at the start."),
             P("Exemplo resolvido: 11 + 2 = **13**. É assim que NÚM.CARACT denuncia o espaço invisível.", "Worked example: 11 + 2 = **13**. That's how LEN gives away the invisible space.")],
            P("Se NÚM.CARACT der mais do que você conta na tela, tem espaço escondido.", "If LEN gives more than you count on screen, there's a hidden space."),
            erros=[erro(11, "11 é sem os dois espaços da frente. Eles contam.", "11 is without the two leading spaces. They count.")], formula="=NÚM.CARACT(\"  Bosque Alto\")"),
        banc(P("Em **B2**, o nome do cliente limpo: sem espaços sobrando e com a primeira letra de cada palavra maiúscula. Copie até **B6**. Depois, em **D2**, conte quantos pedidos tem o **Bosque Alto** usando a coluna limpa.",
                  "In **B2**, the clean customer name: no extra spaces and each word starting with a capital. Copy down to **B6**. Then, in **D2**, count how many orders **Bosque Alto** has using the clean column."),
             grade(G_ESP, 4, 6, editaveis=["B2:B6", "D2"], solucao={"B2": "=PRI.MAIÚSCULA(ARRUMAR(A2))", "D2": "=CONT.SE(B2:B6;\"Bosque Alto\")"}, preencher="B2:B6",
                   variacoes=[{"A4": " bosque   alto"}], chips=["PRI.MAIÚSCULA(", "ARRUMAR(", "CONT.SE("],
                   erros=[{"formula": "=ARRUMAR(A2)", "fb": P("Os espaços saíram. Falta a maiúscula: envolva com PRI.MAIÚSCULA(...).", "The spaces are gone. The capitals are missing: wrap it in PROPER(...).")},
                          {"formula": "=CONT.SE(A2:A6;\"Bosque Alto\")", "fb": P("Na coluna original os espaços atrapalham e dá 0. Conte na coluna limpa, B2:B6.", "In the original column the spaces get in the way and you get 0. Count in the clean column, B2:B6.")}]),
             [P("Primeiro ARRUMAR, depois PRI.MAIÚSCULA por fora.", "First TRIM, then PROPER around it."),
              P("Para contar, CONT.SE na coluna B com o nome certinho.", "To count, COUNTIF on column B with the exact name."),
              P("Exemplo resolvido: B2 = **=PRI.MAIÚSCULA(ARRUMAR(A2))** até B6; D2 = **=CONT.SE(B2:B6;\"Bosque Alto\")**.", "Worked example: B2 = **=PROPER(TRIM(A2))** down to B6; D2 = **=COUNTIF(B2:B6,\"Bosque Alto\")**.")],
             P("Agora dá 2 (e 3 quando testei com um \" bosque   alto\" a mais). O dado sujo fica guardado em A; a conta usa B.", "Now it's 2 (and 3 when I tested with an extra \" bosque   alto\"). The dirty data stays in A; the sum uses B."),
             previsao=prev(P("Antes de limpar, quanto dá **=CONT.SE(A2:A6;\"Bosque Alto\")**?", "Before cleaning, what does **=COUNTIF(A2:A6,\"Bosque Alto\")** give?"),
                           [P("0", "0"), P("1", "1"), P("2", "2")], 0, P("As duas linhas do Bosque Alto têm espaços a mais, então nenhuma bate.", "Both Bosque Alto rows have extra spaces, so neither matches."))),
        esc(P("Por que é melhor limpar numa **coluna nova** com fórmula, em vez de corrigir à mão a coluna original?", "Why is it better to clean in a **new column** with a formula, instead of fixing the original column by hand?"), [
            op("Porque o original fica guardado para conferir, e o próximo arquivo é limpo do mesmo jeito sozinho", "Because the original is kept for checking, and the next file gets cleaned the same way by itself", True, "Isso: a limpeza vira uma regra, não um trabalho que se repete.", "Right: cleaning becomes a rule, not a chore that repeats."),
            op("Porque ARRUMAR não funciona na coluna original", "Because TRIM doesn't work on the original column", False, "Funciona: ela lê a original e escreve o resultado ao lado.", "It works: it reads the original and writes the result next to it."),
            op("Porque a coluna nova ocupa menos espaço, e a planilha abre bem mais rápido quando não há correções", "Because the new column takes less space, and the spreadsheet opens much faster with no corrections", False, "Ocupa mais, e vale a pena.", "It takes more, and it's worth it.")],
            [P("O que acontece com o arquivo do mês que vem?", "What happens with next month's file?"),
             P("E se a limpeza errar, dá para comparar com o quê?", "And if the cleaning goes wrong, what can you compare it with?"),
             P("Exemplo resolvido: a fórmula **repete a limpeza** e o **original fica** para conferência.", "Worked example: the formula **repeats the cleaning** and the **original stays** for checking.")],
            P("Limpeza com fórmula é repetível e auditável.", "Cleaning with formulas is repeatable and auditable.")),
    ],
    "diario": P("ARRUMAR tira espaços do começo, do fim e dobrados. NÚM.CARACT denuncia espaço escondido. PRI.MAIÚSCULA padroniza. Limpe em coluna nova, com fórmula.", "TRIM removes leading, trailing and doubled spaces. LEN gives away hidden spaces. PROPER standardises. Clean in a new column, with a formula."),
}

# ---------------------------------------------------------------------------------------------------
PED, REP = P("Pedido", "Order"), P("Repetido?", "Repeated?")
G_DUP = tab([PED, CLI, VAL, REP], ["P101", "Bosque Alto", 120], ["P102", "Vila Musgo", 45], ["P103", "Toca da Lebre", 80], ["P102", "Vila Musgo", 45], ["P104", "Bosque Alto", 60], ["P103", "Toca da Lebre", 80])
l_dup = {
    "id": "duplicatas", "mundo": "09", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Duplicatas: achar e remover", "Duplicates: finding and removing"),
    "seo": {"slug": "encontrar-duplicados-excel", "titulo": P("Como encontrar e remover duplicados no Excel com fórmula (aula grátis)", "How to find and remove duplicates in Excel with a formula (free lesson)"),
            "descricao": P("Marque linhas repetidas com CONT.SE, some sem contar duplicatas e entenda o risco de Remover Duplicatas. Aula grátis de Excel com exercícios numa planilha de verdade.",
                           "Flag repeated rows with COUNTIF, sum without counting duplicates and understand the risk of Remove Duplicates. Free Excel lesson with exercises in a real spreadsheet.")},
    "cartoes": [
        cartao(P("O sistema antigo exportou alguns pedidos **duas vezes**. Se eu somar a coluna de valores, a receita do mês sai inflada, e ninguém percebe olhando o total.",
                 "The old system exported some orders **twice**. If I sum the amount column, the month's revenue comes out inflated, and nobody notices by looking at the total."), quem="hazel",
               bancada=ver(G_DUP, 4, 7, formatos={"C": "moeda"}, destaque=["A5", "A7"])),
        cartao(P("O truque da contagem que cresce: **=CONT.SE($A$2:A2;A2)>1**. O início do intervalo fica preso e o fim anda ao copiar. Na linha 5 vira $A$2:A5: conta quantas vezes o pedido apareceu **até ali**. A primeira aparição dá FALSO; as repetidas, VERDADEIRO.",
                 "The growing-count trick: **=COUNTIF($A$2:A2,A2)>1**. The start of the range is locked and the end moves when copied. On row 5 it becomes $A$2:A5: it counts how many times the order has appeared **up to there**. The first appearance gives FALSE; the repeats, TRUE."),
               titulo=P("A contagem que cresce", "The growing count"), formula="=CONT.SE($A$2:A2;A2)>1"),
        cartao(P("O botão **Remover Duplicatas** do Excel apaga as linhas na hora, sem volta depois de salvar, e às vezes apaga o que não era repetido (dois pedidos iguais de verdade). Marcar com fórmula primeiro deixa você **ver** antes de decidir.",
                 "Excel's **Remove Duplicates** button deletes the rows straight away, with no way back after saving, and sometimes deletes what wasn't a repeat (two genuinely identical orders). Flagging with a formula first lets you **see** before deciding."), quem="hazel",
               titulo=P("Marcar antes de apagar", "Flag before deleting")),
    ],
    "exercicios": [
        esc(P("Na coluna de pedidos (P101, P102, P103, P102, P104, P103), quais linhas são **repetições**?", "In the order column (P101, P102, P103, P102, P104, P103), which rows are **repeats**?"), [
            op("A 2ª aparição do P102 e a 2ª do P103", "The 2nd appearance of P102 and the 2nd of P103", True, "Isso: a primeira aparição de cada pedido fica; as seguintes são repetição.", "Right: each order's first appearance stays; the following ones are repeats."),
            op("Todas as linhas do P102 e do P103, até a primeira", "Every P102 and P103 row, even the first ones", False, "Se marcar todas, você perde o pedido inteiro ao remover. Só as cópias são repetição.", "If you flag them all, you lose the whole order when removing. Only the copies are repeats."),
            op("Nenhuma: os valores são diferentes", "None: the amounts are different", False, "Os valores das cópias são iguais (45 e 80). E é o número do pedido que identifica.", "The copies' amounts are the same (45 and 80). And it's the order number that identifies it.")],
            [P("Uma repetição é uma linha cujo pedido já apareceu antes.", "A repeat is a row whose order already appeared earlier."),
             P("A primeira aparição não é repetição.", "The first appearance isn't a repeat."),
             P("Exemplo resolvido: linhas 5 (P102) e 7 (P103) são **as cópias**.", "Worked example: rows 5 (P102) and 7 (P103) are **the copies**.")],
            P("Marque só as cópias, para nunca perder o original.", "Flag only the copies, so you never lose the original.")),
        banc(P("Em **D2**, VERDADEIRO se o pedido já apareceu numa linha **acima**, senão FALSO. Copie até **D7**. Em **F2**, a receita somando só as linhas **não** repetidas.", "In **D2**, TRUE if the order already appeared on a row **above**, otherwise FALSE. Copy down to **D7**. In **F2**, the revenue adding only the rows that are **not** repeats."),
             grade({**G_DUP, "F1": P("Receita real", "Real revenue")}, 6, 7, editaveis=["D2:D7", "F2"], solucao={"D2": "=CONT.SE($A$2:A2;A2)>1", "F2": "=SOMASE(D2:D7;FALSO;C2:C7)"}, preencher="D2:D7",
                   variacoes=[{"A6": "P101"}, {"C3": 50, "C5": 50}], formatos={"C": "moeda", "F2": "moeda"}, chips=["CONT.SE(", "SOMASE(", "FALSO", "$"],
                   erros=[{"formula": "=CONT.SE($A$2:$A$7;A2)>1", "fb": P("Assim a primeira aparição também fica VERDADEIRO, e você somaria zero para esses pedidos. Deixe o fim do intervalo andar: $A$2:A2.", "This way the first appearance also becomes TRUE, and you'd sum zero for those orders. Let the end of the range move: $A$2:A2.")},
                          {"formula": "=SOMA(C2:C7)", "fb": P("Essa é a soma inflada, com as cópias. Some só onde D é FALSO: SOMASE(D2:D7;FALSO;C2:C7).", "That's the inflated sum, with the copies. Add only where D is FALSE: SUMIF(D2:D7,FALSE,C2:C7).")}]),
             [P("D2: CONT.SE de $A$2 até a linha atual, maior que 1.", "D2: COUNTIF from $A$2 to the current row, greater than 1."),
              P("F2: SOMASE com critério FALSO na coluna D, somando a coluna C.", "F2: SUMIF with FALSE as the criterion on column D, summing column C."),
              P("Exemplo resolvido: D2 = **=CONT.SE($A$2:A2;A2)>1** até D7; F2 = **=SOMASE(D2:D7;FALSO;C2:C7)**.", "Worked example: D2 = **=COUNTIF($A$2:A2,A2)>1** down to D7; F2 = **=SUMIF(D2:D7,FALSE,C2:C7)**.")],
             P("305 em vez de 430: a soma ingênua contaria 125 a mais. Testei com outra cópia.", "305 instead of 430: the naive sum would count 125 too much. I tested with another copy."),
             previsao=prev(P("Quanto é a soma **ingênua** de C2:C7, com as cópias?", "What's the **naive** sum of C2:C7, with the copies?"),
                           [P("305", "305"), P("430", "430"), P("125", "125")], 1, P("120 + 45 + 80 + 45 + 60 + 80 = 430. Sem as cópias, 305.", "120 + 45 + 80 + 45 + 60 + 80 = 430. Without the copies, 305."))),
        esc(P("Dois pedidos **diferentes** do mesmo cliente, no mesmo valor e no mesmo dia. O que a coluna \"Repetido?\" deveria comparar?", "Two **different** orders from the same customer, for the same amount on the same day. What should the \"Repeated?\" column compare?"), [
            op("O número do pedido, que identifica cada um", "The order number, which identifies each one", True, "Isso: comparando cliente e valor, você apagaria uma venda de verdade.", "Right: comparing customer and amount, you'd delete a real sale."),
            op("O cliente, o valor e o dia, que juntos bastam", "The customer, the amount and the day, which are enough", False, "Os três podem coincidir em vendas diferentes.", "All three can coincide in different sales."),
            op("Só o valor", "Just the amount", False, "Muitas vendas têm o mesmo valor.", "Many sales have the same amount.")],
            [P("O que torna cada linha única?", "What makes each row unique?"),
             P("Lembre da chave do mundo 07.", "Remember the key from world 07."),
             P("Exemplo resolvido: compare a **chave**, o número do pedido.", "Worked example: compare the **key**, the order number.")],
            P("Duplicata se define pela chave, não pela aparência.", "A duplicate is defined by the key, not by how it looks.")),
    ],
    "diario": P("=CONT.SE($A$2:A2;A2)>1 marca só as cópias. Some com SOMASE(marca;FALSO;valores). Compare pela chave. Marque antes de apagar.", "=COUNTIF($A$2:A2,A2)>1 flags only the copies. Sum with SUMIF(flag,FALSE,amounts). Compare by the key. Flag before deleting."),
}

# ---------------------------------------------------------------------------------------------------
G_TXT = {**tab([PED, VAL, LIMPO], ["P101", "120"], ["P102", 45], ["P103", "'80"], ["P104", "60"], ["P105", 35]), "A7": P("Total", "Total"), "B2": "'120", "B5": "'60"}
l_texto_num = {
    "id": "texto-que-parece-numero", "mundo": "09", "tipo": "licao", "minutos": 6, "quem": "tamia",
    "titulo": P("Texto que parece número", "Text that looks like a number"),
    "seo": {"slug": "numero-como-texto-excel-valor", "titulo": P("Número armazenado como texto no Excel: por que a SOMA não bate e como corrigir (aula grátis)", "Number stored as text in Excel: why SUM doesn't add up and how to fix it (free lesson)"),
            "descricao": P("Entenda por que números importados como texto ficam fora da SOMA, como detectar com ÉNÚM e converter com VALOR. Aula grátis de Excel com exercícios.",
                           "Understand why numbers imported as text are left out of SUM, how to detect them with ISNUMBER and convert them with VALUE. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("A soma dos valores deu **80**, mas na tela eu vejo 120, 45, 80, 60 e 35. Repare no alinhamento: alguns ficaram **à esquerda**. O sistema exportou esses como **texto**, e a SOMA ignora texto sem avisar.",
                 "The sum of the amounts came out as **80**, but on screen I see 120, 45, 80, 60 and 35. Look at the alignment: some are on the **left**. The system exported those as **text**, and SUM ignores text without warning."), quem="tamia",
               bancada=ver({**G_TXT, "B7": "=SOMA(B2:B6)"}, 3, 7, destaque=["B2", "B4", "B5", "B7"])),
        cartao(P("Para descobrir: **=ÉNÚM(B2)** dá VERDADEIRO para número e FALSO para texto. Para consertar: **=VALOR(B2)** transforma o texto \"120\" no número 120 (e deixa os números como estão). Na coluna limpa, a SOMA fecha.",
                 "To find out: **=ISNUMBER(B2)** gives TRUE for a number and FALSE for text. To fix it: **=VALUE(B2)** turns the text \"120\" into the number 120 (and leaves numbers as they are). In the clean column, the SUM adds up."),
               titulo=P("Descobrir e converter", "Detect and convert"), formula="=VALOR(B2)",
               termo=(P("Número como texto", "Number as text"), P("Dígitos guardados como texto: parecem número, ficam à esquerda e são ignorados por SOMA e MÉDIA.", "Digits stored as text: they look like a number, sit on the left and are ignored by SUM and AVERAGE."))),
    ],
    "exercicios": [
        esc(P("Quanto dá **=SOMA(B2:B6)** se só 45 e 35 são números e 120, 80 e 60 são texto?", "What does **=SUM(B2:B6)** give if only 45 and 35 are numbers and 120, 80 and 60 are text?"), [
            op("80", "80", True, "Isso: a SOMA de intervalo ignora texto e soma só 45 + 35.", "Right: SUM over a range ignores text and adds only 45 + 35."),
            op("340", "340", False, "Seria se todos fossem número. Os de texto ficaram de fora.", "It would be if they were all numbers. The text ones were left out."),
            op("#VALOR!", "#VALUE!", False, "A SOMA de intervalo não dá erro com texto: pula. Por isso o problema passa despercebido.", "SUM over a range doesn't error on text: it skips it. That's why the problem goes unnoticed.")],
            [P("SOMA de intervalo pula texto.", "SUM over a range skips text."),
             P("Quais são número de verdade?", "Which are real numbers?"),
             P("Exemplo resolvido: 45 + 35 = **80**.", "Worked example: 45 + 35 = **80**.")],
            P("O perigo não é o erro: é o total errado sem aviso.", "The danger isn't an error: it's a wrong total with no warning.")),
        banc(P("Em **C2**, o valor convertido para número, e copie até **C6**. Em **C7**, o total da coluna limpa.", "In **C2**, the amount converted to a number, and copy down to **C6**. In **C7**, the total of the clean column."),
             grade(G_TXT, 3, 7, editaveis=["C2:C6", "C7"], solucao={"C2": "=VALOR(B2)", "C7": "=SOMA(C2:C6)"}, preencher="C2:C6", variacoes=[{"B3": "'50"}], chips=["VALOR(", "SOMA("],
                   erros=[{"formula": "=B2", "fb": P("Copiar a célula copia o texto junto. Use VALOR(B2) para virar número.", "Copying the cell copies the text too. Use VALUE(B2) to turn it into a number.")}]),
             [P("VALOR(texto) devolve o número.", "VALUE(text) returns the number."),
              P("Depois, SOMA da coluna C.", "Then, SUM of column C."),
              P("Exemplo resolvido: C2 = **=VALOR(B2)** até C6; C7 = **=SOMA(C2:C6)** = 340.", "Worked example: C2 = **=VALUE(B2)** down to C6; C7 = **=SUM(C2:C6)** = 340.")],
             P("340, e todos alinhados à direita: agora são números. Testei com mais um valor que veio como texto.", "340, and all aligned right: now they're numbers. I tested with one more amount that came in as text.")),
        num(P("Num total de 5 vendas, **=CONT.NÚM(B2:B6)** deu **2**. Quantos valores estão como texto?", "In a total of 5 sales, **=COUNT(B2:B6)** gave **2**. How many amounts are stored as text?"), 3,
            [P("CONT.NÚM conta só os números.", "COUNT counts only numbers."),
             P("O resto do intervalo é texto (ou vazio).", "The rest of the range is text (or empty)."),
             P("Exemplo resolvido: 5 − 2 = **3**.", "Worked example: 5 − 2 = **3**.")],
            P("CONT.NÚM menor que o número de linhas é um alarme de números como texto.", "COUNT lower than the number of rows is an alarm for numbers stored as text."),
            erros=[erro(2, "2 são os números de verdade. A pergunta é quantos são texto.", "2 are the real numbers. The question is how many are text.")]),
    ],
    "diario": P("Número como texto fica à esquerda e some da SOMA sem aviso. ÉNÚM detecta, VALOR converte. CONT.NÚM < nº de linhas é alarme.", "A number stored as text sits on the left and drops out of SUM without warning. ISNUMBER detects, VALUE converts. COUNT < number of rows is an alarm."),
}

# ---------------------------------------------------------------------------------------------------
ACEITA, RECUSA = {"id": "aceita", "texto": P("A regra aceita", "The rule accepts")}, {"id": "recusa", "texto": P("A regra recusa", "The rule rejects")}
l_validacao = {
    "id": "validacao-e-listas", "mundo": "09", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Validação e listas suspensas", "Validation and drop-down lists"),
    "seo": {"slug": "validacao-de-dados-lista-suspensa-excel", "titulo": P("Validação de dados e lista suspensa no Excel: impedir erros de digitação (aula grátis)", "Data validation and drop-down lists in Excel: preventing typing errors (free lesson)"),
            "descricao": P("Aprenda a criar regras de validação de dados e listas suspensas no Excel e no Google Planilhas para os erros não entrarem na planilha. Aula grátis com exercícios.",
                           "Learn to create data validation rules and drop-down lists in Excel and Google Sheets so errors don't get into the spreadsheet. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Limpar dá trabalho. Melhor é **não deixar sujar**. A **validação de dados** (no Excel, Dados › Validação de Dados; no Google Planilhas, Dados › Validação de dados) põe uma regra na célula: o que não obedece é recusado na hora da digitação.",
                 "Cleaning is hard work. Better to **not let it get dirty**. **Data validation** (in Excel, Data › Data Validation; in Google Sheets, Data › Data validation) puts a rule on the cell: whatever doesn't follow it is rejected as it's typed."), quem="hazel",
               termo=(P("Validação de dados", "Data validation"), P("Regra presa a uma célula ou intervalo que define o que pode ser digitado: número inteiro, data num período, item de uma lista…", "A rule attached to a cell or range that defines what can be typed: whole number, date in a period, item from a list…"))),
        cartao(P("A regra mais útil é a **lista suspensa**: a célula só aceita um item de uma lista (Sementes, Frutas, Raízes) e mostra uma setinha para escolher. Ninguém mais digita \"Semente\", \"sementes \" ou \"Smentes\", e o CONT.SE nunca mais perde linha.",
                 "The most useful rule is the **drop-down list**: the cell only accepts an item from a list (Seeds, Fruit, Roots) and shows a little arrow to choose from. Nobody types \"Seed\", \"seeds \" or \"Sedes\" anymore, and COUNTIF never loses a row again."),
               titulo=P("A lista suspensa", "The drop-down list")),
        cartao(P("Validação não conserta o que já estava lá: ela só barra o que vem depois. Por isso a ordem é: **limpar** os dados antigos (lições anteriores) e **validar** a entrada dos novos.",
                 "Validation doesn't fix what was already there: it only blocks what comes next. So the order is: **clean** the old data (previous lessons) and **validate** the input of new data."), quem="tamia",
               titulo=P("Limpar o velho, validar o novo", "Clean the old, validate the new")),
    ],
    "exercicios": [
        esc(P("A coluna de categoria só pode ter Sementes, Frutas ou Raízes. Qual regra de validação usar?", "The category column can only hold Seeds, Fruit or Roots. Which validation rule should you use?"), [
            op("Lista, com os três itens", "List, with the three items", True, "Isso: lista suspensa com as opções permitidas.", "Right: a drop-down list with the allowed options."),
            op("Comprimento do texto até 8 caracteres", "Text length up to 8 characters", False, "Deixaria passar \"Smentes\" e barraria nada de útil.", "It would let \"Sedes\" through and block nothing useful."),
            op("Número inteiro", "Whole number", False, "Categoria é texto, não número.", "Category is text, not a number.")],
            [P("Os valores permitidos são poucos e conhecidos.", "The allowed values are few and known."),
             P("Qual regra mostra as opções para escolher?", "Which rule shows the options to choose from?"),
             P("Exemplo resolvido: **Lista** (Sementes; Frutas; Raízes).", "Worked example: **List** (Seeds; Fruit; Roots).")],
            P("Valores conhecidos e poucos: lista suspensa.", "Few known values: drop-down list.")),
        banc(P("A coluna **Quantidade** tem a regra **número inteiro maior ou igual a 0**. Para cada tentativa de digitação, diga se a regra aceita ou recusa.", "The **Quantity** column has the rule **whole number greater than or equal to 0**. For each typing attempt, say whether the rule accepts or rejects it."),
             {"tipo": "classificar", "categorias": [ACEITA, RECUSA], "itens": [
                 {"texto": P("**12**", "**12**"), "certa": "aceita", "fb": P("12 é inteiro e não é negativo.", "12 is whole and not negative.")},
                 {"texto": P("**-3**", "**-3**"), "certa": "recusa", "fb": P("Negativo: menor que 0.", "Negative: less than 0.")},
                 {"texto": P("**2,5**", "**2.5**"), "certa": "recusa", "fb": P("Não é inteiro.", "It isn't whole.")},
                 {"texto": P("**doze**", "**twelve**"), "certa": "recusa", "fb": P("Texto não é número.", "Text isn't a number.")},
                 {"texto": P("**0**", "**0**"), "certa": "aceita", "fb": P("0 entra: a regra é maior **ou igual** a 0.", "0 is allowed: the rule is greater **or equal** to 0.")}]},
             [P("Duas condições: ser inteiro e não ser negativo.", "Two conditions: being whole and not negative."),
              P("O zero é o caso de borda.", "Zero is the edge case."),
              P("Exemplo resolvido: aceita 12 e 0; recusa -3, 2,5 e doze.", "Worked example: accepts 12 and 0; rejects -3, 2.5 and twelve.")],
             P("Testar os casos de borda (0, negativo, decimal, texto) é como se confere uma regra.", "Testing the edge cases (0, negative, decimal, text) is how you check a rule.")),
        esc(P("A planilha já tem 200 linhas com \"semente\", \"Sementes \" e \"Sementes\". Você criou a lista suspensa agora. O que acontece com as linhas antigas?", "The sheet already has 200 rows with \"seed\", \"Seeds \" and \"Seeds\". You created the drop-down list just now. What happens to the old rows?"), [
            op("Continuam como estavam: é preciso limpar à parte", "They stay as they were: they need cleaning separately", True, "Isso: a validação vale para o que for digitado daqui em diante. No Excel, \"Circular dados inválidos\" ajuda a achar as antigas.", "Right: validation applies to what's typed from now on. In Excel, \"Circle Invalid Data\" helps find the old ones."),
            op("São corrigidas sozinhas para o item mais parecido da lista", "They get fixed by themselves, to the closest item in the list", False, "A validação não reescreve dados existentes.", "Validation doesn't rewrite existing data."),
            op("São apagadas", "They get deleted", False, "Nada é apagado.", "Nothing is deleted.")],
            [P("A regra age na hora da digitação.", "The rule acts at the moment of typing."),
             P("As 200 linhas já foram digitadas.", "The 200 rows were already typed."),
             P("Exemplo resolvido: elas **continuam sujas**; limpe com as fórmulas das lições anteriores.", "Worked example: they **stay dirty**; clean them with the formulas from the previous lessons.")],
            P("Validação previne; limpeza corrige. Uma não substitui a outra.", "Validation prevents; cleaning corrects. One doesn't replace the other.")),
    ],
    "diario": P("Validação de dados barra a entrada errada (lista suspensa para valores conhecidos; número inteiro, data, comprimento). Não corrige o que já estava lá: limpe antes.", "Data validation blocks wrong input (drop-down list for known values; whole number, date, length). It doesn't fix what was already there: clean first."),
}

# ---------------------------------------------------------------------------------------------------
G_D9 = tab([PED, CLI, VAL, CLI_L, LIMPO, REP], ["P201", " bosque alto"], ["P202", "Vila  Musgo"], ["P203", "toca da lebre "], ["P202", "Vila  Musgo"], ["P204", "Bosque Alto  "], ["P205", "VILA MUSGO"])
G_D9.update({"C2": "'150", "C3": 70, "C4": "'40", "C5": 70, "C6": 90, "C7": "'25", "H1": P("Receita real", "Real revenue"), "H3": P("Bosque Alto", "Bosque Alto")})
d_clean = {
    "id": "desafio-planilha-do-sistema-antigo", "mundo": "09", "tipo": "desafio", "minutos": 9, "quem": "hazel",
    "titulo": P("Desafio: a planilha do sistema antigo", "Challenge: the old system's sheet"),
    "exercicios": [
        banc(P("Limpe a exportação, linha 2 a 7: em **D**, o cliente sem espaços sobrando e com iniciais maiúsculas; em **E**, o valor como número; em **F**, VERDADEIRO se o pedido já apareceu acima. Depois, em **H2**, a receita real (sem as cópias) e, em **I3**, quanto o cliente de **H3** comprou, sem as cópias.",
                  "Clean the export, rows 2 to 7: in **D**, the customer with no extra spaces and initial capitals; in **E**, the amount as a number; in **F**, TRUE if the order already appeared above. Then, in **H2**, the real revenue (without copies) and, in **I3**, how much the customer in **H3** bought, without copies."),
             grade(G_D9, 9, 7, editaveis=["D2:D7", "E2:E7", "F2:F7", "H2", "I3"],
                   solucao={"D2": "=PRI.MAIÚSCULA(ARRUMAR(B2))", "E2": "=VALOR(C2)", "F2": "=CONT.SE($A$2:A2;A2)>1", "H2": "=SOMASE(F2:F7;FALSO;E2:E7)", "I3": "=SOMASES(E2:E7;D2:D7;H3;F2:F7;FALSO)"},
                   preencher=["D2:D7", "E2:E7", "F2:F7"], variacoes=[{"C6": "'95"}, {"A7": "P201"}], formatos={"E": "moeda", "H2": "moeda", "I3": "moeda"},
                   chips=["PRI.MAIÚSCULA(", "ARRUMAR(", "VALOR(", "CONT.SE(", "SOMASE(", "SOMASES(", "FALSO", "$"]),
             [P("D, E e F são as fórmulas das três primeiras lições, cada uma copiada até a linha 7.", "D, E and F are the formulas from the first three lessons, each copied down to row 7."),
              P("H2: SOMASE com FALSO na coluna F. I3: SOMASES com dois critérios, cliente limpo igual a H3 e F igual a FALSO.", "H2: SUMIF with FALSE on column F. I3: SUMIFS with two criteria, clean customer equal to H3 and F equal to FALSE."),
              P("Exemplo resolvido: D2 = **=PRI.MAIÚSCULA(ARRUMAR(B2))**; E2 = **=VALOR(C2)**; F2 = **=CONT.SE($A$2:A2;A2)>1**; H2 = **=SOMASE(F2:F7;FALSO;E2:E7)**; I3 = **=SOMASES(E2:E7;D2:D7;H3;F2:F7;FALSO)**.",
                "Worked example: D2 = **=PROPER(TRIM(B2))**; E2 = **=VALUE(C2)**; F2 = **=COUNTIF($A$2:A2,A2)>1**; H2 = **=SUMIF(F2:F7,FALSE,E2:E7)**; I3 = **=SUMIFS(E2:E7,D2:D7,H3,F2:F7,FALSE)**.")],
             P("Dados limpos, sem cópias e com totais que fecham. E o arquivo do mês que vem passa pelas mesmas fórmulas.", "Clean data, no copies and totals that add up. And next month's file goes through the same formulas.")),
        esc(P("Para o próximo mês, qual combinação evita a maior parte desse trabalho?", "For next month, which combination avoids most of this work?"), [
            op("Lista suspensa para clientes e validação de número na coluna de valor, na planilha onde os pedidos são digitados", "A drop-down list for customers and number validation on the amount column, in the sheet where orders are typed", True, "Isso: a sujeira é barrada na entrada, e as fórmulas de limpeza ficam como segunda linha de defesa.", "Right: the dirt is blocked at the input, and the cleaning formulas stay as a second line of defence."),
            op("Limpar tudo à mão no fim do mês, com uma pessoa para os clientes e outra para os valores, e guardar uma cópia do arquivo", "Clean everything by hand at month end, with one person on customers and another on amounts, and keep a backup of the file", False, "É o trabalho que acabamos de transformar em fórmula, e ainda depende de alguém lembrar.", "That's the work we just turned into formulas, and it still depends on someone remembering."),
            op("Apagar as linhas suspeitas", "Delete the suspicious rows", False, "Apagar perde vendas de verdade.", "Deleting loses real sales.")],
            [P("Onde a sujeira entra?", "Where does the dirt get in?"),
             P("Qual ferramenta barra na entrada?", "Which tool blocks it at the input?"),
             P("Exemplo resolvido: **validação** onde se digita + **fórmulas de limpeza** como reforço.", "Worked example: **validation** where it's typed + **cleaning formulas** as backup.")],
            P("Prevenir na entrada, limpar o que escapar.", "Prevent at the input, clean whatever slips through.")),
    ],
}

LICOES = [l_arrumar, l_dup, l_texto_num, l_validacao]
DESAFIO = d_clean

"""Mundo 14 · Automation: ler macros e scripts, revisar fórmula sugerida por IA, quando não automatizar; e o projeto final do curso."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, grade, tab, NOZ, AVE, BOL, PIN

COR = "#2E6E73"
TEMA = (P("Automação", "Automation"),
        P("O relatório de toda segunda-feira leva meia hora de cliques. Aqui você lê uma macro gravada, revisa um script antes de rodar, confere a fórmula que uma IA sugeriu e decide o que vale automatizar. No fim, o projeto final: o orçamento e as vendas da feira, do zero ao gráfico.",
          "Every Monday's report takes half an hour of clicks. Here you read a recorded macro, review a script before running it, check the formula an AI suggested and decide what's worth automating. At the end, the final project: the market's budget and sales, from scratch to chart."))


def cod(linhas, linguagem, **kw):
    d = {"tipo": "codigo", "linguagem": linguagem, "linhas": linhas, "modo": "apontar" if "resposta" in kw else "ver"}
    d.update(kw)
    return d


# ---------- lição 1: macro gravada ----------
MACRO = ["Sub RelatorioSemanal()",
         P("    ' Gravada por Hazel em 02/09", "    ' Recorded by Hazel on 09/02"),
         "    Sheets(\"Vendas\").Select",
         "    Range(\"A1:D20\").Select",
         "    Selection.Sort Key1:=Range(\"D1\"), Order1:=xlDescending, Header:=xlYes",
         "    Range(\"D1:D20\").Font.Bold = True",
         "    Sheets(\"Resumo\").Range(\"B2\").Value = Application.Sum(Range(\"D2:D20\"))",
         "End Sub"]
l_macro = {
    "id": "gravar-e-ler-uma-macro", "mundo": "14", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Gravar e ler uma macro", "Recording and reading a macro"),
    "seo": {"slug": "gravar-macro-excel-vba", "titulo": P("Como gravar uma macro no Excel e ler o código VBA gerado (aula grátis)", "How to record a macro in Excel and read the generated VBA code (free lesson)"),
            "descricao": P("Aprenda a gravar uma macro no Excel, ler o código VBA que o gravador escreve e achar o intervalo fixo que quebra quando a planilha cresce. Aula grátis com exercícios.",
                           "Learn to record a macro in Excel, read the VBA code the recorder writes and spot the fixed range that breaks when the sheet grows. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Toda segunda eu ordeno as vendas, ponho os valores em negrito e copio o total para o Resumo. Liguei **Exibir › Macros › Gravar Macro**, fiz tudo uma vez e parei a gravação. O Excel escreveu isto, em VBA:",
                 "Every Monday I sort the sales, make the amounts bold and copy the total to the Summary. I turned on **View › Macros › Record Macro**, did it all once and stopped recording. Excel wrote this, in VBA:"), quem="hazel",
               bancada=cod(MACRO, "VBA")),
        cartao(P("O gravador anota **exatamente** o que você clicou: se você selecionou A1:D20, a macro sempre vai usar A1:D20, mesmo quando a lista tiver 25 linhas. Ler a macro gravada é o jeito de achar esses endereços fixos antes que eles deixem vendas de fora.",
                 "The recorder writes down **exactly** what you clicked: if you selected A1:D20, the macro will always use A1:D20, even when the list has 25 rows. Reading the recorded macro is how you find those fixed addresses before they leave sales out."),
               titulo=P("O gravador é literal", "The recorder is literal"),
               termo=(P("Macro", "Macro"), P("Uma sequência de ações gravada (em VBA, no Excel) que se repete com um clique ou atalho.", "A recorded sequence of actions (in VBA, in Excel) that repeats with a click or shortcut."))),
    ],
    "exercicios": [
        esc(P("A lista de vendas cresceu para **25 linhas**. O que a macro faz com as linhas 21 a 25?", "The sales list grew to **25 rows**. What does the macro do with rows 21 to 25?"), [
            op("Deixa de fora: não ordena, não põe negrito e não soma", "Leaves them out: doesn't sort, bold or sum them", True, "Isso: os endereços gravados param na linha 20.", "Right: the recorded addresses stop at row 20."),
            op("Inclui sozinha, porque a macro sabe o tamanho da lista", "Includes them by itself, because the macro knows the list's size", False, "A macro gravada não sabe: ela repete A1:D20.", "The recorded macro doesn't know: it repeats A1:D20."),
            op("Dá erro e para", "Errors and stops", False, "Nem isso: roda sem avisar, e o total sai menor. É o pior caso.", "Not even that: it runs without warning, and the total comes out smaller. That's the worst case.")],
            [P("Procure os endereços dentro da macro.", "Look for the addresses inside the macro."),
             P("Até que linha eles vão?", "Down to which row do they go?"),
             P("Exemplo resolvido: tudo para na **linha 20**; as novas ficam **de fora**.", "Worked example: everything stops at **row 20**; the new ones are **left out**.")],
            P("Erro silencioso: o relatório sai, só que errado.", "A silent error: the report comes out, only wrong."),
            bancada=cod(MACRO, "VBA")),
        banc(P("Aponte a linha que **soma o total** e vai deixar vendas de fora quando a lista crescer.", "Point to the line that **adds up the total** and will leave sales out when the list grows."),
             cod(MACRO, "VBA", resposta=6, fbCerto=P("A linha 7 soma **D2:D20**: venda na linha 21 não entra no Resumo. Trocar por uma Tabela (ListObject) ou calcular a última linha resolve.", "Line 7 sums **D2:D20**: a sale on row 21 doesn't reach the Summary. Switching to a Table (ListObject) or finding the last row fixes it."),
                 fbLinhas={"3": P("Essa linha também é fixa, mas ela só seleciona para ordenar. A pergunta é a do total.", "That line is fixed too, but it only selects for sorting. The question is about the total."),
                           "4": P("Essa ordena; a pergunta é a linha que soma o total.", "That one sorts; the question is the line that adds up the total."),
                           "5": P("Essa põe negrito; a pergunta é a linha que soma.", "That one makes text bold; the question is the line that sums.")}),
             [P("Procure Sum na macro.", "Look for Sum in the macro."),
              P("Qual intervalo ela soma?", "Which range does it sum?"),
              P("Exemplo resolvido: a linha 7, com **Sum(Range(\"D2:D20\"))**.", "Worked example: line 7, with **Sum(Range(\"D2:D20\"))**.")],
             P("Achou o endereço fixo antes do relatório sair errado.", "You found the fixed address before the report went out wrong."),
             previsao=prev(P("Em quantas linhas a macro tem endereço fixo que para na linha 20?", "On how many lines does the macro have a fixed address stopping at row 20?"), [P("1", "1"), P("3", "3"), P("5", "5")], 1,
                           P("Ordenar (A1:D20), negrito (D1:D20) e soma (D2:D20).", "Sort (A1:D20), bold (D1:D20) and sum (D2:D20)."))),
        esc(P("Qual é o jeito mais simples de a macro acompanhar a lista que cresce?", "What's the simplest way for the macro to follow a growing list?"), [
            op("Transformar a lista em Tabela (Ctrl+T) e a macro usar o nome da Tabela", "Turn the list into a Table (Ctrl+T) and have the macro use the Table's name", True, "Isso: a Tabela cresce sozinha, e a macro aponta para ela, não para um endereço.", "Right: the Table grows by itself, and the macro points to it, not to an address."),
            op("Gravar a macro de novo toda semana", "Record the macro again every week", False, "Aí a macro não economiza nada.", "Then the macro saves nothing."),
            op("Trocar 20 por 1000 na macro e apagar à mão o que sobrar de cada execução", "Change 20 to 1000 in the macro and delete by hand whatever is left over each time", False, "Funciona até a linha 1000, e o negrito e a soma passam a pegar linhas vazias. É um remendo.", "It works until row 1000, and the bold and sum start picking up empty rows. It's a patch.")],
            [P("O que cresce sozinho no Excel?", "What grows by itself in Excel?"),
             P("Você viu isso na tabela dinâmica.", "You saw this with the pivot table."),
             P("Exemplo resolvido: **Tabela (Ctrl+T)**.", "Worked example: **Table (Ctrl+T)**.")],
            P("Gravar é um bom começo; ler e ajustar é o que deixa a macro confiável.", "Recording is a good start; reading and adjusting is what makes the macro reliable.")),
    ],
    "diario": P("Gravar macro: Exibir › Macros › Gravar. O gravador é literal: endereços fixos (A1:D20) deixam linhas novas de fora. Use Tabela.", "Record macro: View › Macros › Record. The recorder is literal: fixed addresses (A1:D20) leave new rows out. Use a Table."),
}

# ---------- lição 2: script com revisão ----------
SCRIPT = ["function main(planilha: ExcelScript.Workbook) {",
          "  const aba = planilha.getWorksheet(\"Estoque\");",
          "  const valores = aba.getUsedRange().getValues();",
          P("  // linha 0 é o cabeçalho; marca \"Repor\" quando o estoque está abaixo do mínimo", "  // row 0 is the header; mark \"Restock\" when stock is below the minimum"),
          "  for (let i = 1; i < valores.length - 1; i++) {",
          "    const estoque = valores[i][1] as number;",
          "    const minimo = valores[i][2] as number;",
          P("    aba.getCell(i, 3).setValue(estoque < minimo ? \"Repor\" : \"OK\");", "    aba.getCell(i, 3).setValue(estoque < minimo ? \"Restock\" : \"OK\");"),
          "  }",
          "}"]
l_script = {
    "id": "scripts-simples-com-revisao", "mundo": "14", "tipo": "licao", "minutos": 7, "quem": "hazel",
    "titulo": P("Scripts simples com revisão", "Simple scripts with review"),
    "seo": {"slug": "office-scripts-excel-revisar-codigo", "titulo": P("Office Scripts no Excel: ler e revisar um script antes de rodar (aula grátis)", "Office Scripts in Excel: reading and reviewing a script before running it (free lesson)"),
            "descricao": P("Veja como ler um Office Script do Excel, achar o erro clássico de laço que pula a última linha e testar numa cópia antes de rodar na planilha de verdade. Aula grátis.",
                           "See how to read an Excel Office Script, find the classic loop error that skips the last row and test on a copy before running it on the real sheet. Free lesson.")},
    "cartoes": [
        cartao(P("No Excel na web, no Windows e no Mac, a aba **Automatizar** grava e roda **Office Scripts** (em TypeScript). A Tâmia escreveu um script que marca \"Repor\" nos itens abaixo do mínimo. Antes de rodar na planilha de verdade, a gente **lê**. (A aba depende de uma licença do Microsoft 365 de empresa ou de escola; numa conta pessoal, ela pode não aparecer.)",
                 "In Excel on the web, Windows and Mac, the **Automate** tab records and runs **Office Scripts** (in TypeScript). Tâmia wrote a script that marks \"Restock\" on items below the minimum. Before running it on the real sheet, we **read** it. (The tab depends on a business or education Microsoft 365 license; on a personal account, it may not appear.)"), quem="hazel",
               bancada=cod(SCRIPT, "Office Script"),
               termo=(P("Script", "Script"), P("Um pequeno programa que automatiza passos numa planilha; no Excel, VBA (só no computador) ou Office Scripts (web, Windows e Mac).", "A small program that automates steps in a spreadsheet; in Excel, VBA (desktop only) or Office Scripts (web, Windows and Mac)."))),
        cartao(P("Revisão de script tem três perguntas: **onde começa e onde termina** (primeira e última linha entram?), **o que muda** (ele escreve por cima de quê?) e **como desfazer** (rode antes numa **cópia** do arquivo: script não tem Ctrl+Z).",
                 "Reviewing a script comes down to three questions: **where it starts and ends** (are the first and last rows included?), **what it changes** (what does it overwrite?) and **how to undo** (run it on a **copy** of the file first: scripts have no Ctrl+Z)."),
               titulo=P("Começo, fim, o que muda, como desfazer", "Start, end, what changes, how to undo")),
    ],
    "exercicios": [
        esc(P("O estoque tem o cabeçalho e **6 itens** (valores.length = 7). Para quais linhas o laço roda?", "The stock has the header and **6 items** (values.length = 7). Which rows does the loop run for?"), [
            op("1 a 5: o último item fica sem marcação", "1 to 5: the last item gets no mark", True, "Isso: i < 7 − 1 para em 5. O item da linha 6 nunca é visto.", "Right: i < 7 − 1 stops at 5. The item on row 6 is never seen."),
            op("1 a 6: todos os itens", "1 to 6: every item", False, "Seria com i < valores.length. O − 1 corta o último.", "That would be with i < values.length. The − 1 cuts the last one."),
            op("0 a 6: inclusive o cabeçalho", "0 to 6: including the header", False, "Começa em 1, pulando o cabeçalho; isso está certo.", "It starts at 1, skipping the header; that part is right.")],
            [P("i começa em 1 e vai enquanto i < 7 − 1.", "i starts at 1 and goes while i < 7 − 1."),
             P("7 − 1 = 6, e \"menor que 6\" para em…", "7 − 1 = 6, and \"less than 6\" stops at…"),
             P("Exemplo resolvido: **1 a 5**; o item 6 fica de fora.", "Worked example: **1 to 5**; item 6 is left out.")],
            P("\"Um a menos\" no fim do laço é o erro mais comum em scripts.", "\"One too few\" at the end of a loop is the most common script error."),
            bancada=cod(SCRIPT, "Office Script")),
        banc(P("Aponte a linha que faz o script **pular o último item**.", "Point to the line that makes the script **skip the last item**."),
             cod(SCRIPT, "Office Script", resposta=4, fbCerto=P("Linha 5: **valores.length − 1** corta o último item. O certo é **i < valores.length**.", "Line 5: **values.length − 1** cuts the last item. The right one is **i < values.length**."),
                 fbLinhas={"2": P("Essa pega os dados usados da aba: está certa.", "That gets the sheet's used data: it's right."),
                           "7": P("Essa escreve \"Repor\" ou \"OK\": a lógica está certa, o problema é quais linhas chegam até ela.", "That writes \"Restock\" or \"OK\": the logic is right, the problem is which rows reach it.")}),
             [P("O problema é onde o laço termina.", "The problem is where the loop ends."),
              P("Procure o for.", "Look for the for."),
              P("Exemplo resolvido: a linha 5, **i < valores.length - 1**.", "Worked example: line 5, **i < values.length - 1**.")],
             P("Achado na leitura, sem rodar nada na planilha de verdade.", "Found by reading, without running anything on the real sheet.")),
        num(P("Se o laço for corrigido para **i < valores.length**, quantas linhas ele marca (com 6 itens)?", "If the loop is fixed to **i < values.length**, how many rows does it mark (with 6 items)?"), 6,
            [P("i vai de 1 até valores.length − 1.", "i goes from 1 to values.length − 1."),
             P("valores.length = 7.", "values.length = 7."),
             P("Exemplo resolvido: 1 a 6 → **6** linhas.", "Worked example: 1 to 6 → **6** rows.")],
            P("Todos os itens, nenhum cabeçalho.", "Every item, no header."),
            erros=[erro(5, "Esse é o resultado com o erro.", "That's the result with the error."), erro(7, "Aí entraria o cabeçalho (linha 0), mas o laço começa em 1.", "That would include the header (row 0), but the loop starts at 1.")]),
    ],
    "diario": P("Revisar script: onde começa e termina (cuidado com o − 1), o que ele muda e como desfazer. Rode numa cópia primeiro.", "Reviewing a script: where it starts and ends (watch the − 1), what it changes and how to undo. Run it on a copy first."),
}

# ---------- lição 3: IA sugere, você confere ----------
IA_ERR = "=SE(B{n}>100;B{n}*0,9;B{n})"
G_IA = {**tab([P("Pedido", "Order"), P("Valor", "Amount"), P("A pagar", "To pay")], ["P1", 80], ["P2", 150], ["P3", 100], ["P4", 99.9], ["P5", 230]),
        **{f"C{n}": IA_ERR.format(n=n) for n in range(2, 7)}}
l_ia = {
    "id": "ia-sugere-voce-confere", "mundo": "14", "tipo": "licao", "minutos": 7, "quem": "tamia",
    "titulo": P("IA sugere, você confere", "AI suggests, you check"),
    "seo": {"slug": "formula-excel-com-ia-como-conferir", "titulo": P("Fórmula do Excel sugerida por IA: como conferir antes de confiar (aula grátis)", "Excel formula suggested by AI: how to check it before trusting it (free lesson)"),
            "descricao": P("Aprenda a testar uma fórmula do Excel sugerida por IA (Copilot, ChatGPT ou outra) com casos de borda, antes de usar na planilha de verdade. Aula grátis com exercícios.",
                           "Learn to test an Excel formula suggested by AI (Copilot, ChatGPT or another) with edge cases, before using it on the real sheet. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Pedi para uma IA: \"fórmula que dá 10% de desconto para pedidos **a partir de** 100\". Ela respondeu na hora: **=SE(B2>100;B2*0,9;B2)**. Colei e pronto, né?",
                 "I asked an AI: \"a formula that gives a 10% discount for orders **from** 100\". It answered instantly: **=IF(B2>100,B2*0.9,B2)**. Pasted it and done, right?"), quem="tamia"),
        cartao(P("Fórmula de IA é como fórmula de colega novo: pode estar certa, mas **você** assina. Teste os **casos de borda**: exatamente 100, 99,90, zero, célula vazia, texto. \"A partir de 100\" inclui o 100, e **>** não inclui: o P3 ficou sem desconto.",
                 "An AI formula is like a new colleague's formula: it may be right, but **you** sign it. Test the **edge cases**: exactly 100, 99.90, zero, an empty cell, text. \"From 100\" includes 100, and **>** doesn't: P3 got no discount."), quem="hazel",
               titulo=P("Quem assina é você", "You're the one signing"),
               termo=(P("Caso de borda", "Edge case"), P("Um valor no limite da regra (exatamente 100, zero, vazio), onde as fórmulas costumam errar.", "A value at the rule's limit (exactly 100, zero, empty), where formulas tend to go wrong."))),
    ],
    "exercicios": [
        esc(P("Qual pedido é o **caso de borda** que derruba a fórmula da IA?", "Which order is the **edge case** that breaks the AI's formula?"), [
            op("P3, de exatamente 100", "P3, of exactly 100", True, "Isso: \"a partir de 100\" inclui o 100, mas 100 > 100 é FALSO.", "Right: \"from 100\" includes 100, but 100 > 100 is FALSE."),
            op("P5, de 230", "P5, of 230", False, "230 está longe da borda: qualquer versão dá desconto.", "230 is far from the edge: any version gives the discount."),
            op("P1, de 80", "P1, of 80", False, "80 está longe da borda: nenhuma versão dá desconto.", "80 is far from the edge: no version gives the discount.")],
            [P("Onde fica o limite da regra?", "Where is the rule's limit?"),
             P("Qual pedido está exatamente nele?", "Which order sits exactly on it?"),
             P("Exemplo resolvido: **P3 = 100**.", "Worked example: **P3 = 100**.")],
            P("Teste sempre o valor exato do limite.", "Always test the exact limit value.")),
        banc(P("A coluna C tem a fórmula da IA. **Corrija** para que pedidos **a partir de 100** tenham 10% de desconto, e copie para baixo.", "Column C has the AI's formula. **Fix** it so orders **from 100** get a 10% discount, and copy it down."),
             grade(G_IA, 3, 6, editaveis=["C2:C6"], solucao={"C2": "=SE(B2>=100;B2*0,9;B2)"}, preencher="C2:C6", variacoes=[{"B6": 100}], exige={"funcao": "IF"}, numerosOk=[100, 0.9],
                   formatos={"B": "moeda", "C": "moeda"}, chips=[">=", "SE("],
                   erros=[{"celula": "C4", "valor": 100, "fb": P("C4 continua 100: com **>**, o pedido de exatamente 100 fica sem desconto. Use **>=**.", "C4 is still 100: with **>**, the order of exactly 100 gets no discount. Use **>=**.")}]),
             [P("O problema está no sinal da comparação.", "The problem is in the comparison sign."),
              P("\"A partir de\" = maior **ou igual**.", "\"From\" = greater **or equal**."),
              P("Exemplo resolvido: C2 = **=SE(B2>=100;B2*0,9;B2)** e copiar até C6.", "Worked example: C2 = **=IF(B2>=100,B2*0.9,B2)** and copy down to C6.")],
             P("P3 agora paga 90. Um sinal, e a regra ficou certa.", "P3 now pays 90. One sign, and the rule is right."),
             previsao=prev(P("Com a fórmula da IA, quanto o P3 (100) paga?", "With the AI's formula, how much does P3 (100) pay?"), [P("90", "90"), P("100", "100")], 1,
                           P("100 > 100 é FALSO: sem desconto.", "100 > 100 is FALSE: no discount."))),
        esc(P("Qual destes é o **melhor pedido** para uma IA, para receber uma fórmula fácil de conferir?", "Which of these is the **best request** to an AI, to get a formula that's easy to check?"), [
            op("\"Pedidos em B2:B6; 10% de desconto quando B for maior ou igual a 100. Explique a fórmula e diga 3 casos para eu testar.\"", "\"Orders in B2:B6; 10% discount when B is greater than or equal to 100. Explain the formula and give me 3 cases to test.\"", True, "Isso: diz onde estão os dados, a regra exata e pede como testar.", "Right: it says where the data is, the exact rule and asks how to test."),
            op("\"Fórmula de desconto\"", "\"Discount formula\"", False, "Vago demais: a IA vai chutar a regra e as células.", "Too vague: the AI will guess the rule and the cells."),
            op("\"Faz a planilha inteira para mim\"", "\"Make the whole spreadsheet for me\"", False, "Você recebe muito para conferir e entende pouco do que recebeu.", "You get a lot to check and understand little of what you got.")],
            [P("O que a IA precisa saber para não chutar?", "What does the AI need to know so it doesn't guess?"),
             P("E o que você precisa para conferir?", "And what do you need to check it?"),
             P("Exemplo resolvido: **dados + regra exata + explicação + casos de teste**.", "Worked example: **data + exact rule + explanation + test cases**.")],
            P("Pedido claro, resposta conferível.", "A clear request, a checkable answer.")),
    ],
    "diario": P("Fórmula de IA: você assina. Teste os casos de borda (o valor exato do limite, zero, vazio) e peça explicação e casos de teste junto.", "AI formula: you sign it. Test the edge cases (the exact limit value, zero, empty) and ask for an explanation and test cases along with it."),
}

# ---------- lição 4: quando não automatizar ----------
l_quando = {
    "id": "quando-nao-automatizar", "mundo": "14", "tipo": "licao", "minutos": 5, "quem": "hazel",
    "titulo": P("Quando não automatizar", "When not to automate"),
    "seo": {"slug": "quando-automatizar-planilha-excel", "titulo": P("Quando vale a pena automatizar uma planilha (e quando não vale): aula grátis", "When it's worth automating a spreadsheet (and when it isn't): free lesson"),
            "descricao": P("Aprenda a decidir se uma tarefa de planilha vale uma macro ou script: frequência, tempo, regras estáveis e risco de automatizar um processo errado. Aula grátis.",
                           "Learn to decide whether a spreadsheet task is worth a macro or script: frequency, time, stable rules and the risk of automating a wrong process. Free lesson.")},
    "cartoes": [
        cartao(P("Automatizar custa: escrever, testar, documentar e consertar quando o arquivo muda. Vale quando a tarefa é **frequente**, **demorada**, tem **regras estáveis** e alguém consegue **conferir** o resultado. Automatizar um processo errado só erra mais rápido.",
                 "Automating has a cost: writing, testing, documenting and fixing when the file changes. It's worth it when the task is **frequent**, **time-consuming**, has **stable rules** and someone can **check** the result. Automating a wrong process just gets it wrong faster."), quem="hazel",
               termo=(P("Retorno da automação", "Automation payback"), P("Quanto tempo leva para o tempo economizado pagar o tempo gasto para automatizar.", "How long it takes for the time saved to pay back the time spent automating."))),
        cartao(P("Às vezes a resposta não é macro: uma **fórmula**, uma **Tabela** ou uma **consulta** do Power Query resolvem sem código e são mais fáceis de auditar. Pense nelas primeiro.",
                 "Sometimes the answer isn't a macro: a **formula**, a **Table** or a Power Query **query** solve it without code and are easier to audit. Think of them first."), quem="tamia",
               titulo=P("Primeiro, sem código", "First, without code")),
    ],
    "exercicios": [
        num(P("O relatório leva **20 minutos** toda semana. Automatizar leva **6 horas** (com testes). Em quantas **semanas** a automação se paga?", "The report takes **20 minutes** every week. Automating takes **6 hours** (with tests). In how many **weeks** does the automation pay for itself?"), 18,
            [P("Passe tudo para minutos.", "Convert everything to minutes."),
             P("6 horas = 360 minutos; cada semana economiza 20.", "6 hours = 360 minutes; each week saves 20."),
             P("Exemplo resolvido: 360 ÷ 20 = **18** semanas.", "Worked example: 360 ÷ 20 = **18** weeks.")],
            P("Uns 4 meses. Se o relatório vai existir por anos, vale; se muda todo mês, talvez não.", "About 4 months. If the report will exist for years, it's worth it; if it changes every month, maybe not."),
            erros=[erro(0.3, "Converta as horas em minutos antes de dividir.", "Convert the hours to minutes before dividing."), erro(3, "Confira a conversão: 6 horas são 360 minutos. 360 ÷ 20 = 18.", "Check the conversion: 6 hours is 360 minutes. 360 ÷ 20 = 18.")], unidade=P("semanas", "weeks")),
        banc(P("Classifique cada tarefa: vale automatizar ou não vale (ainda)?", "Classify each task: worth automating or not (yet)?"),
             {"tipo": "classificar", "categorias": [{"id": "sim", "texto": P("Vale automatizar", "Worth automating")}, {"id": "nao", "texto": P("Não vale (ainda)", "Not worth it (yet)")}],
              "itens": [
                  {"texto": P("Juntar o arquivo do fornecedor todo mês, sempre no mesmo formato", "Combining the supplier's file every month, always in the same format"), "certa": "sim"},
                  {"texto": P("Um relatório que a chefia muda de formato toda semana", "A report whose format the boss changes every week"), "certa": "nao", "fb": P("Regra instável: você consertaria a automação toda semana.", "Unstable rules: you'd be fixing the automation every week.")},
                  {"texto": P("Uma conta que você faz uma vez por ano e leva 5 minutos", "A calculation you do once a year that takes 5 minutes"), "certa": "nao", "fb": P("O retorno nunca chega: 5 minutos por ano não pagam horas de código.", "The payback never comes: 5 minutes a year doesn't pay for hours of code.")},
                  {"texto": P("Marcar itens para repor em 300 linhas toda segunda", "Marking items to restock across 300 rows every Monday"), "certa": "sim"},
                  {"texto": P("Um processo que ninguém sabe explicar direito e cada um faz de um jeito", "A process nobody can explain properly and everyone does differently"), "certa": "nao", "fb": P("Primeiro acerte e documente o processo; automatizar o caos só erra mais rápido.", "First get the process right and documented; automating chaos just gets it wrong faster.")},
              ]},
             [P("Frequente? Demorada? Regras estáveis?", "Frequent? Time-consuming? Stable rules?"),
              P("Se falta uma dessas, espere.", "If one of those is missing, wait."),
              P("Exemplo resolvido: **vale** o arquivo mensal e a marcação semanal; **não vale** o relatório que muda, a conta anual e o processo confuso.", "Worked example: **worth it** for the monthly file and the weekly marking; **not worth it** for the changing report, the yearly calculation and the confused process.")],
             P("Automação boa nasce de processo bom.", "Good automation comes from a good process.")),
        esc(P("Antes de escrever uma macro para somar vendas por mês, o que a Hazel deveria tentar?", "Before writing a macro to add up sales by month, what should Hazel try?"), [
            op("Uma tabela dinâmica ou SOMASES: resolvem sem código e são fáceis de conferir", "A pivot table or SUMIFS: they solve it without code and are easy to check", True, "Isso: a ferramenta mais simples que resolve é a melhor.", "Right: the simplest tool that solves it is the best one."),
            op("Uma macro mais simples, gravada na hora, porque automatizar é sempre mais profissional", "A simpler macro, recorded on the spot, because automating is always more professional", False, "Código a mais é mais coisa para manter e auditar.", "More code is more to maintain and audit."),
            op("Somar à mão para ter certeza", "Adding by hand to be sure", False, "À mão é o que mais erra numa tarefa repetida.", "By hand is what errs most on a repeated task.")],
            [P("Você já viu ferramentas que somam por mês.", "You've already seen tools that sum by month."),
             P("Qual delas não tem código?", "Which of them has no code?"),
             P("Exemplo resolvido: **tabela dinâmica** ou **SOMASES**.", "Worked example: **pivot table** or **SUMIFS**.")],
            P("Fórmula, Tabela, consulta; macro só quando elas não bastam.", "Formula, Table, query; a macro only when they're not enough.")),
    ],
    "diario": P("Automatize o que é frequente, demorado, estável e conferível. Antes do código: fórmula, Tabela ou consulta. Processo errado automatizado erra mais rápido.", "Automate what's frequent, time-consuming, stable and checkable. Before code: formula, Table or query. A wrong process automated errs faster."),
}

# ---------- PROJETO FINAL (desafio do mundo 14) ----------
CAT, ORC, REAL, DIF, PCT = P("Categoria", "Category"), P("Orçado", "Budget"), P("Realizado", "Actual"), P("Diferença", "Difference"), P("% usado", "% used")
G_ORC = {**tab([CAT, ORC, REAL, DIF, PCT], [P("Mercadoria", "Stock"), 1200, 1150], [P("Barraca", "Stall"), 300, 300], [P("Transporte", "Transport"), 200, 260],
               [P("Imprevistos", "Contingency"), 0, 40], [P("Total", "Total")])}
JAN, FEV, MAR = P("jan", "Jan"), P("fev", "Feb"), P("mar", "Mar")
MES, PROD, VAL = P("Mês", "Month"), P("Produto", "Product"), P("Valor", "Amount")
G_VENDAS = {**tab([MES, PROD, VAL, "", MES, P("Vendas", "Sales")],
                  [JAN, NOZ, 320, None, JAN], [JAN, AVE, 180, None, FEV], [FEV, NOZ, 410, None, MAR], [FEV, BOL, 90],
                  [FEV, PIN, 150], [MAR, NOZ, 380], [MAR, AVE, 260], [MAR, PIN, 210])}
G_VENDAS_OK = {**G_VENDAS, "F2": "=SOMASE($A$2:$A$9;E2;$C$2:$C$9)", "F3": "=SOMASE($A$2:$A$9;E3;$C$2:$C$9)", "F4": "=SOMASE($A$2:$A$9;E4;$C$2:$C$9)",
               "E6": P("Confere?", "Checks?")}
d_final = {
    "id": "projeto-final-orcamento-e-vendas", "mundo": "14", "tipo": "desafio", "minutos": 15, "quem": "hazel",
    "titulo": P("Projeto final: orçamento e vendas da feira", "Final project: the market's budget and sales"),
    "exercicios": [
        banc(P("**Parte 1 · Orçamento.** Calcule a **Diferença** (Realizado − Orçado) e o **% usado** (Realizado ÷ Orçado, com SEERRO para o orçado zero), copie para baixo e feche os **totais** da linha 6.", "**Part 1 · Budget.** Calculate the **Difference** (Actual − Budget) and **% used** (Actual ÷ Budget, with IFERROR for the zero budget), copy down and complete the **totals** on row 6."),
             grade(G_ORC, 5, 6, editaveis=["D2:E5", "B6:E6"], solucao={"D2": "=C2-B2", "E2": "=SEERRO(C2/B2;0)", "B6": "=SOMA(B2:B5)", "C6": "=SOMA(C2:C5)", "D6": "=SOMA(D2:D5)", "E6": "=SEERRO(C6/B6;0)"},
                   preencher=["D2:D5", "E2:E5"], variacoes=[{"C3": 350, "B5": 50}], exige={"semNumeros": True, "funcao": {"E2": "IFERROR", "E3": "IFERROR", "E4": "IFERROR", "E5": "IFERROR", "E6": "IFERROR"}}, numerosOk=[0],
                   formatos={"B": "moeda", "C": "moeda", "D": "moeda", "E": "pct"}, chips=["SEERRO(", "SOMA(", "/"]),
             [P("Diferença: realizado menos orçado. % usado: realizado dividido pelo orçado.", "Difference: actual minus budget. % used: actual divided by budget."),
              P("Imprevistos tem orçado 0: a divisão daria #DIV/0!. Proteja com SEERRO(…;0).", "Contingency has a 0 budget: the division would give #DIV/0!. Protect it with IFERROR(…,0)."),
              P("Exemplo resolvido: D2 = **=C2-B2**, E2 = **=SEERRO(C2/B2;0)** (copiar até a linha 5); B6:D6 = **=SOMA(…2:…5)**; E6 = **=SEERRO(C6/B6;0)**.", "Worked example: D2 = **=C2-B2**, E2 = **=IFERROR(C2/B2,0)** (copy to row 5); B6:D6 = **=SUM(…2:…5)**; E6 = **=IFERROR(C6/B6,0)**.")],
             P("O orçamento fecha: gastou R$ 1.750 de R$ 1.700 (103%). O transporte estourou 30%.", "The budget closes: spent $1,750 of $1,700 (103%). Transport overran by 30%."),
             previsao=prev(P("No total, a feira gastou mais ou menos do que o orçado?", "In total, did the market spend more or less than budgeted?"), [P("Mais", "More"), P("Menos", "Less"), P("Exatamente o orçado", "Exactly the budget")], 0,
                           P("1.750 contra 1.700: R$ 50 acima.", "1,750 against 1,700: $50 over."))),
        banc(P("**Parte 2 · Vendas.** Em F2, some as vendas de cada mês com **SOMASE**, travando os intervalos com $, e copie até F4.", "**Part 2 · Sales.** In F2, add up each month's sales with **SUMIF**, locking the ranges with $, and copy down to F4."),
             grade(G_VENDAS, 6, 9, editaveis=["F2:F4"], solucao={"F2": "=SOMASE($A$2:$A$9;E2;$C$2:$C$9)"}, preencher="F2:F4", variacoes=[{"C3": 200, "A6": MAR}], exige={"funcao": "SUMIF"},
                   formatos={"C": "moeda", "F": "moeda"}, chips=["SOMASE(", "$"]),
             [P("Onde olhar: a coluna dos meses. Critério: o mês em E2. O que somar: os valores.", "Where to look: the months column. Criterion: the month in E2. What to sum: the amounts."),
              P("Prenda A2:A9 e C2:C9 com $; o E2 anda.", "Lock A2:A9 and C2:C9 with $; E2 moves."),
              P("Exemplo resolvido: F2 = **=SOMASE($A$2:$A$9;E2;$C$2:$C$9)** e copiar até F4.", "Worked example: F2 = **=SUMIF($A$2:$A$9,E2,$C$2:$C$9)** and copy down to F4.")],
             P("Jan 500, fev 650, mar 850: o resumo se refaz sozinho quando entra venda nova.", "Jan 500, Feb 650, Mar 850: the summary redoes itself when a new sale comes in.")),
        banc(P("**Parte 3 · Auditoria.** Em F6, escreva o teste de sanidade: o **total do resumo (F2:F4)** é igual ao **total da lista (C2:C9)**?", "**Part 3 · Audit.** In F6, write the sanity check: does the **summary total (F2:F4)** equal the **list total (C2:C9)**?"),
             grade(G_VENDAS_OK, 6, 9, editaveis=["F6"], solucao={"F6": "=SOMA(F2:F4)=SOMA(C2:C9)"}, variacoes=[{"A6": P("abr", "Apr")}], formatos={"C": "moeda", "F": "moeda"}, chips=["SOMA(", "="]),
             [P("O teste compara duas somas.", "The check compares two sums."),
              P("Uma do resumo, outra da lista.", "One of the summary, the other of the list."),
              P("Exemplo resolvido: **=SOMA(F2:F4)=SOMA(C2:C9)**.", "Worked example: **=SUM(F2:F4)=SUM(C2:C9)**.")],
             P("VERDADEIRO. E se entrar uma venda de abril, que o resumo não tem, o teste vira FALSO e avisa.", "TRUE. And if an April sale comes in, which the summary doesn't have, the check turns FALSE and warns.")),
        banc(P("**Parte 4 · Visualização.** Mostre no painel **como as vendas evoluíram** no trimestre, com um gráfico honesto.", "**Part 4 · Visualisation.** Show on the dashboard **how sales evolved** over the quarter, with an honest chart."),
             {"tipo": "grafico", "categorias": [JAN, FEV, MAR], "series": [{"nome": P("Vendas (R$)", "Sales ($)"), "valores": [500, 650, 850]}], "eixos": {"x": MES},
              "titulo": P("Vendas cresceram 70% no trimestre", "Sales grew 70% over the quarter"), "inicial": {"tipo": "pizza", "zero": True}, "meta": {"tipo": "linhas"}, "tipos": ["colunas", "linhas", "pizza"]},
             [P("A pergunta é sobre o tempo.", "The question is about time."),
              P("Pizza não mostra evolução.", "A pie doesn't show change."),
              P("Exemplo resolvido: **Linhas**.", "Worked example: **Lines**.")],
             P("Linha subindo de 500 para 850. O título já conta a conclusão.", "A line rising from 500 to 850. The title already tells the conclusion.")),
        esc(P("**Parte 5 · Limitação.** Toda solução tem limites. Qual é uma limitação **real** desta planilha que você deveria escrever para quem vai usá-la?", "**Part 5 · Limitation.** Every solution has limits. Which is a **real** limitation of this spreadsheet that you should write down for whoever uses it?"), [
            op("O resumo só tem jan, fev e mar: vendas de um mês novo ficam fora até alguém acrescentar a linha (o teste de sanidade avisa)", "The summary only has Jan, Feb and Mar: a new month's sales stay out until someone adds the row (the sanity check warns)", True, "Isso: é um limite concreto, com o que fazer e o que avisa quando acontece.", "Right: it's a concrete limit, with what to do and what warns when it happens."),
            op("Nenhuma: com testes de sanidade, a planilha está perfeita e continua certa em qualquer mês, mesmo que os dados mudem de formato", "None: with sanity checks, the spreadsheet is perfect and stays right in any month, even if the data changes format", False, "Testes reduzem o risco; não eliminam limites. Dizer \"nenhuma\" é o que mais preocupa um auditor.", "Checks reduce risk; they don't eliminate limits. Saying \"none\" is what worries an auditor most."),
            op("Excel é ruim", "Excel is bad", False, "Não é uma limitação desta solução, nem ajuda quem vai usar.", "That's not a limitation of this solution, nor does it help the user.")],
            [P("O que acontece em abril?", "What happens in April?"),
             P("Uma boa limitação diz o limite e o que fazer.", "A good limitation states the limit and what to do."),
             P("Exemplo resolvido: **meses fixos no resumo**, e o teste avisa.", "Worked example: **fixed months in the summary**, and the check warns.")],
            P("Projeto entregue: orçamento com fórmulas auditáveis, resumo de vendas, teste de sanidade, gráfico honesto e uma limitação documentada.", "Project delivered: a budget with auditable formulas, a sales summary, a sanity check, an honest chart and a documented limitation.")),
    ],
}

LICOES = [l_macro, l_script, l_ia, l_quando]
DESAFIO = d_final

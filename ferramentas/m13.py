"""Mundo 13 · Audit: rastrear precedentes, avaliar a fórmula passo a passo, testes de sanidade e premissas documentadas."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, grade, ver, tab

COR = "#7A4A8C"
TEMA = (P("Auditoria", "Audit"),
        P("A Tâmia montou o orçamento da festa da colheita e pediu para alguém conferir antes de gastar. Você vira o auditor: segue cada número até a origem, avalia as fórmulas por partes, escreve testes que avisam sozinhos e deixa as premissas à vista.",
          "Tâmia built the harvest festival budget and asked someone to check it before spending. You become the auditor: you follow each number to its source, evaluate formulas piece by piece, write checks that warn by themselves and leave the assumptions in plain sight."))

ITEM, VAL = P("Item", "Item"), P("Valor", "Amount")
DEC, COMIDA, MUSICA, LUZ, SUB, TOT = P("Decoração", "Decorations"), P("Comida", "Food"), P("Música", "Music"), P("Lanternas", "Lanterns"), P("Subtotal", "Subtotal"), P("Total", "Total")
FMT_B = {"B": "moeda"}

# ---------- lição 1: rastrear precedentes ----------
G_DUPLO = {**tab([ITEM, VAL], [DEC, 120], [COMIDA, 300], [MUSICA, 180], [SUB, "=SOMA(B2:B4)"], [LUZ, 80], [TOT, "=SOMA(B2:B6)"])}
l_origem = {
    "id": "de-onde-vem-esse-numero", "mundo": "13", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("De onde vem esse número?", "Where does this number come from?"),
    "seo": {"slug": "rastrear-precedentes-excel", "titulo": P("Rastrear precedentes e dependentes no Excel: de onde vem esse número (aula grátis)", "Trace precedents and dependents in Excel: where this number comes from (free lesson)"),
            "descricao": P("Aprenda a usar Rastrear Precedentes e Rastrear Dependentes no Excel para seguir um número até a origem e achar somas que contam duas vezes. Aula grátis com exercícios.",
                           "Learn to use Trace Precedents and Trace Dependents in Excel to follow a number to its source and find sums that count twice. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("O total da festa deu R$ 1.280, mas a Tâmia jura que gastou menos de mil. Antes de mexer em qualquer coisa, o auditor pergunta: **de onde vem esse número?**",
                 "The festival total came to $1,280, but Tâmia swears she spent less than a thousand. Before touching anything, the auditor asks: **where does this number come from?**"), quem="hazel"),
        cartao(P("**Rastrear precedentes** (Fórmulas › Rastrear Precedentes) desenha setas das células que entram na conta. **Rastrear dependentes** faz o contrário: mostra quem usa a célula. Clique numa fórmula, ligue o rastro e siga as setas.",
                 "**Trace precedents** (Formulas › Trace Precedents) draws arrows from the cells that go into the calculation. **Trace dependents** does the opposite: it shows who uses the cell. Click a formula, turn on the trace and follow the arrows."),
               titulo=P("Setas até a origem", "Arrows to the source"),
               termo=(P("Precedente", "Precedent"), P("Uma célula que entra na fórmula de outra. Dependente é o contrário: a célula cuja fórmula usa esta.", "A cell that feeds into another's formula. A dependent is the opposite: the cell whose formula uses this one."))),
    ],
    "exercicios": [
        esc(P("B7 tem **=SOMA(B2:B6)** e B5 tem **=SOMA(B2:B4)**. O que está acontecendo com decoração, comida e música?", "B7 has **=SUM(B2:B6)** and B5 has **=SUM(B2:B4)**. What's happening to decorations, food and music?"), [
            op("Estão sendo contadas duas vezes: uma direto e outra dentro do subtotal", "They're being counted twice: once directly and again inside the subtotal", True, "Isso: o intervalo B2:B6 inclui o subtotal B5, que já soma B2:B4.", "Right: the range B2:B6 includes subtotal B5, which already adds B2:B4."),
            op("Nada: SOMA percebe que B5 é um subtotal e deixa essa célula fora da conta", "Nothing: SUM notices that B5 is a subtotal and leaves that cell out of the sum", False, "SOMA não ignora; quem ignora é o SUBTOTAL, outra função.", "SUM doesn't ignore them; SUBTOTAL, a different function, does."),
            op("Estão faltando no total", "They're missing from the total", False, "É o contrário: entram em dobro.", "It's the opposite: they come in double.")],
            [P("Que células B2:B6 inclui?", "Which cells does B2:B6 include?"),
             P("B5 é uma soma de quê?", "B5 is a sum of what?"),
             P("Exemplo resolvido: B2:B4 entram **duas vezes** (direto e via B5).", "Worked example: B2:B4 come in **twice** (directly and via B5).")],
            P("Total que soma subtotal conta em dobro.", "A total that adds a subtotal counts double.")),
        banc(P("Selecione o Total (B7), ligue **Rastrear precedentes** e aponte a célula que **não deveria** entrar nessa soma.", "Select the Total (B7), turn on **Trace precedents** and point to the cell that **shouldn't** be in this sum."),
             grade(G_DUPLO, 2, 7, modo="apontar", resposta="B5", inicio="B7", rastrear=True, formatos=FMT_B,
                   fbCerto=P("B5 é o subtotal: somá-lo junto com B2:B4 conta 600 a mais. O total certo é R$ 680.", "B5 is the subtotal: adding it together with B2:B4 counts 600 extra. The right total is $680."),
                   fbApontar={"B7": P("B7 é o total que está errado; a pergunta é qual das células que ele usa sobra.", "B7 is the wrong total; the question is which of the cells it uses is extra."),
                              "B6": P("As lanternas são um gasto de verdade: precisam entrar.", "The lanterns are a real expense: they must be included.")}),
             [P("Com o rastro ligado, as células usadas pelo total ficam marcadas.", "With the trace on, the cells the total uses are marked."),
              P("Qual delas já é uma soma de outras?", "Which of them is already a sum of others?"),
              P("Exemplo resolvido: **B5**, o subtotal.", "Worked example: **B5**, the subtotal.")],
             P("Achou a origem do número inflado sem refazer nenhuma conta.", "You found the source of the inflated number without redoing any maths."),
             previsao=prev(P("Quanto o total está **a mais** do que deveria?", "How much **too high** is the total?"), [P("R$ 80", "$80"), P("R$ 600", "$600"), P("R$ 1.280", "$1,280")], 1,
                           P("O subtotal (600) entrou em dobro.", "The subtotal (600) came in twice."))),
        num(P("Qual é o total **certo** da festa?", "What is the festival's **correct** total?"), 680,
            [P("Some só os gastos, sem o subtotal.", "Add only the expenses, without the subtotal."),
             P("120 + 300 + 180 + 80.", "120 + 300 + 180 + 80."),
             P("Exemplo resolvido: **680** (ou =B5+B6).", "Worked example: **680** (or =B5+B6).")],
            P("Abaixo de mil, como a Tâmia lembrava. A fórmula certa seria =B5+B6.", "Under a thousand, as Tâmia remembered. The right formula would be =B5+B6."),
            erros=[erro(1280, "Esse é o total errado, com o subtotal somado de novo.", "That's the wrong total, with the subtotal added again.")], unidade=P("R$", "$")),
    ],
    "diario": P("Rastrear precedentes: quem entra na conta. Dependentes: quem usa a célula. Total que inclui subtotal conta em dobro.", "Trace precedents: who goes into the calculation. Dependents: who uses the cell. A total that includes a subtotal counts double."),
}

# ---------- lição 2: avaliar fórmula ----------
ETAPAS = [P("=SE(**B2*C2**>=100;B2*C2*(1-$F$1);B2*C2)", "=IF(**B2*C2**>=100,B2*C2*(1-$F$1),B2*C2)"),
          P("=SE(**108>=100**;B2*C2*(1-$F$1);B2*C2)", "=IF(**108>=100**,B2*C2*(1-$F$1),B2*C2)"),
          P("=SE(VERDADEIRO;**B2*C2***(1-$F$1);B2*C2)", "=IF(TRUE,**B2*C2***(1-$F$1),B2*C2)"),
          P("=SE(VERDADEIRO;108*(1-**$F$1**);B2*C2)", "=IF(TRUE,108*(1-**$F$1**),B2*C2)"),
          P("=SE(VERDADEIRO;108*(**1-10%**);B2*C2)", "=IF(TRUE,108*(**1-10%**),B2*C2)"),
          P("=SE(VERDADEIRO;**108*0,9**;B2*C2)", "=IF(TRUE,**108*0.9**,B2*C2)"),
          P("=SE(VERDADEIRO;**97,2**;B2*C2)", "=IF(TRUE,**97.2**,B2*C2)"),
          P("**97,2**", "**97.2**")]
l_avaliar = {
    "id": "avaliar-a-formula-passo-a-passo", "mundo": "13", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Avaliar a fórmula passo a passo", "Evaluating the formula step by step"),
    "seo": {"slug": "avaliar-formula-excel-passo-a-passo", "titulo": P("Avaliar Fórmula no Excel: ver o cálculo passo a passo e achar o erro (aula grátis)", "Evaluate Formula in Excel: seeing the calculation step by step and finding the error (free lesson)"),
            "descricao": P("Use o Avaliar Fórmula do Excel para ver cada parte de uma fórmula longa sendo calculada e descobrir onde está o erro, e a tecla F9 para testar trechos. Aula grátis.",
                           "Use Excel's Evaluate Formula to see each part of a long formula being calculated and find where the error is, and the F9 key to test snippets. Free lesson.")},
    "cartoes": [
        cartao(P("Fórmula longa é caixa-preta: entra número, sai número, e ninguém sabe o caminho. **Fórmulas › Avaliar Fórmula** abre a caixa: a cada clique em Avaliar, a parte sublinhada vira o resultado dela.",
                 "A long formula is a black box: a number goes in, a number comes out, and nobody knows the path. **Formulas › Evaluate Formula** opens the box: each click on Evaluate turns the underlined part into its result."), quem="hazel",
               termo=(P("Avaliar Fórmula", "Evaluate Formula"), P("Ferramenta do Excel que calcula uma fórmula por partes, mostrando o resultado de cada trecho na ordem.", "An Excel tool that calculates a formula piece by piece, showing each snippet's result in order."))),
        cartao(P("A célula D2 dá desconto de 10% (em F1) para pedidos de 100 ou mais. O pedido é de 12 cestas (B2) a R$ 9 (C2). Avalie até o fim e veja o caminho.",
                 "Cell D2 gives a 10% discount (in F1) to orders of 100 or more. The order is 12 baskets (B2) at $9 (C2). Evaluate to the end and see the path."), quem="tamia",
               bancada={"tipo": "avaliar", "celula": "D2", "etapas": ETAPAS}),
    ],
    "exercicios": [
        esc(P("Na avaliação de D2, o teste **108>=100** virou o quê?", "In D2's evaluation, what did the test **108>=100** become?"), [
            op("VERDADEIRO, então o SE seguiu o caminho do desconto", "TRUE, so the IF took the discount path", True, "Isso: 108 é maior que 100, e o SE usa o segundo argumento.", "Right: 108 is greater than 100, and the IF uses the second argument."),
            op("FALSO, então o SE pulou direto para o preço cheio", "FALSE, so the IF jumped straight to the full price", False, "108 ≥ 100 é verdadeiro.", "108 ≥ 100 is true."),
            op("108", "108", False, "108 é o pedido; a comparação dá VERDADEIRO ou FALSO.", "108 is the order; the comparison gives TRUE or FALSE.")],
            [P("Compare 108 e 100.", "Compare 108 and 100."),
             P("Comparação sempre dá VERDADEIRO ou FALSO.", "A comparison always gives TRUE or FALSE."),
             P("Exemplo resolvido: **VERDADEIRO** → caminho do desconto.", "Worked example: **TRUE** → discount path.")],
            P("Ver o teste lógico virar VERDADEIRO/FALSO explica qual caminho o SE seguiu.", "Seeing the logical test become TRUE/FALSE explains which path the IF took."),
            bancada={"tipo": "avaliar", "celula": "D2", "etapas": ETAPAS}),
        num(P("Se o desconto em F1 fosse **20%**, qual seria o resultado final de D2?", "If the discount in F1 were **20%**, what would D2's final result be?"), 86.4,
            [P("O caminho é o mesmo; só muda o (1 − F1).", "The path is the same; only (1 − F1) changes."),
             P("108 × (1 − 20%) = 108 × 0,8.", "108 × (1 − 20%) = 108 × 0.8."),
             P("Exemplo resolvido: 108 × 0,8 = **86,4**.", "Worked example: 108 × 0.8 = **86.4**.")],
            P("Quem entende o caminho prevê o resultado sem abrir a planilha.", "Anyone who understands the path predicts the result without opening the spreadsheet."),
            tol=0.01, erros=[erro(97.2, "Esse é com 10%. Troque F1 por 20%.", "That's with 10%. Change F1 to 20%."), erro(21.6, "Isso é só o desconto (108 × 20%); a pergunta é o valor final.", "That's just the discount (108 × 20%); the question is the final amount.")], unidade=P("R$", "$")),
        esc(P("Numa fórmula enorme, você seleciona só o trecho **B2*C2** na barra de fórmulas e aperta **F9**. O que acontece?", "In a huge formula, you select just the snippet **B2*C2** in the formula bar and press **F9**. What happens?"), [
            op("O trecho mostra o resultado (108); depois aperte Esc para não gravar a troca", "The snippet shows its result (108); then press Esc so the change isn't saved", True, "Isso: F9 avalia o trecho na hora. Com Enter, o 108 ficaria digitado no lugar da conta.", "Right: F9 evaluates the snippet on the spot. With Enter, the 108 would be typed in place of the calculation."),
            op("A planilha recalcula tudo, atualiza as outras abas e nada muda na fórmula", "The spreadsheet recalculates everything, updates the other sheets and nothing changes in the formula", False, "Fora da edição, F9 recalcula; com um trecho selecionado na edição, ele avalia o trecho.", "Outside editing, F9 recalculates; with a snippet selected while editing, it evaluates the snippet."),
            op("Apaga o trecho", "It deletes the snippet", False, "Não apaga: troca pelo valor (e o Esc desfaz).", "It doesn't delete: it replaces it with the value (and Esc undoes it).")],
            [P("F9 é \"calcular\".", "F9 is \"calculate\"."),
             P("E se você confirmar com Enter depois?", "And if you confirm with Enter afterwards?"),
             P("Exemplo resolvido: mostra **108**; saia com **Esc**.", "Worked example: shows **108**; leave with **Esc**.")],
            P("F9 num trecho é um Avaliar Fórmula de bolso; Esc para sair sem estragar.", "F9 on a snippet is a pocket Evaluate Formula; Esc to leave without breaking it.")),
    ],
    "diario": P("Avaliar Fórmula: cada clique calcula a parte sublinhada. F9 num trecho selecionado mostra o valor; Esc para sair sem gravar.", "Evaluate Formula: each click calculates the underlined part. F9 on a selected snippet shows the value; Esc to leave without saving."),
}

# ---------- lição 3: testes de sanidade ----------
G_SAN = {**tab([ITEM, VAL, "", P("Teste", "Check")], [DEC, 120], [COMIDA, 300], [MUSICA, 180], [LUZ, 80], [TOT, 640]),
         "D2": P("Total bate com a soma?", "Does the total match the sum?")}
l_sanidade = {
    "id": "testes-de-sanidade", "mundo": "13", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Testes de sanidade", "Sanity checks"),
    "seo": {"slug": "testes-de-sanidade-planilha-excel", "titulo": P("Testes de sanidade na planilha: fórmulas que conferem a planilha sozinhas (aula grátis)", "Sanity checks in a spreadsheet: formulas that check the sheet by themselves (free lesson)"),
            "descricao": P("Aprenda a escrever testes de sanidade no Excel, como conferir se o total bate com a soma das partes e se as porcentagens fecham 100%. Aula grátis com exercícios.",
                           "Learn to write sanity checks in Excel, such as checking the total matches the sum of the parts and percentages add up to 100%. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Auditor bom não confere tudo à mão toda vez: ele deixa **testes** na planilha que gritam quando algo sai do lugar. O mais simples: o total digitado bate com a soma das partes? **=B6=SOMA(B2:B5)** responde VERDADEIRO ou FALSO.",
                 "A good auditor doesn't check everything by hand every time: they leave **checks** in the spreadsheet that shout when something goes wrong. The simplest: does the typed total match the sum of the parts? **=B6=SUM(B2:B5)** answers TRUE or FALSE."), quem="hazel",
               termo=(P("Teste de sanidade", "Sanity check"), P("Uma fórmula que confere uma regra que sempre deveria valer (total = soma, partes = 100%) e avisa quando não vale.", "A formula that checks a rule that should always hold (total = sum, parts = 100%) and warns when it doesn't."))),
        cartao(P("Outros testes que pegam muita coisa: as porcentagens somam **100%**? Algum valor ficou **negativo** onde não pode (=MÍNIMO(B2:B5)>=0)? A contagem de linhas bate com a do arquivo de origem? Deixe os testes numa área visível, com um rótulo dizendo o que cada um confere.",
                 "Other checks that catch a lot: do the percentages add up to **100%**? Did any value go **negative** where it can't (=MIN(B2:B5)>=0)? Does the row count match the source file's? Keep the checks in a visible area, with a label saying what each one checks."),
               titulo=P("Regras que sempre valem", "Rules that always hold")),
    ],
    "exercicios": [
        banc(P("O total em B6 foi **digitado**. Escreva em D3 o teste que confere se **B6 é igual à soma de B2:B5**.", "The total in B6 was **typed**. Write in D3 the check that tests whether **B6 equals the sum of B2:B5**."),
             grade(G_SAN, 4, 6, editaveis=["D3"], solucao={"D3": "=B6=SOMA(B2:B5)"}, variacoes=[{"B6": 680}], formatos=FMT_B, chips=["=", "SOMA("],
                   erros=[{"valor": 680, "fb": P("Isso é só a soma; o teste compara a soma com B6 e responde VERDADEIRO ou FALSO.", "That's just the sum; the check compares the sum with B6 and answers TRUE or FALSE.")}]),
             [P("O teste é uma comparação: algo = outra coisa.", "The check is a comparison: something = something else."),
              P("De um lado B6, do outro SOMA(B2:B5).", "On one side B6, on the other SUM(B2:B5)."),
              P("Exemplo resolvido: **=B6=SOMA(B2:B5)**.", "Worked example: **=B6=SUM(B2:B5)**.")],
             P("FALSO: alguém digitou 640, mas as partes somam 680. O teste achou sozinho.", "FALSE: someone typed 640, but the parts add up to 680. The check found it by itself."),
             previsao=prev(P("O teste vai dar…", "The check will give…"), [P("VERDADEIRO", "TRUE"), P("FALSO", "FALSE")], 1,
                           P("120 + 300 + 180 + 80 = 680, não 640.", "120 + 300 + 180 + 80 = 680, not 640."))),
        esc(P("Numa tabela de **fatias do orçamento** (comida 45%, música 25%, decoração 20%, lanternas 15%), qual teste de sanidade faz sentido?", "In a table of **budget shares** (food 45%, music 25%, decorations 20%, lanterns 15%), which sanity check makes sense?"), [
            op("=SOMA(das fatias)=100%, que aqui dá FALSO (soma 105%)", "=SUM(of the shares)=100%, which here gives FALSE (it adds to 105%)", True, "Isso: fatias de um todo têm que fechar 100%. Sobraram 5%.", "Right: shares of a whole must add up to 100%. There's 5% too much."),
            op("=MÁXIMO(das fatias)<50%", "=MAX(of the shares)<50%", False, "Não é uma regra que sempre vale: uma fatia pode passar de 50%.", "It isn't a rule that always holds: a share can be over 50%."),
            op("Nenhum: porcentagem não se testa, porque cada fatia é calculada à parte", "None: percentages can't be checked, because each share is worked out separately", False, "Porcentagem de um todo é das coisas mais fáceis de testar.", "Shares of a whole are among the easiest things to check.")],
            [P("Qual regra sempre vale para fatias de um todo?", "Which rule always holds for shares of a whole?"),
             P("Some: 45 + 25 + 20 + 15.", "Add: 45 + 25 + 20 + 15."),
             P("Exemplo resolvido: soma **= 100%**; aqui dá 105%, FALSO.", "Worked example: sum **= 100%**; here it's 105%, FALSE.")],
            P("Teste bom confere uma regra que **sempre** deveria valer.", "A good check tests a rule that should **always** hold.")),
        num(P("Valores de dinheiro com centavos às vezes dão 0,30000000004 em vez de 0,3. Num teste de \"total = soma\", qual diferença máxima você aceitaria, em reais, usando =ABS(B6−SOMA(…))<limite?", "Money values with cents sometimes give 0.30000000004 instead of 0.3. In a \"total = sum\" check, what maximum difference would you accept, in dollars, using =ABS(B6−SUM(…))<limit?"), 0.01,
            [P("Diferença menor que um centavo é ruído de arredondamento.", "A difference smaller than one cent is rounding noise."),
             P("Um centavo em reais é…", "One cent in dollars is…"),
             P("Exemplo resolvido: **0,01**.", "Worked example: **0.01**.")],
            P("Com tolerância de um centavo, o teste não dá alarme falso por arredondamento.", "With a one-cent tolerance, the check doesn't raise a false alarm over rounding."),
            tol=0.0001, erros=[erro(1, "Um real inteiro esconderia erros de verdade de até R$ 0,99.", "A whole dollar would hide real errors of up to $0.99.")], unidade=P("R$", "$")),
    ],
    "diario": P("Teste de sanidade = fórmula que confere uma regra que sempre vale (=B6=SOMA(...), fatias = 100%, nada negativo). Com centavos, use uma tolerância: =ABS(dif)<0,01.", "Sanity check = a formula testing a rule that always holds (=B6=SUM(...), shares = 100%, nothing negative). With cents, use a tolerance: =ABS(diff)<0.01."),
}

# ---------- lição 4: premissas documentadas ----------
G_PREM = {**tab([P("Premissa", "Assumption"), P("Valor", "Value"), P("Fonte", "Source")], [P("Convidados", "Guests"), 60, P("Lista da Tâmia, 02/09", "Tâmia's list, 09/02")],
                [P("Reajuste dos preços", "Price rise"), "8%", P("Feira do mês passado", "Last month's market")]),
          **tab([ITEM, P("Por convidado (ano passado)", "Per guest (last year)"), P("Previsto", "Forecast")], [COMIDA, 5], [P("Bebida", "Drinks"), 2], [P("Lembrancinha", "Party favour"), 1.5], inicio=5)}
l_premissas = {
    "id": "premissas-documentadas", "mundo": "13", "tipo": "licao", "minutos": 6, "quem": "tamia",
    "titulo": P("Premissas documentadas", "Documented assumptions"),
    "seo": {"slug": "premissas-planilha-orcamento-excel", "titulo": P("Premissas na planilha: tirar números de dentro das fórmulas e documentar a fonte (aula grátis)", "Assumptions in a spreadsheet: taking numbers out of formulas and documenting the source (free lesson)"),
            "descricao": P("Aprenda a separar as premissas de um orçamento no Excel em células com rótulo e fonte, para qualquer pessoa conferir e mudar sem mexer nas fórmulas. Aula grátis.",
                           "Learn to separate a budget's assumptions in Excel into cells with a label and source, so anyone can check and change them without touching the formulas. Free lesson.")},
    "cartoes": [
        cartao(P("Na minha primeira versão eu escrevi **=B6*60*1,08**. Funcionava! Mas ninguém sabia o que era 60 nem 1,08, e quando a lista de convidados mudou, tive que caçar o 60 em vinte fórmulas.",
                 "In my first version I wrote **=B6*60*1.08**. It worked! But nobody knew what 60 or 1.08 were, and when the guest list changed, I had to hunt for the 60 in twenty formulas."), quem="tamia"),
        cartao(P("**Premissa** é tudo que você supõe: número de convidados, reajuste, câmbio. Cada uma vai numa célula própria, com **rótulo** e **fonte** (de onde veio, quando). As fórmulas apontam para lá, com $. Mudou a premissa, muda tudo, e quem audita vê de onde veio cada suposição.",
                 "An **assumption** is anything you suppose: number of guests, price rise, exchange rate. Each goes in its own cell, with a **label** and **source** (where it came from, when). The formulas point there, with $. Change the assumption and everything changes, and the auditor sees where each supposition came from."), quem="hazel",
               titulo=P("Uma célula, um rótulo, uma fonte", "One cell, one label, one source"),
               termo=(P("Premissa", "Assumption"), P("Um valor suposto que a planilha usa (convidados, reajuste, câmbio), guardado em célula própria com rótulo e fonte.", "A supposed value the spreadsheet uses (guests, price rise, exchange rate), kept in its own cell with a label and source."))),
    ],
    "exercicios": [
        esc(P("O que há de errado em **=B6*60*1,08**?", "What's wrong with **=B6*60*1.08**?"), [
            op("As premissas (60 convidados e 8% de reajuste) estão escondidas dentro da fórmula", "The assumptions (60 guests and an 8% rise) are hidden inside the formula", True, "Isso: ninguém vê, ninguém confere e, quando mudam, é preciso caçar em cada fórmula.", "Right: nobody sees them, nobody checks them and, when they change, you have to hunt in every formula."),
            op("A conta está errada: a multiplicação por 1,08 deveria vir antes dos convidados", "The maths is wrong: multiplying by 1.08 should come before the number of guests", False, "A conta até dá certo hoje; o problema é manter e auditar.", "The maths even works today; the problem is maintaining and auditing it."),
            op("Falta um SE", "It's missing an IF", False, "Não há decisão aqui: o problema são os números soltos.", "There's no decision here: the problem is the loose numbers.")],
            [P("O que são 60 e 1,08?", "What are 60 and 1.08?"),
             P("E se a lista de convidados mudar?", "And if the guest list changes?"),
             P("Exemplo resolvido: **premissas escondidas** na fórmula.", "Worked example: **hidden assumptions** in the formula.")],
            P("Número solto em fórmula é premissa sem nome.", "A loose number in a formula is an unnamed assumption.")),
        banc(P("Preencha o **Previsto** (C6:C8): custo por convidado × **convidados** × (1 + **reajuste**), apontando para as premissas no topo, sem digitar 60 nem 8%.", "Fill in the **Forecast** (C6:C8): cost per guest × **guests** × (1 + **price rise**), pointing to the assumptions at the top, without typing 60 or 8%."),
             grade(G_PREM, 3, 8, editaveis=["C6:C8"], solucao={"C6": "=B6*$B$2*(1+$B$3)"}, preencher="C6:C8", variacoes=[{"B2": 80, "B3": "10%"}], exige={"semNumeros": True}, numerosOk=[1],
                   formatos={"B": "dec2", "C": "moeda"}, chips=["$", "(1+"]),
             [P("Os convidados estão em B2 e o reajuste em B3: prenda os dois com $.", "Guests are in B2 and the price rise in B3: lock both with $."),
              P("Custo por convidado na própria linha (B6).", "Cost per guest on its own row (B6)."),
              P("Exemplo resolvido: C6 = **=B6*$B$2*(1+$B$3)** e copiar até C8.", "Worked example: C6 = **=B6*$B$2*(1+$B$3)** and copy down to C8.")],
             P("Mude os convidados para 80 e tudo acompanha. A fonte de cada premissa está do lado.", "Change guests to 80 and everything follows. Each assumption's source sits alongside."),
             previsao=prev(P("Qual vai ser o previsto da **comida**?", "What will the **food** forecast be?"), [P("R$ 300", "$300"), P("R$ 324", "$324"), P("R$ 5,40", "$5.40")], 1,
                           P("5 × 60 × 1,08 = 324.", "5 × 60 × 1.08 = 324."))),
        num(P("Se a lista subir para **80 convidados** (reajuste 8%), qual o previsto da **bebida**?", "If the list rises to **80 guests** (8% rise), what is the **drinks** forecast?"), 172.8,
            [P("2 por convidado.", "2 per guest."),
             P("2 × 80 × 1,08.", "2 × 80 × 1.08."),
             P("Exemplo resolvido: 2 × 80 × 1,08 = **172,8**.", "Worked example: 2 × 80 × 1.08 = **172.8**.")],
            P("Com premissas em células, a pergunta \"e se?\" se responde mudando uma célula.", "With assumptions in cells, the \"what if?\" question is answered by changing one cell."),
            tol=0.01, erros=[erro(129.6, "Esse é com 60 convidados.", "That's with 60 guests."), erro(160, "Faltou o reajuste de 8%.", "The 8% rise is missing.")], unidade=P("R$", "$")),
    ],
    "diario": P("Premissa em célula própria, com rótulo e fonte; fórmulas apontam para ela com $. Nada de número solto na fórmula.", "Assumption in its own cell, with a label and source; formulas point to it with $. No loose numbers in the formula."),
}

# ---------- desafio: auditar o orçamento de outra pessoa ----------
G_AUD = {**tab([P("Taxa do cartão", "Card fee"), "3%"]),
         **tab([ITEM, P("Qtd", "Qty"), P("Preço", "Price"), P("Custo", "Cost"), P("Com taxa", "With fee")],
               [COMIDA, 60, 5], [P("Bebida", "Drinks"), 60, 2], [LUZ, 20, 4], [P("Lembrancinha", "Party favour"), 60, 1.5], inicio=3),
         "D4": "=B4*C4", "D5": "=B5*C5", "D6": "=B6*20", "D7": "=B7*C7",
         "E4": "=D4*(1+$B$1)", "E5": "=D5*(1+$B$1)", "E6": "=D6*(1+$B$1)", "E7": "=D7*(1+B4)",
         "A8": TOT, "D8": "=SOMA(D4:D6)", "E8": "=SOMA(E4:E7)"}
FMT_AUD = {"C": "moeda", "D": "moeda", "E": "moeda"}
d_audit = {
    "id": "desafio-auditar-o-orcamento", "mundo": "13", "tipo": "desafio", "minutos": 8, "quem": "hazel",
    "titulo": P("Desafio: auditar o orçamento", "Challenge: auditing the budget"),
    "exercicios": [
        banc(P("Erro 1 de 3: o custo das **lanternas** parece certo hoje, mas vai quebrar se o preço mudar. Aponte a célula.", "Error 1 of 3: the **lanterns** cost looks right today, but will break if the price changes. Point to the cell."),
             grade(G_AUD, 5, 8, modo="apontar", resposta="D6", inicio="D4", rastrear=True, formatos=FMT_AUD,
                   fbCerto=P("D6 tem **=B6*20**: o preço está digitado na fórmula, em vez de apontar para C6.", "D6 has **=B6*20**: the price is typed into the formula, instead of pointing to C6.")),
             [P("Ligue Mostrar fórmulas ou o rastro na linha das lanternas.", "Turn on Show formulas or the trace on the lanterns row."),
              P("Compare com as vizinhas: as outras usam a coluna C.", "Compare with its neighbours: the others use column C."),
              P("Exemplo resolvido: **D6** (=B6*20).", "Worked example: **D6** (=B6*20).")],
             P("Um achado. Faltam dois.", "One found. Two to go.")),
        banc(P("Erro 2 de 3: a taxa do cartão de uma linha não vem de B1. Aponte a célula.", "Error 2 of 3: one row's card fee doesn't come from B1. Point to the cell."),
             grade(G_AUD, 5, 8, modo="apontar", resposta="E7", inicio="E4", rastrear=True, formatos=FMT_AUD,
                   fbCerto=P("E7 usa **B4** (60 convidados!) em vez de **$B$1**: foi uma cópia sem o cifrão.", "E7 uses **B4** (60 guests!) instead of **$B$1**: it was a copy without the dollar sign.")),
             [P("Rastreie os precedentes de cada célula da coluna E.", "Trace the precedents of each cell in column E."),
              P("Qual delas não aponta para B1?", "Which one doesn't point to B1?"),
              P("Exemplo resolvido: **E7** aponta para B4.", "Worked example: **E7** points to B4.")],
             P("Dois achados.", "Two found.")),
        banc(P("Erro 3 de 3: um total deixa um item de fora. Aponte a célula.", "Error 3 of 3: one total leaves an item out. Point to the cell."),
             grade(G_AUD, 5, 8, modo="apontar", resposta="D8", inicio="E8", rastrear=True, formatos=FMT_AUD,
                   fbCerto=P("D8 soma **D4:D6** e esquece a lembrancinha (D7). O E8 soma até a linha 7.", "D8 adds **D4:D6** and forgets the party favour (D7). E8 adds down to row 7.")),
             [P("Compare os intervalos dos dois totais.", "Compare the ranges of the two totals."),
              P("Um vai até a linha 7, o outro não.", "One goes down to row 7, the other doesn't."),
              P("Exemplo resolvido: **D8** (=SOMA(D4:D6)).", "Worked example: **D8** (=SUM(D4:D6)).")],
             P("Três erros achados, sem refazer o orçamento.", "Three errors found, without redoing the budget.")),
        esc(P("Para fechar a auditoria, o que você entrega para a Tâmia?", "To close the audit, what do you hand to Tâmia?"), [
            op("Um registro: o que foi conferido, os 3 erros com célula e correção, e um teste de sanidade para o total", "A record: what was checked, the 3 errors with cell and fix, and a sanity check for the total", True, "Isso: quem vier depois sabe o que já foi visto, e o teste continua vigiando.", "Right: whoever comes next knows what's been looked at, and the check keeps watch."),
            op("A planilha corrigida, sem comentar nada: ela só quer o número certo, e falar dos erros pode deixar a equipe sem graça", "The fixed spreadsheet, without commenting: she only wants the right number, and errors embarrass the team", False, "Sem registro, ninguém sabe o que mudou nem por quê, e o mesmo erro volta.", "Without a record, nobody knows what changed or why, and the same error comes back."),
            op("Uma planilha nova do zero", "A brand-new spreadsheet from scratch", False, "Refazer tudo traz erros novos; auditar é achar e corrigir.", "Redoing everything brings new errors; auditing is finding and fixing.")],
            [P("O que a próxima pessoa precisa saber?", "What does the next person need to know?"),
             P("O que foi visto, o que mudou, o que continua vigiando.", "What was seen, what changed, what keeps watch."),
             P("Exemplo resolvido: **registro + correções + teste**.", "Worked example: **record + fixes + check**.")],
            P("Auditoria sem registro é só uma opinião.", "An audit without a record is just an opinion.")),
    ],
}

LICOES = [l_origem, l_avaliar, l_sanidade, l_premissas]
DESAFIO = d_audit

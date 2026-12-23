"""Mundo 11 · Charts: escolher o gráfico pela pergunta, colunas, linhas e dispersão, eixo honesto, painel e texto alternativo."""
from pecas import P, op, cartao, esc, num, banc, prev, erro, NOZ, AVE, BOL, PIN

COR = "#3D6FB0"
TEMA = (P("Gráficos", "Charts"),
        P("A Hazel vai apresentar o armazém para a vila. Tabela ninguém lê de longe: você escolhe o gráfico pela pergunta, deixa o eixo honesto e escreve o texto que descreve o gráfico para quem não pode vê-lo.",
          "Hazel is presenting the warehouse to the village. Nobody reads a table from far away: you choose the chart by the question, keep the axis honest and write the text that describes the chart for anyone who can't see it."))

MESES6 = [P("jan", "Jan"), P("fev", "Feb"), P("mar", "Mar"), P("abr", "Apr"), P("mai", "May"), P("jun", "Jun")]
VENDAS_MES = [80, 114, 113, 126, 140, 151]
ITENS4 = [NOZ, AVE, BOL, PIN]
VENDAS_ITEM = [176, 90, 34, 62]
# temperatura do dia × garrafas de suco vendidas na feira (dispersão)
PONTOS = [[14, 12], [16, 15], [18, 19], [19, 18], [21, 24], [23, 27], [24, 26], [26, 33], [28, 35], [30, 40]]


def gr(categorias=None, series=None, meta=None, **kw):
    d = {"tipo": "grafico", "categorias": categorias or [], "series": series or []}
    if meta:
        d["meta"] = meta
    d.update({k: v for k, v in kw.items() if v is not None})
    return d


def s(nome, valores):
    return {"nome": nome, "valores": valores}


VENDAS = P("Vendas (R$)", "Sales ($)")
POR_ITEM = dict(categorias=ITENS4, series=[s(VENDAS, VENDAS_ITEM)], eixos={"x": P("Item", "Item")})
POR_MES = dict(categorias=MESES6, series=[s(VENDAS, VENDAS_MES)], eixos={"x": P("Mês", "Month")})
DISP = dict(pontos=PONTOS, eixos={"x": P("Temperatura (°C)", "Temperature (°C)"), "y": P("Garrafas de suco", "Juice bottles")})

# ---------------------------------------------------------------------------------------------------
l_pergunta = {
    "id": "que-pergunta-o-grafico-responde", "mundo": "11", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Que pergunta o gráfico responde?", "What question does the chart answer?"),
    "seo": {"slug": "qual-grafico-usar-excel", "titulo": P("Qual gráfico usar no Excel: colunas, linhas, dispersão ou pizza (aula grátis)", "Which chart to use in Excel: columns, lines, scatter or pie (free lesson)"),
            "descricao": P("Aprenda a escolher o gráfico pela pergunta: comparar categorias, mostrar evolução no tempo, relação entre duas medidas ou partes de um todo. Aula grátis de Excel com exercícios.",
                           "Learn to choose the chart by the question: comparing categories, showing change over time, the relationship between two measures or parts of a whole. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("Antes de clicar em Inserir › Gráfico, eu escrevo a **pergunta** que o gráfico vai responder. O tipo de gráfico sai dela, não do gosto.",
                 "Before clicking Insert › Chart, I write down the **question** the chart will answer. The chart type comes from it, not from taste."), quem="hazel"),
        cartao(P("**Comparar** categorias (qual item vende mais?): **colunas**. **Evolução** no tempo (as vendas estão subindo?): **linhas**. **Relação** entre duas medidas (calor vende mais suco?): **dispersão**. **Partes de um todo**, com poucas fatias: **pizza**.",
                 "**Comparing** categories (which item sells most?): **columns**. **Change** over time (are sales going up?): **lines**. **Relationship** between two measures (does heat sell more juice?): **scatter**. **Parts of a whole**, with few slices: **pie**."),
               titulo=P("Quatro perguntas, quatro gráficos", "Four questions, four charts"),
               termo=(P("Gráfico de colunas", "Column chart"), P("Barras verticais, uma por categoria; o melhor para comparar quantidades.", "Vertical bars, one per category; the best for comparing amounts."))),
        cartao(P("Mesmos dados, quatro jeitos de mostrar. Troque o tipo e veja qual deixa a resposta óbvia.", "Same data, four ways to show it. Switch the type and see which makes the answer obvious."), quem="tamia",
               bancada=gr(**POR_ITEM, titulo=P("Vendas por item no semestre", "Sales by item in the half-year"))),
    ],
    "exercicios": [
        esc(P("A pergunta é \"**as vendas estão subindo** mês a mês?\". Qual gráfico?", "The question is \"**are sales going up** month by month?\". Which chart?"), [
            op("Linhas", "Lines", True, "Isso: a linha mostra a direção ao longo do tempo.", "Right: the line shows the direction over time."),
            op("Pizza", "Pie", False, "Pizza mostra partes de um todo; meses não são fatias de nada.", "Pie shows parts of a whole; months aren't slices of anything."),
            op("Dispersão", "Scatter", False, "Dispersão cruza duas medidas; aqui há uma medida no tempo.", "Scatter crosses two measures; here there's one measure over time.")],
            [P("A palavra-chave é \"subindo\": é sobre o tempo.", "The key word is \"going up\": it's about time."),
             P("Qual gráfico liga os pontos em ordem?", "Which chart joins the points in order?"),
             P("Exemplo resolvido: evolução no tempo → **linhas**.", "Worked example: change over time → **lines**.")],
            P("Tempo no eixo horizontal, linha ligando os meses.", "Time on the horizontal axis, a line joining the months.")),
        banc(P("A Hazel quer saber **qual item vendeu mais** no semestre. Escolha o gráfico que deixa isso óbvio.", "Hazel wants to know **which item sold the most** in the half-year. Choose the chart that makes this obvious."),
             gr(**POR_ITEM, titulo=P("Vendas por item no semestre", "Sales by item in the half-year"), inicial={"tipo": "linhas", "zero": True}, meta={"tipo": "colunas", "zero": True},
                tipos=["colunas", "linhas", "pizza"]),
             [P("É uma comparação entre categorias.", "It's a comparison between categories."),
              P("Linha ligando itens sugere uma ordem que não existe.", "A line joining items suggests an order that doesn't exist."),
              P("Exemplo resolvido: **Colunas**, com o eixo no zero.", "Worked example: **Columns**, with the axis at zero.")],
             P("Uma coluna por item: as nozes saltam aos olhos.", "One column per item: the walnuts jump out."),
             previsao=prev(P("Qual item vai aparecer com a coluna mais alta?", "Which item will have the tallest column?"), [P("Nozes", "Walnuts"), P("Avelãs", "Hazelnuts"), P("Bolotas", "Acorns")], 0,
                           P("Nozes: 176, quase o dobro das avelãs.", "Walnuts: 176, almost double the hazelnuts."))),
        esc(P("Quando a **pizza** é uma boa escolha?", "When is a **pie** a good choice?"), [
            op("Partes de um todo, com poucas fatias (até umas 4 ou 5)", "Parts of a whole, with few slices (up to about 4 or 5)", True, "Isso: com muitas fatias, ninguém compara ângulos parecidos.", "Right: with many slices, nobody can compare similar angles."),
            op("Sempre que houver porcentagens, seja qual for o número de fatias", "Whenever there are percentages, however many slices there may be", False, "Porcentagens que não somam 100% (como crescimento) não são fatias.", "Percentages that don't add up to 100% (such as growth) aren't slices."),
            op("Para mostrar a evolução no tempo", "To show change over time", False, "Tempo pede linhas.", "Time calls for lines.")],
            [P("As fatias juntas precisam formar o quê?", "Together the slices must form what?"),
             P("Olho humano compara mal ângulos parecidos.", "The human eye compares similar angles badly."),
             P("Exemplo resolvido: **um todo, poucas fatias**.", "Worked example: **one whole, few slices**.")],
            P("Na dúvida entre pizza e colunas, colunas comparam melhor.", "When in doubt between pie and columns, columns compare better.")),
    ],
    "diario": P("Pergunta primeiro, gráfico depois: comparar = colunas; tempo = linhas; relação = dispersão; partes de um todo (poucas) = pizza.", "Question first, chart second: compare = columns; time = lines; relationship = scatter; parts of a whole (few) = pie."),
}

# ---------------------------------------------------------------------------------------------------
l_tipos = {
    "id": "colunas-linhas-e-dispersao", "mundo": "11", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Colunas, linhas e dispersão", "Columns, lines and scatter"),
    "seo": {"slug": "grafico-de-linhas-e-dispersao-excel", "titulo": P("Gráfico de linhas e de dispersão no Excel: quando usar cada um (aula grátis)", "Line and scatter charts in Excel: when to use each (free lesson)"),
            "descricao": P("Veja a diferença entre gráfico de colunas, de linhas e de dispersão, e como ler uma tendência e uma relação entre duas medidas. Aula grátis de Excel com exercícios.",
                           "See the difference between column, line and scatter charts, and how to read a trend and a relationship between two measures. Free Excel lesson with exercises.")},
    "cartoes": [
        cartao(P("O gráfico de **linhas** liga os pontos na ordem: serve quando a ordem significa algo, como os meses. Ligar itens (nozes, avelãs, bolotas) com uma linha inventa uma \"subida\" entre coisas que não têm ordem.",
                 "A **line** chart joins the points in order: it works when the order means something, like months. Joining items (walnuts, hazelnuts, acorns) with a line invents a \"rise\" between things that have no order."), quem="hazel"),
        cartao(P("A **dispersão** põe uma medida em cada eixo: cada ponto é um dia, com a temperatura (x) e as garrafas de suco vendidas (y). Se os pontos sobem juntos, as duas coisas andam juntas, o que não prova que uma causa a outra.",
                 "A **scatter** chart puts one measure on each axis: each point is a day, with the temperature (x) and the juice bottles sold (y). If the points rise together, the two things move together, which doesn't prove one causes the other."),
               titulo=P("Duas medidas, um ponto por registro", "Two measures, one point per record"),
               termo=(P("Dispersão", "Scatter chart"), P("Gráfico com uma medida em cada eixo e um ponto por registro; mostra se duas medidas andam juntas.", "A chart with one measure on each axis and one point per record; it shows whether two measures move together."))),
    ],
    "exercicios": [
        banc(P("Monte o gráfico que mostra **como as vendas evoluíram** de janeiro a junho.", "Build the chart that shows **how sales evolved** from January to June."),
             gr(**POR_MES, titulo=P("Vendas por mês", "Sales by month"), inicial={"tipo": "pizza", "zero": True}, meta={"tipo": "linhas"}, tipos=["colunas", "linhas", "pizza"]),
             [P("A pergunta é sobre o tempo.", "The question is about time."),
              P("Qual gráfico liga os meses em ordem?", "Which chart joins the months in order?"),
              P("Exemplo resolvido: **Linhas**.", "Worked example: **Lines**.")],
             P("A linha sobe quase todo mês: o semestre foi de crescimento.", "The line rises almost every month: the half-year was one of growth."),
             previsao=prev(P("De janeiro a junho, as vendas…", "From January to June, sales…"), [P("subiram", "went up"), P("caíram", "went down"), P("ficaram iguais", "stayed the same")], 0,
                           P("De 80 para 151: quase dobraram.", "From 80 to 151: they almost doubled."))),
        banc(P("A Tâmia desconfia que **dia quente vende mais suco**. Escolha o gráfico que mostra a relação entre temperatura e garrafas vendidas.", "Tâmia suspects that **hot days sell more juice**. Choose the chart that shows the relationship between temperature and bottles sold."),
             gr(**DISP, titulo=P("Temperatura × garrafas de suco (10 dias)", "Temperature × juice bottles (10 days)"), inicial={"tipo": "colunas", "zero": False}, meta={"tipo": "dispersao"}, tipos=["colunas", "dispersao"]),
             [P("São duas medidas por dia.", "There are two measures per day."),
              P("Um ponto por dia, uma medida em cada eixo.", "One point per day, one measure on each axis."),
              P("Exemplo resolvido: **Dispersão**.", "Worked example: **Scatter**.")],
             P("Os pontos sobem para a direita: mais calor, mais suco.", "The points rise to the right: more heat, more juice.")),
        esc(P("Os pontos da dispersão sobem juntos. O que dá para concluir?", "The scatter points rise together. What can you conclude?"), [
            op("Que temperatura e vendas de suco andam juntas; não prova sozinho que uma causa a outra", "That temperature and juice sales move together; on its own it doesn't prove one causes the other", True, "Isso: andar junto é correlação. Aqui a causa é plausível, mas o gráfico sozinho não prova.", "Right: moving together is correlation. Here the cause is plausible, but the chart alone doesn't prove it."),
            op("Que o calor causa as vendas, com certeza: se os pontos sobem juntos, uma coisa provoca a outra", "That heat causes the sales, for sure: if the points rise together, one thing brings about the other", False, "Pode ser, mas o gráfico mostra só que andam juntos: pode haver outra causa (férias, feira cheia).", "It may, but the chart only shows they move together: there could be another cause (holidays, a busy market)."),
            op("Nada, porque não é gráfico de colunas", "Nothing, because it isn't a column chart", False, "A dispersão é exatamente o gráfico para essa pergunta.", "Scatter is exactly the chart for this question.")],
            [P("O que a dispersão mostra: causa ou relação?", "What does scatter show: cause or relationship?"),
             P("Pense em outras coisas que mudam no verão.", "Think of other things that change in summer."),
             P("Exemplo resolvido: **andam juntas** (correlação), causa **não provada**.", "Worked example: **move together** (correlation), cause **not proven**.")],
            P("Correlação aponta onde investigar; não fecha a investigação.", "Correlation points where to investigate; it doesn't close the investigation.")),
    ],
    "diario": P("Linhas só quando a ordem significa algo (tempo). Dispersão: duas medidas, um ponto por registro; mostra relação, não causa.", "Lines only when the order means something (time). Scatter: two measures, one point per record; it shows a relationship, not a cause."),
}

# ---------------------------------------------------------------------------------------------------
TRIM = dict(categorias=[P("Loja A", "Shop A"), P("Loja B", "Shop B"), P("Loja C", "Shop C")], series=[s(P("Vendas (R$)", "Sales ($)"), [100, 102, 104])], eixos={"x": P("Loja", "Shop")})
l_eixo = {
    "id": "eixo-que-comeca-no-zero", "mundo": "11", "tipo": "licao", "minutos": 6, "quem": "tamia",
    "titulo": P("Eixo que começa no zero", "An axis that starts at zero"),
    "seo": {"slug": "grafico-eixo-comeca-no-zero", "titulo": P("Gráfico enganoso: por que o eixo das colunas começa no zero (aula grátis)", "Misleading charts: why the column axis starts at zero (free lesson)"),
            "descricao": P("Aprenda a reconhecer um gráfico de colunas que exagera diferenças porque o eixo não começa no zero, e quando o gráfico de linhas pode cortar o eixo. Aula grátis de Excel.",
                           "Learn to spot a column chart that exaggerates differences because the axis doesn't start at zero, and when a line chart can cut the axis. Free Excel lesson.")},
    "cartoes": [
        cartao(P("Olha que diferença enorme entre as lojas! A loja C vende cinco vezes o que a A vende!", "Look at the huge difference between the shops! Shop C sells five times what A does!"), quem="tamia",
               bancada=gr(**TRIM, titulo=P("Vendas por loja", "Sales by shop"), inicial={"tipo": "colunas", "zero": False}, fixo=True)),
        cartao(P("Leia os números: 100, 102 e 104. A diferença é de 4%. O gráfico engana porque o eixo começa em 99: a coluna da A quase some. Na coluna, o **tamanho** é a mensagem, então o eixo precisa começar no **zero**. O Excel às vezes corta o eixo sozinho: confira em Formatar Eixo › Mínimo.",
                 "Read the numbers: 100, 102 and 104. The difference is 4%. The chart misleads because the axis starts at 99: column A almost vanishes. In a column chart, **size** is the message, so the axis must start at **zero**. Excel sometimes cuts the axis by itself: check Format Axis › Minimum."), quem="hazel",
               titulo=P("Coluna: o tamanho é a mensagem", "Column: size is the message"),
               termo=(P("Eixo truncado", "Truncated axis"), P("Eixo que não começa no zero; numa coluna, faz diferenças pequenas parecerem enormes.", "An axis that doesn't start at zero; in a column chart, it makes small differences look huge."))),
        cartao(P("No gráfico de **linhas**, a mensagem é a **variação**, não o tamanho. Aí pode começar o eixo perto dos dados, para a subida aparecer, desde que os números do eixo estejam à vista.",
                 "In a **line** chart, the message is the **change**, not the size. There you can start the axis near the data, so the rise shows, as long as the axis numbers are visible."),
               titulo=P("Linhas podem aproximar", "Lines can zoom in")),
    ],
    "exercicios": [
        banc(P("Conserte o gráfico da Tâmia para que ele não exagere a diferença entre as lojas.", "Fix Tâmia's chart so it doesn't exaggerate the difference between the shops."),
             gr(**TRIM, titulo=P("Vendas por loja", "Sales by shop"), inicial={"tipo": "colunas", "zero": False}, meta={"tipo": "colunas", "zero": True}, tipos=["colunas", "linhas"]),
             [P("O tipo está certo: é comparação entre lojas.", "The type is right: it's a comparison between shops."),
              P("O problema está onde o eixo começa.", "The problem is where the axis starts."),
              P("Exemplo resolvido: **Colunas** com **O eixo começa no zero** marcado.", "Worked example: **Columns** with **The axis starts at zero** ticked.")],
             P("Com o eixo no zero, as três colunas ficam quase iguais, que é a verdade.", "With the axis at zero, the three columns look almost the same, which is the truth.")),
        num(P("Em porcentagem, quanto a loja C (104) vende **a mais** que a loja A (100)?", "As a percentage, how much **more** does shop C (104) sell than shop A (100)?"), 4,
            [P("Diferença dividida pelo valor de base.", "Difference divided by the base value."),
             P("(104 − 100) ÷ 100.", "(104 − 100) ÷ 100."),
             P("Exemplo resolvido: 4 ÷ 100 = **4%**.", "Worked example: 4 ÷ 100 = **4%**.")],
            P("4% a mais, bem longe de cinco vezes. O gráfico cortado contava outra história.", "4% more, a long way from five times. The cut chart told a different story."),
            erros=[erro(400, "Isso é o que o gráfico cortado parece dizer; os números dizem 4%.", "That's what the cut chart seems to say; the numbers say 4%."), erro(0.04, "Escreva em porcentagem: 4.", "Write it as a percentage: 4.")], unidade=P("%", "%")),
        esc(P("Num gráfico de **linhas** da temperatura da semana (entre 18 °C e 24 °C), o eixo pode começar em 15 °C?", "In a **line** chart of the week's temperature (between 18 °C and 24 °C), can the axis start at 15 °C?"), [
            op("Pode: na linha a mensagem é a variação, e os números do eixo ficam à vista", "Yes: in a line the message is the change, and the axis numbers stay visible", True, "Isso: começar em zero deixaria a linha achatada, escondendo a variação que importa.", "Right: starting at zero would flatten the line, hiding the change that matters."),
            op("Não: todo eixo de número tem que começar no zero, em qualquer tipo de gráfico", "No: every number axis has to start at zero, whatever type of chart it is", False, "Essa regra vale para colunas e barras, onde o comprimento é a mensagem.", "That rule is for columns and bars, where length is the message."),
            op("Só se tirar os números do eixo", "Only if you remove the axis numbers", False, "Pelo contrário: os números precisam aparecer para ninguém se enganar.", "On the contrary: the numbers must show so nobody is misled.")],
            [P("Qual é a mensagem de uma linha?", "What is a line's message?"),
             P("Colunas: tamanho. Linhas: …", "Columns: size. Lines: …"),
             P("Exemplo resolvido: linhas mostram **variação**; pode aproximar com os números visíveis.", "Worked example: lines show **change**; you can zoom in with the numbers visible.")],
            P("Colunas no zero; linhas podem aproximar.", "Columns at zero; lines can zoom in.")),
    ],
    "diario": P("Coluna: o tamanho é a mensagem, eixo no zero. Linha: a variação é a mensagem, pode aproximar com os números à vista.", "Column: size is the message, axis at zero. Line: change is the message, you can zoom in with the numbers visible."),
}

# ---------------------------------------------------------------------------------------------------
l_painel = {
    "id": "painel-simples-e-texto-alternativo", "mundo": "11", "tipo": "licao", "minutos": 6, "quem": "hazel",
    "titulo": P("Painel simples e texto alternativo", "A simple dashboard and alt text"),
    "seo": {"slug": "painel-dashboard-excel-texto-alternativo", "titulo": P("Painel (dashboard) simples no Excel e texto alternativo do gráfico (aula grátis)", "A simple Excel dashboard and chart alt text (free lesson)"),
            "descricao": P("Monte um painel simples no Excel com poucos gráficos que respondem perguntas claras e escreva o texto alternativo que descreve cada gráfico. Aula grátis com exercícios.",
                           "Build a simple Excel dashboard with a few charts that answer clear questions and write the alt text that describes each chart. Free lesson with exercises.")},
    "cartoes": [
        cartao(P("Um **painel** bom tem poucos gráficos, cada um com um **título que é a resposta** (\"Nozes vendem o dobro das avelãs\"), e não o nome dos dados (\"Vendas por item\"). Cores só para destacar o que importa, e nada de 3D: o efeito distorce o tamanho.",
                 "A good **dashboard** has few charts, each with a **title that is the answer** (\"Walnuts sell double the hazelnuts\"), not the name of the data (\"Sales by item\"). Colours only to highlight what matters, and no 3D: the effect distorts size."), quem="hazel",
               termo=(P("Painel", "Dashboard"), P("Uma página com poucos gráficos e números que respondem às perguntas principais de um assunto.", "A page with a few charts and numbers answering the main questions on a subject."))),
        cartao(P("Nem todo mundo vê o gráfico: quem usa leitor de tela ouve o **texto alternativo**. Ele diz o tipo, o que é comparado e a conclusão: \"Gráfico de colunas das vendas por item no semestre: nozes R$ 176, avelãs 90, pinhões 62, bolotas 34. Nozes vendem quase o dobro do segundo colocado.\" No Excel: botão direito no gráfico › Exibir Texto Alt.",
                 "Not everyone sees the chart: screen reader users hear the **alt text**. It says the type, what's being compared and the conclusion: \"Column chart of sales by item in the half-year: walnuts $176, hazelnuts 90, pine nuts 62, acorns 34. Walnuts sell almost double the runner-up.\" In Excel: right-click the chart › View Alt Text."),
               titulo=P("O gráfico em palavras", "The chart in words"),
               termo=(P("Texto alternativo", "Alt text"), P("A descrição em texto de uma imagem ou gráfico, lida por leitores de tela.", "The text description of an image or chart, read by screen readers."))),
    ],
    "exercicios": [
        esc(P("Qual é o melhor texto alternativo para o gráfico de vendas por mês?", "Which is the best alt text for the sales-by-month chart?"), [
            op("Gráfico de linhas das vendas de janeiro a junho: de R$ 80 para R$ 151, subindo quase todo mês.", "Line chart of sales from January to June: from $80 to $151, rising almost every month.", True, "Isso: tipo, o que mostra, os números-chave e a conclusão.", "Right: type, what it shows, the key figures and the conclusion."),
            op("Gráfico", "Chart", False, "Não diz nada: quem não vê o gráfico fica sem a informação.", "It says nothing: anyone who can't see the chart gets no information."),
            op("Imagem colorida do painel, com uma linha verde bonita que sobe e desce sobre um fundo claro, feita pela Hazel", "Colourful image of the dashboard, with a nice green line going up and down on a light background, by Hazel", False, "Descreve a aparência, não a informação.", "It describes the look, not the information.")],
            [P("O que quem não vê precisa saber?", "What does someone who can't see it need to know?"),
             P("Tipo, assunto, números-chave, conclusão.", "Type, subject, key figures, conclusion."),
             P("Exemplo resolvido: o texto com **linhas, jan a jun, 80 → 151, subindo**.", "Worked example: the text with **lines, Jan to Jun, 80 → 151, rising**.")],
            P("Texto alternativo = o gráfico contado em uma ou duas frases.", "Alt text = the chart told in one or two sentences.")),
        banc(P("Classifique cada escolha de painel: ajuda ou atrapalha?", "Classify each dashboard choice: helps or hinders?"),
             {"tipo": "classificar", "categorias": [{"id": "ajuda", "texto": P("Ajuda", "Helps")}, {"id": "atrapalha", "texto": P("Atrapalha", "Hinders")}],
              "itens": [
                  {"texto": P("Título que diz a conclusão: \"Vendas quase dobraram no semestre\"", "A title stating the conclusion: \"Sales almost doubled in the half-year\""), "certa": "ajuda"},
                  {"texto": P("Gráfico de pizza em 3D com 9 fatias", "A 3D pie chart with 9 slices"), "certa": "atrapalha", "fb": P("3D distorce as fatias, e 9 fatias ninguém compara.", "3D distorts the slices, and nobody can compare 9 slices.")},
                  {"texto": P("Uma cor de destaque só na barra que importa", "One highlight colour only on the bar that matters"), "certa": "ajuda"},
                  {"texto": P("Doze gráficos na mesma página", "Twelve charts on the same page"), "certa": "atrapalha", "fb": P("Muitos gráficos escondem a resposta; escolha os que respondem às perguntas principais.", "Too many charts hide the answer; pick the ones that answer the main questions.")},
                  {"texto": P("Texto alternativo em cada gráfico", "Alt text on every chart"), "certa": "ajuda"},
                  {"texto": P("Cor como único jeito de saber qual linha é qual", "Colour as the only way to tell which line is which"), "certa": "atrapalha", "fb": P("Quem não distingue cores se perde; ponha rótulos ou legenda com texto.", "People who can't tell colours apart get lost; add labels or a text legend.")},
              ]},
             [P("Pense em quem lê o painel de longe, com pressa ou sem ver cores.", "Think of someone reading the dashboard from afar, in a hurry or without seeing colours."),
              P("3D, excesso e cor sozinha atrapalham.", "3D, excess and colour alone hinder."),
              P("Exemplo resolvido: **ajudam** título-conclusão, um destaque e texto alternativo; **atrapalham** pizza 3D, doze gráficos e cor sozinha.", "Worked example: **helping** are the conclusion title, one highlight and alt text; **hindering** are the 3D pie, twelve charts and colour alone.")],
             P("Painel bom é curto, honesto e legível por todo mundo.", "A good dashboard is short, honest and readable by everyone.")),
        esc(P("Qual é o melhor **título** para o gráfico de colunas das vendas por item?", "Which is the best **title** for the sales-by-item column chart?"), [
            op("Nozes vendem quase o dobro das avelãs", "Walnuts sell almost double the hazelnuts", True, "Isso: o título já entrega a resposta, e o gráfico prova.", "Right: the title delivers the answer, and the chart proves it."),
            op("Gráfico 1", "Chart 1", False, "Não diz nada sobre o que olhar.", "It says nothing about what to look at."),
            op("Vendas_por_item_semestre_v3_final_ok", "Sales_by_item_halfyear_v3_final_ok", False, "Nome de arquivo não é título.", "A file name isn't a title.")],
            [P("O título pode responder à pergunta.", "The title can answer the question."),
             P("Qual é a conclusão do gráfico?", "What is the chart's conclusion?"),
             P("Exemplo resolvido: **Nozes vendem quase o dobro das avelãs**.", "Worked example: **Walnuts sell almost double the hazelnuts**.")],
            P("Título-conclusão: quem passa rápido já leva a mensagem.", "Conclusion title: anyone skimming still gets the message.")),
    ],
    "diario": P("Painel: poucos gráficos, título que é a conclusão, destaque com propósito, sem 3D. Texto alternativo: tipo, assunto, números-chave e conclusão.", "Dashboard: few charts, a title that is the conclusion, purposeful highlight, no 3D. Alt text: type, subject, key figures and conclusion."),
}

# ---------------------------------------------------------------------------------------------------
ESTOQUE = dict(categorias=ITENS4, series=[s(P("Estoque (un.)", "Stock (units)"), [42, 18, 7, 25])], eixos={"x": P("Item", "Item")})
d_painel = {
    "id": "desafio-painel-do-armazem", "mundo": "11", "tipo": "desafio", "minutos": 8, "quem": "hazel",
    "titulo": P("Desafio: o painel do armazém", "Challenge: the warehouse dashboard"),
    "exercicios": [
        banc(P("Pergunta 1 do painel: **qual item está com o estoque mais baixo?** Monte o gráfico honesto.", "Dashboard question 1: **which item has the lowest stock?** Build the honest chart."),
             gr(**ESTOQUE, titulo=P("Bolotas: só 7 unidades no estoque", "Acorns: only 7 units in stock"), inicial={"tipo": "pizza", "zero": False}, meta={"tipo": "colunas", "zero": True}),
             [P("Comparar itens.", "Comparing items."),
              P("Colunas comparam; o eixo vai no zero.", "Columns compare; the axis goes at zero."),
              P("Exemplo resolvido: **Colunas** + **eixo no zero**.", "Worked example: **Columns** + **axis at zero**.")],
             P("Bolotas lá embaixo: hora de repor.", "Acorns way down: time to restock.")),
        banc(P("Pergunta 2: **as vendas estão crescendo?**", "Question 2: **are sales growing?**"),
             gr(**POR_MES, titulo=P("Vendas quase dobraram no semestre", "Sales almost doubled in the half-year"), inicial={"tipo": "colunas", "zero": True}, meta={"tipo": "linhas"}),
             [P("É sobre o tempo.", "It's about time."),
              P("A linha liga os meses.", "The line joins the months."),
              P("Exemplo resolvido: **Linhas**.", "Worked example: **Lines**.")],
             P("Linha subindo: o painel responde em um segundo.", "A rising line: the dashboard answers in a second.")),
        banc(P("Pergunta 3: **o calor tem a ver com as vendas de suco?**", "Question 3: **does heat have anything to do with juice sales?**"),
             gr(**DISP, titulo=P("Dias mais quentes, mais suco vendido", "Hotter days, more juice sold"), inicial={"tipo": "colunas", "zero": True}, meta={"tipo": "dispersao"}),
             [P("Duas medidas por dia.", "Two measures per day."),
              P("Um ponto por dia.", "One point per day."),
              P("Exemplo resolvido: **Dispersão**.", "Worked example: **Scatter**.")],
             P("Três perguntas, três gráficos certos.", "Three questions, three right charts.")),
        esc(P("Para fechar o painel, qual texto alternativo vai no gráfico do estoque?", "To finish the dashboard, which alt text goes on the stock chart?"), [
            op("Gráfico de colunas do estoque por item: nozes 42, pinhões 25, avelãs 18, bolotas 7. Bolotas estão no nível mais baixo e precisam de reposição.", "Column chart of stock by item: walnuts 42, pine nuts 25, hazelnuts 18, acorns 7. Acorns are at the lowest level and need restocking.", True, "Isso: tipo, números e conclusão, na ordem que importa.", "Right: type, figures and conclusion, in the order that matters."),
            op("Colunas verdes de altura variada", "Green columns of varying height", False, "Aparência, sem informação.", "Appearance, no information."),
            op("Ver tabela", "See table", False, "Ajuda pouco: diga a conclusão no próprio texto.", "That helps little: state the conclusion in the text itself.")],
            [P("Tipo, assunto, números, conclusão.", "Type, subject, figures, conclusion."),
             P("Qual é a conclusão do gráfico do estoque?", "What's the stock chart's conclusion?"),
             P("Exemplo resolvido: o texto que termina em **bolotas precisam de reposição**.", "Worked example: the text ending in **acorns need restocking**.")],
            P("Painel pronto: três perguntas, três gráficos honestos e cada um contado em texto.", "Dashboard ready: three questions, three honest charts, each one told in text.")),
    ],
}

LICOES = [l_pergunta, l_tipos, l_eixo, l_painel]
DESAFIO = d_painel

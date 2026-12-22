# Squirrel.sheet

**Organize. Calculate. Discover.**
Jogo educacional gratuito e open source da [Code Fauna](https://yucavalcante.com/code-fauna/): um curso de Excel do zero, jogando, em português e inglês. Tudo o que se aprende vale para o Excel e para o Google Planilhas.

**Jogar:** [yucavalcante.com/squirrel-sheet](https://yucavalcante.com/squirrel-sheet/) · **Ementa:** [/ementa/](https://yucavalcante.com/squirrel-sheet/ementa/)

## O jogo

O armazém da Hazel perdeu o controle do estoque e do orçamento. Com a esquilo Hazel e a aprendiz Tâmia, você monta planilhas que respondem a problemas reais, numa planilha de verdade: digita fórmulas, clica nas células para inserir o endereço, copia para baixo e confere.

No ar: **os 14 mundos**, com 56 lições e 14 desafios; o desafio do mundo 14 é o projeto final do GDD.

| Mundo | Tema | O que se aprende |
| --- | --- | --- |
| 01 Cells | Células | grade e endereço, número, texto, data e lógico, a primeira fórmula, apontar em vez de digitar |
| 02 References | Referências | copiar fórmulas, o cifrão ($A$1), referências mistas, intervalos |
| 03 Math | Contas | ordem das operações, SOMA e MÉDIA, MÍNIMO, MÁXIMO e contagens, porcentagem e ARRED |
| 04 Logic | Lógica | comparações, SE, E e OU, erros (#DIV/0!, #NOME?, #REF!) e SEERRO |
| 05 Text | Texto e datas | juntar textos com &, ESQUERDA, DIREITA e EXT.TEXTO, datas como números, DIATRABALHO |
| 06 Criteria | Critérios | CONT.SE, SOMASE, SOMASES e CONT.SES numa tabela cruzada, critérios com > e curingas |
| 07 Lookup | Busca | PROCX, PROCV e o FALSO, #N/D sem esconder, ÍNDICE e CORRESP, a conciliação de vendas do GDD |
| 08 Arrays | Matrizes | uma fórmula que despeja vários resultados, ÚNICO, CLASSIFICAR, FILTRO e #DESPEJAR! |
| 09 Clean | Limpeza | ARRUMAR, duplicatas com a contagem que cresce, número como texto e VALOR, validação e listas suspensas |
| 10 Pivot | Tabela dinâmica | linhas, colunas, valores e filtros, agrupar datas por mês, atualizar o cache (bancada `js/jogo/dinamica.js`) |
| 11 Charts | Gráficos | escolher o gráfico pela pergunta, colunas, linhas e dispersão, eixo no zero, painel e texto alternativo (bancada `js/jogo/grafico.js`) |
| 12 Query | Consulta | importar CSV com a localidade certa, dividir e tipar colunas, mesclar e acrescentar, atualizar os passos (bancada `js/jogo/consulta.js`, no jeito do Power Query) |
| 13 Audit | Auditoria | rastrear precedentes, avaliar a fórmula passo a passo, testes de sanidade, premissas documentadas |
| 14 Automation | Automação | ler macro gravada (VBA) e Office Script, revisar fórmula sugerida por IA, quando não automatizar |

**Projeto final** (desafio do mundo 14): a planilha de orçamento e acompanhamento de vendas da feira, com diferença e % usado protegidos por SEERRO, resumo por mês com SOMASE, teste de sanidade, gráfico honesto e uma limitação da solução explicada.

A escolha dos quatro primeiros mundos está registrada na decisão 0022 do hub.

**Como é jogar:** como no Coral.py e no Silk.web, o endereço abre o jogo. Cada lição vem em tela focada, um passo por vez: cartões com a ideia, exercícios de escolha e de número e a planilha interativa. A planilha tem um motor de fórmulas próprio (`js/jogo/formulas.js`) que aceita os nomes em português e em inglês (SOMA e SUM, SE e IF) e mostra os mesmos erros do Excel. Ele também entende textos (ESQUERDA, ARRUMAR), datas como números de série (DIATRABALHO), critérios com curingas (SOMASES), buscas (PROCX, PROCV, ÍNDICE e CORRESP) e matrizes dinâmicas que despejam nas células vizinhas (ÚNICO, FILTRO, #DESPEJAR!). Ao conferir, o jogo também troca os números por baixo dos panos: assim percebe quem digitou o resultado no lugar da fórmula ou esqueceu o $ antes de copiar. Há pistas em três degraus, XP e níveis (da Semente à Lenda da floresta), sequência de dias, revisão espaçada, diagnóstico "Já sei um pouco", caderno de conceitos, conquistas, sons e certificado com código de validação.

## Para desenvolver

```
python3 -m http.server 8765
npm i --no-save playwright axe-core
node testes/conteudo.test.mjs
node testes/e2e.js http://localhost:8765/
node testes/jogo.mjs http://localhost:8765/
node testes/acessibilidade.mjs http://localhost:8765/
```

O conteúdo das lições mora em `ferramentas/gerar_conteudo.py` (mundos 01 a 04) e em `ferramentas/m05.py`, `m06.py`… (um arquivo por mundo novo, com as peças de `ferramentas/pecas.py`); depois de mudar, rode `python3 ferramentas/gerar_conteudo.py`, `python3 ferramentas/gerar_pagina.py` e `python3 ferramentas/gerar_aulas.py`. Veja [CONTRIBUTING.md](CONTRIBUTING.md) para saber onde fica cada coisa e [ACESSIBILIDADE.md](ACESSIBILIDADE.md) para a auditoria.

A referência oficial do currículo é o GDD conceitual, no hub da Code Fauna: [docs/gdd/squirrel-sheet.md](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/squirrel-sheet.md).

Excel é marca da Microsoft e Google Planilhas é marca do Google. Este é um projeto independente, sem vínculo com essas empresas.

## Licenças

- Código: [GNU AGPL-3.0](LICENSE).
- Conteúdo, textos e arte: [CC BY-NC-SA 4.0](LICENSE-CONTEUDO).
- Fontes (Fraunces, Atkinson Hyperlegible, JetBrains Mono): SIL Open Font License, em `fontes/`.
- supabase-js 2.119.2 (só para a conta opcional): MIT, em `js/vendor/`.
- Nomes e logos da Code Fauna seguem a [política de marca](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md).

Decisões da coleção: [0009 (licenças)](https://github.com/YUCAVALCANTE/code-fauna/blob/main/decisoes/0009-licencas-da-colecao.md) e [0012 (33 jogos)](https://github.com/YUCAVALCANTE/code-fauna/blob/main/decisoes/0012-colecao-planejada-com-31-jogos.md).

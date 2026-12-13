# Acessibilidade e UX do Squirrel.sheet

A meta, como nos outros jogos da Code Fauna, é **avaliar a aderência à WCAG 2.2 nível AA, sem alegar conformidade antes de uma auditoria com pessoas**. Este arquivo registra o que já foi conferido, o que foi corrigido e o que ainda falta. Ele não é uma declaração de conformidade.

## Auditoria automática de 13/12/2026

**Como foi feita:** axe-core 4 no Chromium (Playwright), com as regras WCAG 2.0, 2.1 e 2.2 A/AA e as boas práticas do axe, em três tamanhos: computador (1280 × 900), celular emulado (iPhone 13) e uma tela de 320 px de largura. Além do axe, o teste confere a rolagem horizontal (reflow) e os alvos de toque menores que 24 px. O script é `testes/acessibilidade.mjs` e roda no GitHub a cada envio e a cada pull request (check `conteudo`).

**Telas auditadas (34 em cada tamanho):** início na primeira visita e com progresso (com o mapa dos 14 mundos), ajustes, janela de entrar, lição (cartão da ideia com planilha de exemplo, escolha marcada, retorno de resposta errada e de resposta certa, número com pistas abertas, janela "Revisar conceito"), a planilha interativa (editando, com fórmula errada, com as fórmulas à mostra e com a conferência apontando faltas), a planilha de apontar a célula, a bancada de classificar, a previsão antes da bancada, fim de lição, revisão (com perguntas e vazia), caderno (com conteúdo e vazio), coleção, diagnóstico (escolha do mundo e pergunta), certificado (incompleto e completo), ementa, página de aula e página 404.

### O que foi encontrado e corrigido

| Problema | Critério | Correção |
|---|---|---|
| Canto vazio no cabeçalho da planilha (célula de cabeçalho sem texto) | 1.3.1 (boa prática) | Texto "Linha" só para leitores de tela, no jogo e na demonstração da ementa. |
| Botão de idioma ativo e destaques laranja com contraste 3,9:1 | 1.4.3 | O laranja de fundo ficou mais claro (#E8875A), chegando a 5,6:1 com o texto escuro. |
| No celular, a barra do topo passava 4 px da tela; em 320 px, 20 px | 1.4.10 | Topo mais compacto em telas estreitas; abaixo de 360 px o botão de som fica só nos Ajustes. |
| Na ementa em 320 px, o topo passava 13 px e o nome encolhido perdia contraste | 1.4.10, 1.4.3 | Marca menor, mas ainda em tamanho de texto grande. |
| Botões da 404 encostados uns nos outros ao quebrar a linha | 2.5.8 | Botões em linha flexível com espaço de 8 px. |
| "< Code Fauna" sumia no topo claro da lição | 2.4.4 (visual) | Cor própria no topo da tela focada. |

**Resultado depois das correções:** 0 problemas no axe nas 34 telas, nos três tamanhos; nenhuma tela com rolagem horizontal; nenhum alvo menor que 24 px fora de links no meio do texto (exceção da WCAG 2.5.8).

### Conferido à mão

- **Teclado na planilha:** a grade é um `role="grid"` com um único ponto de tabulação; as setas andam pelas células, Home e End vão ao começo e ao fim da linha, Enter ou F2 editam, digitar já começa a editar, Delete apaga e Esc cancela. A barra fx é um campo de texto comum, com rótulo; os botões de inserir (=, +, $, SOMA() etc.) e de copiar para baixo são botões de verdade.
- **Apontar sem mouse:** escrevendo uma fórmula, clicar numa célula insere o endereço, como no Excel; quem usa teclado digita o endereço, que é o mesmo resultado.
- **Leitor de tela:** a grade tem cabeçalhos de coluna (A, B, C) e de linha (1, 2, 3), então cada célula é lida com a sua letra e o seu número, e a barra fx diz qual célula está sendo editada; o resultado da conferência e os erros de fórmula (#DIV/0!, #NOME?, #REF!) vão para uma região viva com explicação em texto; cor nunca é o único sinal (células editáveis têm "?" e borda tracejada, as copiadas com erro têm texto).
- **Escolhas:** as setas andam entre as alternativas e as teclas 1 a 4 escolhem direto; Enter verifica os números. Todo elemento focado mostra um contorno de 3 px.
- **Movimento:** a Hazel, as folhas e as transições param com "reduzir movimento" do sistema ou com o ajuste "Animações" do jogo; os olhos dela só seguem o ponteiro com as animações ligadas.
- **Som:** ligado por padrão, com botão no topo e ajuste; nenhum conteúdo depende só do som.
- **Texto maior e mais contraste:** ajustes do jogo, testados nas telas novas.

## Revisão de UI/UX (heurísticas de Nielsen e consistência com Coral.py e Silk.web)

| Heurística | Como o jogo atende |
|---|---|
| Visibilidade do estado | Barra de progresso e "Passo k/N" no topo da lição; XP, nível e dias seguidos no topo; anel de progresso de cada mundo no mapa do armazém; a caixa de nome e a barra fx mostram sempre a célula selecionada e o que tem dentro. |
| Correspondência com o mundo real | Um armazém com estoque, preços, reajuste e orçamento; a planilha se parece com a do Excel e do Google Planilhas (caixa de nome, fx, letras e números, $). |
| Controle e liberdade | ✕ sai a qualquer momento e o progresso fica salvo; "Recomeçar" na planilha; Esc desfaz a edição; "Revisar conceito" sem sair do exercício. |
| Consistência | Mesmo formato do Coral.py e do Silk.web: raiz abre o jogo, "Começar a jornada", mapa com todos os mundos, lição focada com botão fixo embaixo, "Já sei um pouco", caderno, coleção, "< Code Fauna" no topo e privacidade e termos no rodapé. Nomes de função no idioma de quem joga (SOMA ou SUM). |
| Prevenção de erros | Lições liberadas em ordem; só as células da tarefa são editáveis; erro de sintaxe é explicado antes de gravar a célula. |
| Reconhecer em vez de lembrar | Botões com os símbolos e as funções da tarefa; "Mostrar fórmulas"; caderno de conceitos com as palavras e regras de cada lição. |
| Flexibilidade | Diagnóstico para pular mundos; digitar ou clicar para inserir endereços; separador ; ou , aceito em inglês. |
| Estética e minimalismo | Uma ideia por cartão, um exercício por tela, planilhas pequenas. |
| Recuperação de erros | A conferência diz qual célula está errada e por quê: resultado digitado em vez de fórmula, $ esquecido ao copiar, função errada; alternativa errada explica o porquê e mostra a resposta; a pergunta errada volta no fim da lição. |
| Ajuda | Pistas em três degraus (pergunta, onde olhar, exemplo resolvido). |

**Estados vazios cobertos:** caderno sem lições, revisão sem perguntas, coleção sem conquistas, certificado incompleto, erro ao carregar.

**Textos PT/EN:** toda a interface e todo o conteúdo existem nos dois idiomas; `testes/conteudo.test.mjs` confere cada planilha nos dois idiomas e o teste de ponta a ponta confere a versão em inglês do mapa.

## Auditoria completa de UI/UX (13/12/2026)

Além do WCAG, cada tela foi aberta e olhada num celular emulado (iPhone 13, 390 × 664) e num computador (1366 × 800), com a pergunta: isso parece um aplicativo, como o Coral.py e o Silk.web? Telas vistas: abertura da primeira visita, início com mapa, lição (cartão, alternativa certa e errada, número, bancadas de planilha e de classificar), fim de lição, revisão, caderno, coleção, diagnóstico, certificado (incompleto e completo) e ementa.

| O que se olhou | Situação |
|---|---|
| Ação principal à vista sem rolar | "Começar/Continuar a jornada" aparece na primeira tela do celular; na lição, o botão principal fica fixo embaixo. |
| Lição em tela cheia, quase sem rolagem | Cartões e alternativas cabem na tela; nas bancadas, a célula da tarefa fica acima do rodapé fixo. |
| Toque | Alvos de pelo menos 44 px nos botões principais e 24 px nos menores; nada depende de passar o mouse. |
| Retorno visual e sonoro | Rodapé verde ou vermelho com ícone, título e explicação; som de acerto e erro (desligável); a Hazel comemora ou se preocupa. |
| Mascote que reage | A Hazel do início acompanha o ponteiro com os olhos e fica ao lado do mundo atual; nas lições, o retrato dela é a Hazel animada, que reage a cada resposta. |
| Transições | Cartões entram com movimento curto; folhas caem na cena e no fim da lição; tudo para com "reduzir movimento". |
| Hierarquia e consistência | Uma ideia por tela, mesmo topo em todas as telas, mesma cor para a ação principal, botões secundários com contorno. |
| Estados | Botão desligado diz o que falta ("Cumpra a meta da bancada"); estados vazios com texto e caminho de volta; carregamento e erro com mensagem. |

### Corrigido nesta auditoria

| Problema | Correção |
|---|---|
| No celular, a célula da tarefa da planilha ficava escondida atrás do rodapé fixo. | Balão, bancada, grade, botões de símbolos (agora numa linha com rolagem lateral) e rodapé ficaram mais compactos no celular. |
| A Hazel não reagia nas lições: o retrato era uma imagem parada. | O retrato da Hazel nas lições virou a Hazel animada, que comemora o acerto e se preocupa com o erro. |
| Na cena do início, a cabeça da Hazel saía cortada pelo topo do quadro. | A Hazel agora fica em pé na prateleira, ao lado do mundo atual, e o tamanho acompanha o quadro. |
| A bancada de classificar ocupava duas telas no celular (quatro etiquetas em duas linhas por item). | No celular, as etiquetas viram um controle segmentado de uma linha, com foco visível no teclado. |
| "Ver pista" continuava na tela depois da resposta final, porque o estilo do botão vencia o atributo `hidden`. | Regra global `[hidden] { display: none !important; }`. |
| O certificado incompleto só tinha texto. | Barra de progresso com as lições e desafios concluídos. |

## O que ainda falta

1. **Leitor de tela de verdade:** testar a planilha com NVDA, VoiceOver e TalkBack (navegação na grade e edição na barra fx).
2. **Teste com pessoas**, incluindo quem usa só teclado, ampliação de tela ou leitor de tela.
3. **Celular real**, com teclado virtual e zoom do navegador (o teste foi emulado).
4. **Modo escuro:** o jogo usa só o tema claro.

## Como rodar

```
python3 -m http.server 8765
npm i --no-save playwright axe-core
node testes/acessibilidade.mjs http://localhost:8765/
```

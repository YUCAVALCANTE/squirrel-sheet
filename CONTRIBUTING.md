# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conteúdo, tradução, acessibilidade, ideia de lição).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`.
3. Onde fica cada coisa:
   - lições e desafios: `ferramentas/gerar_conteudo.py` (rode `python3 ferramentas/gerar_conteudo.py` para regravar `conteudo/`);
   - textos da ementa: `ferramentas/conteudo.py`, e o HTML do jogo e da ementa: `ferramentas/gerar_pagina.py` (rode `python3 ferramentas/gerar_pagina.py`);
   - páginas de aula: `python3 ferramentas/gerar_aulas.py`;
   - o jogo: `js/jogo/` e `css/jogo.css`; o motor de fórmulas fica em `js/jogo/formulas.js` e a planilha em `js/jogo/planilha.js`;
4. Sirva a pasta (`python3 -m http.server 8765`), instale `npm i --no-save playwright axe-core` e rode `node testes/conteudo.test.mjs`, `node testes/e2e.js`, `node testes/jogo.mjs` e `node testes/acessibilidade.mjs`. O check `conteudo` do CI precisa passar.

Regras de conteúdo: todo texto em português e inglês; começar fácil e subir aos poucos; três pistas por exercício (pergunta, onde olhar, exemplo resolvido); toda planilha com solução conferida pelo `testes/conteudo.test.mjs` nos dois idiomas e com variações que peguem valor digitado e $ esquecido; cor nunca como único sinal; tudo jogável só com teclado; linguagem simples, sem jargão antes da hora. O currículo segue o GDD do Squirrel.sheet no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.

# Auditoria de UI/UX do Squirrel.sheet

Feita em 13/12/2026, seguindo o passo 7 do prompt de jogo novo da Code Fauna. Complementa o teste automático de acessibilidade descrito em [ACESSIBILIDADE.md](ACESSIBILIDADE.md): aqui as telas foram olhadas uma a uma, comparando com a experiência do Coral.py e do Silk.web.

## Como foi feita

- **Tamanhos:** computador 1280 × 900 e celular 390 × 844 (com toque), além de iPhone 13 emulado para conferir a planilha.
- **Idiomas:** português e inglês.
- **Movimento:** normal e com "reduzir movimento".
- **Prints:** `node ferramentas/prints-uiux.mjs http://localhost:8765/ pasta` tira capa, mapa, lição, retorno de erro, retorno de acerto e comemoração em cada combinação e mede a rolagem de cada tela (`medidas.json`).
- **Telas vistas à mão:** abertura da primeira visita, início, mapa dos 14 mundos, lição (cartão, alternativa, número, bancadas de planilha nos modos editar e apontar, classificar), fim de lição, revisão, caderno, coleção, diagnóstico, certificado incompleto e completo, ementa, página de aula e 404.

## Resultado por tema

| Tema | Situação |
|---|---|
| 7.1 Sensação de app | Raiz abre o jogo; no celular a lição ocupa a tela inteira (`100dvh`, rodapé com `safe-area`), botão principal fixo embaixo com nomes fixos ("Entendi", "Verificar", "Continuar"); cartões e alternativas cabem sem rolar; a comemoração cabe na tela; Hazel animada reage a acerto e erro; sons desligáveis. |
| 7.2 Heurísticas de Nielsen | Progresso e "Passo k/N" no topo, XP e nível na capa, ✕ e "< Code Fauna" em toda tela, "Recomeçar" e Esc na planilha, pistas em três degraus, explicação do erro com a resposta certa. Tabela completa em ACESSIBILIDADE.md. |
| 7.3 Hierarquia | Um objetivo por tela (título → fala da Hazel → bancada → botão); corpo ≥ 16 px; contraste ≥ 4,5:1 conferido pelo axe. |
| 7.4 Consistência | Mesmas cores, raios e sombras; primário verde cheio, secundário com contorno; topo igual em todas as telas. |
| 7.5 Estados | Botão desligado diz o que falta ("Cumpra a meta da bancada"); vazios de caderno, revisão, coleção e certificado com texto e caminho; pista some depois da resposta. |
| 7.6 Toque | Botões principais com 44 px ou mais; nada depende de passar o mouse; a planilha aceita toque e teclado; o campo da barra fx fica acima do rodapé. |
| 7.7 Fluxos | Primeira visita → lição 1 → comemoração → próxima lição; voltar depois ("Continuar a jornada"); errar e pedir pista; terminar um mundo; diagnóstico; as 20 missões são jogadas de ponta a ponta por `testes/jogo.mjs`. |
| 7.8 Textos | Curtos e na voz da Hazel; botões com verbo; nos prints em inglês a 390 px nada estoura nem cria rolagem lateral. |

## Problemas encontrados

| Gravidade | Problema | Situação |
|---|---|---|
| Alta | No celular, a célula da tarefa da planilha ficava atrás do rodapé fixo. | Corrigido: balão, bancada, grade, botões de símbolos (uma linha com rolagem lateral) e rodapé mais compactos. |
| Média | A Hazel não reagia nas lições: o retrato do balão era uma imagem parada. | Corrigido: o retrato virou a Hazel animada, que comemora e se preocupa. |
| Média | Na capa, a cabeça da Hazel saía cortada pelo topo do quadro. | Corrigido: ela fica em pé na prateleira, ao lado do mundo atual, com tamanho proporcional ao quadro. |
| Média | A bancada de classificar ocupava duas telas no celular. | Corrigido: etiquetas viram um controle segmentado de uma linha, com foco visível. |
| Média | "Ver pista" continuava visível depois da resposta final (o estilo do botão vencia o `hidden`). | Corrigido: `[hidden] { display: none !important; }`. |
| Baixa | Lição e comemoração rolavam 1 px (a região de aviso para leitor de tela ficava fora da tela). | Corrigido: `margin: -1px` no `.visualmente-oculto` e `100dvh`. |
| Baixa | Na comemoração do celular, os três números quebravam em duas linhas e a cena empurrava os botões. | Corrigido: placar numa linha e cena menor no celular. |
| Baixa | "1 dias seguidos". | Corrigido: "1 dia seguido". |
| Baixa | Certificado incompleto só com texto. | Corrigido: barra de progresso. |
| Baixa | Depois de acertar uma bancada de planilha, o retorno no rodapé cobre parte da explicação da bancada, que pede rolar um pouco. | Fica para depois: a explicação completa já está no rodapé; resolver pede redesenhar o rodapé de retorno em todos os jogos. |

Sem pendência alta ou média.

## O que fica para depois

- Retorno da bancada de planilha que rola um pouco no celular (acima).
- Conferir à mão a troca de idioma no meio da lição, a falha de login e o modo sem rede.
- Teste com pessoas e em celular de verdade, com teclado virtual (o teclado foi conferido só em emulação).

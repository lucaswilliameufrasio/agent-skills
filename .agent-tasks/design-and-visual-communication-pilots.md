# Fila — design de interfaces e comunicação visual

**Status:** triagem concluída a partir das documentações públicas; pilotos
pendentes. Cada item abaixo é uma hipótese de melhoria, sem dependência nova
para as skills existentes.

## Prioridade 1 — testar em trabalho real

### Polimento de interface e microinterações

- **Onde entra:** `interface-redesign` para a revisão e sua evidência;
  `user-experience-design` para movimento que comunica mudança de estado.
- **Ideias:** Jakub’s Skills oferece técnicas de tipografia, alinhamento óptico
  e movimento. Hallmark separa falhas objetivas de padrões visuais repetitivos
  que podem ser aceitáveis no contexto. Taste Skill e UI/UX Pro Max servem
  como comparadores de decisões visuais; o acervo deste último já está
  disponível como skill no ambiente.
- **Piloto:** revisar um fluxo existente com erro, carregamento e confirmação.
  Comparar antes e depois com o mesmo conteúdo, em desktop e mobile. Confirmar
  os estados com o teclado e com movimento reduzido; medir quanto trabalho a
  revisão exigiu e quantos apontamentos foram úteis. Uma preferência de estilo
  precisa de justificativa no brief; falhas reproduzíveis como foco invisível
  ou ação encoberta precisam de correção.

### Vocabulário de interface para revisão e prompt

- **Onde entra:** `design-system-definition` para nomear tipografia, superfície,
  componentes e estados; `interface-redesign` para a revisão;
  `accessibility-gate` para os termos de acessibilidade. O rótulo de origem não
  decide o destino: coyote time vira janela de graça temporal (a ação ainda é
  aceita por alguns milissegundos depois que a oportunidade normal terminou,
  como um botão que muda de estado), com teste que aceita dentro da janela e
  rejeita depois; hitstop vira micro-pausa de confirmação; impact frame vira
  flash ou pausa de um frame; perceived latency vira feedback antes do
  resultado. Termos de jogo que descrevem mecânica
  continuam nas skills de jogo; os que descrevem interação entram na revisão.
- **Hipótese:** um vocabulário curto e acionável torna a revisão específica
  (“medida de 78 caracteres”, “numerais tabulares no preço”) em vez de “está
  genérico”. Uma lista longa não ajuda por si: cada termo precisa de um teste
  observável e de uma decisão que ele muda.
- **Piloto:** revisar a mesma tela duas vezes, com e sem o vocabulário, no
  mesmo viewport e conteúdo. Contar achados acionáveis, falsos positivos e
  tempo; exigir que cada achado aponte um teste (medir, comparar, capturar).
  Priorizar termos por alavancagem: o agente não os usa sem serem nomeados, a
  falta custa caro e ninguém os pediria espontaneamente. Para termos de outra
  área, escrever o análogo na interface e o teste correspondente antes de
  descartar. Descartar termos que só renomeiam o que as skills já cobrem ou que
  viram regra enganosa, como tratar “Miller’s law” como um número fixo de itens.
- **Saída:** se houver ganho, uma referência curta em `design-system-definition`
  com os termos, o teste de cada um e o que eles substituem; não uma lista de
  centenas de itens.

### Diagramas que respondem a perguntas de arquitetura

- **Onde entra:** `system-module-architecture` para limites e responsabilidades;
  `rfc-writing` para comunicar a decisão.
- **Ideias:** Archify para explorar dependências e fluxos de um repositório;
  Diagram Design para entregar HTML/SVG autônomo. Tratar mapa exploratório
  e diagrama estático como entregáveis com necessidades diferentes.
- **Piloto:** representar uma jornada real com fronteiras, mudanças de estado
  e um caminho de falha. Comparar uma versão versionável simples (por exemplo,
  Mermaid ou SVG) com uma navegável. Conferir as relações no código ou nos
  contratos, pedir a um leitor que identifique quem grava o estado e como o
  erro volta, e medir o esforço para atualizar o diagrama após uma mudança.
  Verificar os formatos prometidos ao destinatário, incluindo abertura offline
  se for parte da entrega.

### Rastro de interface genérica ("cara de IA")

- **Onde entra:** `interface-redesign` para a revisão e seu registro;
  `design-system-definition` para as decisões que evitam o padrão;
  `reference-driven-design`, que já nomeia a assinatura genérica (hero
  centralizado, acento em gradiente, três cartões de ícone).
- **Origem:** post público de um fundador de produto, 07/12/2026
  (https://x.com/gabrielbuzziv/status/2129925422628442139). Sete passos: design
  system antes do código, referência de telas reais (Mobbin), 3 a 10 variações
  por tela, usar o próprio produto, partir de componentes prontos e melhorá-los,
  desconfiar de "skill mágica" e reservar tempo de pensamento visual. O autor
  insiste que design exige gosto, não só receita.
- **O que investigar:** uma lista curta de **traços observáveis** — pilha de
  fontes padrão, paleta sem motivo, espaçamento uniforme em tudo, estados vazio,
  erro e carregamento genéricos, texto de catálogo em vez de texto do produto,
  contêiner de cartões repetido em todas as telas. Cada traço é uma pergunta com
  justificativa no brief, não um item de pontuação: o próprio autor alerta que a
  skill vira outro padrão quando todo mundo usa a mesma.
- **Piloto:** pegar uma tela real e gerar 3 variações com o mesmo conteúdo.
  Rodar a lista nas 3 e na versão atual; contar quantos apontamentos eram
  verdadeiros e acionáveis, quantos eram escolha legítima da marca e quanto
  trabalho a correção custou. Pedir a um segundo leitor que descreva o que
  mudou sem ver a lista mede **percepção**, não valor: ajustes em erro,
  carregamento ou adequação à marca podem passar despercebidos e ainda valer.
  Julgar esses ajustes pelo objetivo e pelo custo, separadamente. Sem testes
  com pessoas, o máximo que a lista prova é consistência, não qualidade.

## Prioridade 2 — comparar quando houver um brief adequado

### Protótipo gerado sob um sistema de design existente

- **Onde entra:** referência opcional em `design-system-definition` e
  `reference-driven-design`.
- **Ideias:** Stitch para explorar alternativas e levar regras de design ao
  protótipo; do Website Cloner, reaproveitar a inspeção de referências em
  múltiplos tamanhos e estados. Usar páginas próprias ou autorizadas para
  reconstrução; de outras referências, extrair padrões sem copiar identidade.
- **Piloto:** partir do mesmo brief, tokens e conteúdo em uma implementação
  direta e em um protótipo via Stitch. Medir tempo até uma tela utilizável,
  incluindo correções no código exportado. Comparar fidelidade aos componentes
  do projeto, hierarquia, teclado, erro e viewport estreito. Avaliar o protótipo
  como insumo de design; qualquer adoção depende do ganho no fluxo completo.

### Apresentações web portáteis

- **Onde entra:** skill própria, [`html-deck`](../skills/html-deck/SKILL.md),
  entregue nesta rodada: o piloto mostrou requisitos de distribuição que
  nenhuma skill de tela cobria.
- **Ideia:** Frontend Slides propõe apresentações que abrem direto do disco e
  prévias de direções visuais antes de montar o conteúdo completo.
- **Piloto:** usar um deck real com texto denso, gráfico e imagem. Comparar o
  HTML com o formato que o destinatário já usa. Verificar abertura offline
  por `file:`, setas e foco, legibilidade em tela pequena, movimento reduzido,
  ordem e cortes na impressão; medir o esforço para distribuir e editar.
- **Resultado do primeiro deck (08/12/2026):** seis slides, um deles com texto
  denso em duas colunas, uma tabela, um SVG de barras e uma imagem relativa,
  montados em um arquivo de 11,5 KB sem dependência externa.
  - Abriu direto do disco: **zero erros de console e zero requisições
    falhadas**; a imagem relativa carregou (768×96).
  - Teclado: setas, Home e End trocam de slide, o contador acompanha, a âncora
    muda e **o scroll não salta** (`scrollY` ficou em 0).
  - Foco: o link de pular conteúdo é o **primeiro** Tab de um carregamento
    limpo; os botões de navegação têm anel de foco de 3 px.
  - Movimento: `scroll-behavior` é `smooth` no padrão e **`auto` com
    `prefers-reduced-motion: reduce`**.
  - Tela pequena (375×667): **sem rolagem horizontal**; o slide denso cai para
    uma coluna e cabe em 569 px de altura. O corpo desse slide fica em 14 px.
  - Impressão: **6 páginas para 6 slides**, navegação oculta, quebra de página
    por slide e texto extraível do PDF.
  - O que o piloto não cobre: comparação com o formato que o destinatário usa,
    edição por outra pessoa e leitura por humanos. Uma passada não sustenta
    criar skill própria; o que se sabe é que o caminho `file:` funciona com
    imagem relativa e que a impressão precisa ser testada explicitamente. O
    corpo do slide denso mediu 14 px a 375 px de largura; se isso basta para
    leitura é hipótese a validar com pessoas, não resultado desta medição.

- **Segunda passada com as barras de jogos e sistemas (08/12/2026):** o deck foi
  refeito com as mesmas exigências da revisão de telas
  (`design-system-definition`) e de HUD/art direction dos jogos.
  - **Contraste medido nas cores renderizadas:** texto 17,17:1, apoio 7,04:1,
    acento 8,61:1, rodapé de navegação 14,59:1, botão de navegação 10,61:1.
    Todos acima de 4,5:1 e os de leitura acima de 7:1.
  - **Medida de leitura:** 73 caracteres por linha no texto corrido, dentro de
    45–75; o slide denso também ficou em 73, em duas colunas.
  - **320 px e 200% de texto:** sem rolagem horizontal e sem elemento cortado
    nos dois casos; o slide mais carregado mediu 671 px de altura a 320 px.
  - **Escala de tipos reduzida a três passos** e paleta por papel; nenhum
    valor solto fora dos tokens.
  - **Impressão:** 7 páginas para 7 slides, navegação oculta, texto extraível.
  - **Imagens com procedência:** a figura do atlas ganhou fonte, licença e
    modificação no próprio slide; o gráfico diz que os valores são medidos no
    próprio piloto. Antes disso a imagem não tinha crédito.
  - **QR:** um código para `file:///…` decodifica corretamente e continua
    inútil, porque o caminho só existe nesta máquina; um código para URL
    pública é 21 módulos e cabe em ~20 mm. Fica condicionado a existir URL
    estável, com o endereço em texto ao lado.
  - Continua sem teste de leitura humana, sem projetor real e sem comparação
    com o formato do destinatário.

- **Terceira aplicação: quatro pitches com marca real (08/12/2026).** TixNow,
  TixLnk, Gaffer FC e HitOrbit, cada um com os tokens do próprio repositório.
  - TixNow, do presskit: gradiente `#b24dff → #ff3ca4` na régua, símbolo
    oficial a 56 px com crédito do caminho. **Como texto, o gradiente fica em
    3,75:1 e 3,15:1** — abaixo de AA —, então o tipo usa `#6f1fa8`, variante
    escura do mesmo matiz, em 8,32:1.
  - TixLnk, do `design-system.css` do console: `#1456cf` (6,44:1 no branco),
    tinta `#172b3a` (14,55:1), apoio `#536878` (5,8:1).
  - Gaffer FC, da paleta usada no plano do projeto: emerald `#047857`
    (5,29:1) com sky `#38bdf8` na régua.
  - HitOrbit, do `docs/design-system.md`: tema escuro, superfície `#131316`,
    tinta `#f4f4f5`, acento único lime `#d4ff3a` (16,04:1).
  - Os quatro passaram nas mesmas checagens: sem erro de console, 73
    caracteres por linha, sem rolagem a 320 px e a 200%, e 6 páginas de PDF
    para 6 slides. A tinta do texto corrido ficou entre 14,55:1 e 17,17:1; o
    acento usado como tipo ficou entre 5,29:1 e 16,04:1.
  - O que isso ensinou para a skill: a cor de marca precisa ser checada como
    texto antes de virar tipo; régua e gráfico podem carregar o gradiente.

- **Quarta aplicação: quatro pitches reprovados no olho (08/12/2026).** Os
  decks de TixNow, TixLnk, Gaffer FC e HitOrbit passaram em contraste, medida,
  320 px e impressão, e continuaram entediantes. Diagnóstico do próprio
  artefato: **nenhuma imagem** (só o símbolo da TixNow), nenhum diagrama,
  nenhum número grande, títulos de tópico ("O que a plataforma cobre"), todo
  slide em lista ou tabela, seis quadros brancos iguais e um acento usado só
  em um rótulo de 13 px.
  - **Pesquisa aplicada:** aparência é julgada em ~50 ms e se mantém com mais
    tempo de observação (Lindgaard et al., 2006); asserção em frase + evidência
    visual supera título de tópico + bullets em compreensão e recordação
    (Garner & Alley); palavras + imagens relevantes superam palavras sozinhas
    (princípio multimídia de Mayer); atratividade eleva credibilidade
    percebida (efeito estético-usabilidade).
  - **Causa estrutural:** a lista de verificação da skill podia ser cumprida
    por um deck sem uma única imagem. Uma checagem que um texto puro passa é
    condição suficiente para feiúra.
  - **Reconstrução da TixNow** (`tixnow-story.html`): capa com a foto do
    presskit e asserção "O ingresso vende. A operação é que quebra.", diagrama
    de três sistemas desconectados, diagrama do ledger compartilhado, painel
    antes/depois, chips do que existe e slide de dois números grandes.
  - **Medições do v2:** texto da capa **15,58:1** no pior pixel atrás do título
    (fundo composto medido por amostragem), 17,17:1 no título de conteúdo,
    7,04:1 no apoio, 54 caracteres por linha na capa, sem rolagem a 320 px e a
    200%, 6 páginas de PDF, zero erro de console.
  - **O que mudou na skill:** asserção em vez de tópico, uma evidência visual
    por slide, contraste de escala, variedade de layouts, voz conversacional,
    e duas checagens novas — primeiro segundo e "nenhum slide só de bullets".

### Narrativa 3D guiada pelo scroll

- **Onde entra:** referência opcional de landing pages em
  `design-system-definition`, para briefs que peçam navegação visual pelo
  espaço ou uma sequência espacial difícil de explicar.
- **Ideia:** Scroll World usa a rolagem para posicionar uma câmera contínua.
- **Piloto:** uma única seção, com a mesma informação e chamada para ação numa
  versão estática e na animada. Validar que a pessoa entende a sequência e
  encontra a ação; testar touch, teclado e movimento reduzido, conteúdo
  disponível sem WebGL e desempenho num dispositivo móvel representativo.
  Só estender à página inteira se o movimento ajudar a entender o conteúdo
  dentro do orçamento do projeto.

### Técnicas de "software factory" (origem: post público de 07/12/2026)

- **Origem:** https://x.com/poteto/status/2130046873268334977 — a autora
  argumenta que "software factory" virou termo vazio e lista técnicas concretas:
  forma do código (tipos, estados impossíveis, refatoração, codemods por AST,
  apagar código morto), análise estática (lint, fronteiras de import,
  dependências), testes (integração e e2e acima de unit, golden, property-based,
  fuzzing, diferencial, mutação), métodos formais (TLA+, Lean/Coq, Z3), runtime
  (verificação, simulação determinística, replay, flag, canário) e o loop de
  feedback (gates de CI, builds herméticos, sandbox). Regras e skills ficam só
  para o que nenhuma ferramenta decide — e precisam de eval.
- **Por que entra na fila:** o critério é o mesmo que a família de skills já usa
  (empurrar julgamento para o determinístico), mas falta inventário: quais
  dessas técnicas já têm skill, quais são só prosa e quais não existem.
- **Lacunas prováveis a conferir:** mutação e teste diferencial, verificação de
  fronteira de import como gate, codemod por AST em vez de find-and-replace,
  simulação determinística com replay, e eval obrigatório para skill com
  julgamento.
- **Piloto:** escolher um repositório, medir quantos desses gates existem hoje,
  implementar os dois de maior retorno e registrar o que pegaram que a revisão
  humana não pegou.

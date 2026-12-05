# Fila — psicologia de produto: primeiro valor e retorno

- **Status:** entregue localmente em `user-experience-design`.
- **Objetivo:** transformar princípios de comportamento em briefings e testes
  de produto. Validar se a pessoa consegue resolver seu problema e volta
  quando precisa, sem confundir cadastro ou clique com valor entregue.

## Escopo para refinar

1. Definir quem usa, em que situação e qual resultado busca. Traduzir isso
   em uma primeira entrega observável, critérios de aceite e um recorte
   pequeno que teste a hipótese principal.
2. Medir o tempo até essa entrega e onde as pessoas abandonam a jornada.
   Remover passos dispensáveis e preservar as confirmações que evitam erros.
3. Tratar ativação e retorno como hipóteses diferentes. Comparar coortes
   com janela compatível com a frequência real de uso. Preferir eventos de
   valor concluído a clique, cadastro ou tempo bruto na tela.
4. Quando testar demanda por algo ainda indisponível, deixar isso claro
   antes da ação e oferecer uma forma voluntária de registrar interesse.
   Tratar o resultado como sinal de interesse, não como prova de compra.

## Entrega e evidência

- A [referência de primeiro valor e retorno](../skills/user-experience-design/references/first-value-and-return.md)
  é indicada na [skill de UX](../skills/user-experience-design/SKILL.md) e
  no [catálogo](../README.md). A UX já é dona da jornada e dos estados;
  `design-system-definition` trata padrões de engajamento na interface e
  `acceptance-traceability` liga requisitos a evidências. Não foi preciso
  criar uma skill de ativação separada.
- Há um caso de primeiro empréstimo com recibo e registro persistido, prazo
  até o valor e regra de parada, e um caso de empréstimo em uma nova
  oportunidade semanal com coortes maduras e regra de decisão própria.
  A referência também cobre perda de observação, abandono, deduplicação e
  teste de interesse voluntário com aviso antes da ação.

`python3 scripts/validate_repo.py` passou no worktree com base `c770764`.
Os dois casos descrevem métricas, evidências e decisões com dados fictícios;
não houve execução em um app, coleta de telemetria nem observação de coortes
reais. Essas medições exigem uma jornada e dados autorizados.

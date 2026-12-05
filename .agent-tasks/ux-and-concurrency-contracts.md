# Fila — padrões de UX e contratos de concorrência

- **Status:** entregue localmente; simulador sintético executado.
- **Objetivo:** transformar termos de design e correção em requisitos
  observáveis, escolhendo a garantia apropriada para cada problema.

## Escopo para refinar

1. **Latência percebida e UI otimista.** Distinguir primeiro feedback visível
   do término real da operação. Usar atualização otimista para ações
   reversíveis de baixo risco e verificar confirmação, rejeição, reversão e
   nova tentativa. Ações irreversíveis esperam confirmação autoritativa.
2. **Degradação graciosa e navegação.** Definir a função que permanece
   disponível na falta de rede ou dependência e indicar dados desatualizados.
   Usar revelação progressiva para detalhes secundários. Verificar se os
   rótulos oferecem pistas sobre o que vem a seguir (*information scent*),
   sem exigir que a pessoa abra várias telas para achar a ação.
3. **Concorrência.** Usar *liveness* para perguntar o que precisa avançar e
   sob quais condições; ausência de deadlock não prova que cada operação
   progride. Tratar linearizabilidade como um contrato explícito para
   operações que precisam parecer atômicas e respeitar a ordem observada em
   tempo real. Testar interleavings relevantes e não exigir essa garantia
   onde consistência eventual satisfaz o fluxo.
4. **Testes verdadeiros por vacuidade.** Quando o cenário precisa exercitar
   um evento ou elemento, exigir evidência de que ele foi alcançado antes
   de verificar a propriedade. Introduzir uma falha controlada para confirmar
   que o teste detecta a quebra.

## Entrega e evidência

- [User experience design](../skills/user-experience-design/SKILL.md) trata
  pistas de navegação e revelação progressiva. A
  [referência de desempenho percebido](../skills/user-experience-design/references/perceived-performance.md#slow-and-failed-operations)
  diferencia feedback de conclusão e cobre confirmação, reversão, nova
  tentativa e lista desatualizada em um caso sintético de UX.
- [Concurrency contracts](../skills/concurrency-contracts/SKILL.md) trata
  garantias observáveis de segurança e progresso, critérios para
  linearizabilidade ou consistência eventual e cenários controlados. A skill
  separada cobre uma lacuna: `resilient-async-workflows` trata entrega e
  recuperação de trabalho assíncrono e `runtime-configuration-and-policy`
  trata publicação de revisões e adoção.
- [Testing standard](../skills/testing-standard/SKILL.md) trata verificações
  por vacuidade: exigir evidência de alcance e verificar uma falha controlada
  que mantenha o cenário alcançável.

No worktree com base `c770764`, `python3 scripts/validate_repo.py` passou.
`python3 skills/concurrency-contracts/evals/check_claim_schedule.py` passou
nos três testes: disputa válida com leitura posterior, detecção de dupla
aceitação e rejeição da execução sem o concorrente. O exemplo de UX é um
roteiro sintético, sem app para executá-lo. O simulador não testa um backend
real nem prova progresso ou linearizabilidade para todos os interleavings.

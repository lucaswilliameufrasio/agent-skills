# Fila — hook de verificação no fechamento de tarefas

- **Status:** implementado e verificado localmente.
- **Prioridade:** alta; falhas recorrentes de encerramento.
- **Objetivo:** detectar requisitos ignorados, verificações que falharam e
  suposições sem evidência antes de apresentar uma tarefa como concluída.
- **Escopo:** qualquer harness. A lógica de auditoria deve ser reutilizável;
  a ligação com os eventos, o contexto e as ferramentas é específica de cada
  harness.

## Comportamento esperado

1. Reconstituir a solicitação vigente: entregáveis, verificações exigidas
   pelo projeto e mudanças de escopo durante a conversa. Comparar cada item
   aplicável com o que foi entregue e com a evidência produzida.
2. Apontar separadamente o que foi **omitido ou pulado**, **executado e
   falhou** e **assumido sem verificar**. Distinguir itens que o usuário
   retirou, adiou explicitamente ou que não se aplicavam. Usar evidência da
   versão atual do artefato; ausência de evidência não conta como aprovação.
3. Se ainda houver uma ação autorizada que resolva uma lacuna, devolver o
   item específico ao agente para fazê-la e verificar de novo. Se houver
   bloqueio, cancelamento ou necessidade de autorização, permitir um
   encerramento honesto com a pendência explícita. Não repetir o mesmo aviso
   indefinidamente nem disparar ações externas por conta própria.
4. Acionar a verificação no encerramento da **tarefa**, não apenas no fim
   de uma sessão inteira. Onde houver um evento anterior à resposta final,
   usar um adaptador para intervir nesse ponto. Onde só houver um evento
   posterior, registrar o resultado como auditoria; onde não houver evento,
   oferecer a mesma verificação sob demanda. Não prometer bloqueio
   automático sem suporte do harness.

## Entrega e evidência

- [Verificador e instruções portáteis](../skills/task-completion/references/closeout-hook.md):
  núcleo de auditoria por JSON com evidência ligada ao escopo e aos arquivos;
  adaptadores de linha de comando para `SessionStart` e `Stop`.
- Os testes locais cobriram omissão, falha, suposição,
  evidência desatualizada, alteração de escopo, cancelamento e retorno sem
  loop.
- Em uma sessão isolada do Claude Code 2.1.337 com provedor local simulado,
  `SessionStart` indicou o registro, o primeiro `Stop` pediu continuidade
  pela verificação omitida, e o segundo devolveu apenas o aviso.
- No Codex 0.173.0, com configuração isolada e provedor local simulado, os
  dois hooks foram aprovados pela revisão normal da interface. O primeiro
  `Stop` pediu uma continuação, e o segundo apenas avisou sobre a omissão.

O modo manual funciona com qualquer harness que possa executar a CLI. O
bloqueio automático depende do evento e da configuração de cada host.
Nenhum hook foi instalado na configuração do usuário.

## OpenCode 2.4.5: bloqueio automático não existe (08/12/2026)

- A API de plugins V2 documenta ganchos de admissão de prompt, pedido ao
  modelo, HTTP nativo, execução de ferramenta, retry e o stream de eventos.
  **Nenhum** roda no encerramento da resposta antes de ela ser entregue.
- No binário instalado (`~/.opencode/bin/opencode`, v2.4.5): o evento
  `session.idle` existe, com `sessionID`, e **não há `stop_hook_active` nem
  evento de turno**. Ou seja, não existe o contrato de `Stop` que Claude Code e
  Codex usam para pedir continuação.
- Consequência para o adaptador: `stop` não pode ser registrado como bloqueio
  no OpenCode. O que existe é rodar `audit` ao receber `session.idle` e
  apresentar o JSON como aviso depois da resposta, ou abrir um turno novo por
  prompt — continuação, não bloqueio.
- Por isso a linha da tabela em
  [`closeout-hook.md`](../skills/task-completion/references/closeout-hook.md)
  passou de "não é evento verificado de bloqueio" para a capacidade real
  medida, com a versão. Continua valendo: não prometer bloqueio automático sem
  evento anterior à resposta final.

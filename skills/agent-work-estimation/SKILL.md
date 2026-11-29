---
name: agent-work-estimation
description: Estimate coding-agent effort in verifiable rounds when asked “quanto tempo leva?”, “estima essa issue”, or to compare estimated vs actual work. Convert to minutes only from comparable measured runs.
---

# Estimate agent work

Answer in the user's language. An estimate request calls for read-only scoping unless the user also asks for implementation.

1. **Define done.** State what result will be verified. When a checkout is available, inspect the relevant entry point, an existing analogue and its verification path. Distinguish findings from assumptions. If an unknown changes the approach, give conditional estimates rather than silently picking the cheaper one.
2. **Count feedback cycles.** One round starts with a concrete question or change and ends with evidence that determines the next action. Reading several files together to locate a handler is one round; correcting a failing check and rerunning it is another. Count cycles, not commands, files or lines.
3. **Estimate a range per deliverable.** The low end follows the known path; explain what specific discovery or rework accounts for the high end. Include integration and verification once. For one agent, sum the low ends and the high ends. For requested parallel scenarios, report total effort separately from elapsed rounds: only overlap independent work within available capacity, and include handoffs.
4. **Report time only with calibration.** Use completed tasks with the same round definition, similar work, agent setup and verification cost. For each, divide active minutes by observed rounds; use the median rate and show the sample size and source. Multiply both ends by that rate and label the result approximate active time. With sparse evidence, qualify confidence; without comparable measurements, report rounds only. List CI queues, approvals and other external waits separately.
5. **Close the loop.** When actuals are available, compare them with the original range, identify what caused any miss and state which future estimates it informs. Missing measurements stay unknown. Keep the comparison in the reply unless the user requests storage.

Lead with the total range and definition of done. For small tasks, one sentence of arithmetic and the main assumption suffice. For larger tasks, show each deliverable, dependency and range so the user can check the total.

## Worked examples (illustrative, not calibration data)

- **No history:** “Adicionar `--json` preservando a saída padrão: **3–5 rodadas**. Localizar o formatador (1), implementar a saída (1–2), verificar os dois formatos pela CLI (1–2). O limite superior cobre um segundo caminho de saída. Sem histórico comparável para estimar minutos.”
- **With measured history:** Suppose two comparable completed CLI changes took 8 active minutes for 4 rounds and 15 for 5. The median of 2 and 3 is 2.5 minutes per round. A 4–6 round estimate translates to about 10–15 active minutes; approval remains a separate wait. These fictional numbers must never become defaults.
- **Retrospective:** “Previsto: 3–5 rodadas. Realizado: 6. A saída de erro usava outro formatador, descoberto na verificação pela CLI. Em mudanças de formato, verificar stdout e stderr ao levantar o escopo.” Without observed active time, this informs future scope but gives no minutes-per-round rate.

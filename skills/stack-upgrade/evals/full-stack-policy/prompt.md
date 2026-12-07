---
tags: [stack-upgrade]
max_turns: 20
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

Atualiza a stack inteira para a última estável e segura: uma API Go, um worker Rust e um web Node com pnpm. O release mais novo do pacote web ainda não passou a idade mínima, TypeScript mais novo não é aceito pelos peers, e o Postgres compartilhado já tem dados. Quero saber como separar e comprovar esses casos.

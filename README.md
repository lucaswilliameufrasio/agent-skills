# Eufrasio's Agent Skills

A curated collection of reusable agent skills maintained in public.

## Skills

Install all maintained skills globally:

```sh
npx skills add lucaswilliameufrasio/agent-skills --skill '*' --global
```

`'*'` also installs the four deprecated aliases (see
[deprecations](docs/deprecations.md)). Remove them afterwards so they do not
compete with the canonical skills or use the shared description budget:

```sh
npx skills remove quality-gate test-strategy testing-quality-gate git-workflow --global -y
```

Each row also has the command to install just that skill globally.

| Skill | Description | Install individually |
| --- | --- | --- |
| [`accessibility-gate`](skills/accessibility-gate/SKILL.md) | Audit and gate accessibility across web, mobile and desktop journeys, with automated scans, manual checks and evidence. | `npx skills add lucaswilliameufrasio/agent-skills --skill accessibility-gate --global` |
| [`agent-work-estimation`](skills/agent-work-estimation/SKILL.md) | Estimate coding-agent work in rounds and calibrate against comparable completed tasks. | `npx skills add lucaswilliameufrasio/agent-skills --skill agent-work-estimation --global` |
| [`context-checkpoint`](skills/context-checkpoint/SKILL.md) | Persist scoped plans in a user-approved active-task store; recover available context from providers such as ai-memory without treating durable wiki pages as transient checkpoints. | `npx skills add lucaswilliameufrasio/agent-skills --skill context-checkpoint --global` |
| [`task-completion`](skills/task-completion/SKILL.md) | Carry authorized work through execution, verification, and an honest complete/partial/blocked handoff with concrete next actions. | `npx skills add lucaswilliameufrasio/agent-skills --skill task-completion --global` |
| [`periodic-feedback-triage`](skills/periodic-feedback-triage/SKILL.md) | Start a single recurring triage for a shared bug and feature inbox from any harness with access to its coordinator. | `npx skills add lucaswilliameufrasio/agent-skills --skill periodic-feedback-triage --global` |
| [`quality-gate`](skills/quality-gate/SKILL.md) | **Deprecated** (removal 2027-02-16, see [deprecations](docs/deprecations.md)); use `testing-standard` and `task-completion`. | `npx skills add lucaswilliameufrasio/agent-skills --skill quality-gate --global` |
| [`test-strategy`](skills/test-strategy/SKILL.md) | **Deprecated** (removal 2027-02-16, see [deprecations](docs/deprecations.md)); use `testing-standard`. | `npx skills add lucaswilliameufrasio/agent-skills --skill test-strategy --global` |
| [`git-workflow`](skills/git-workflow/SKILL.md) | **Deprecated** (removal 2027-02-16, see [deprecations](docs/deprecations.md)); use `git-delivery`, `conventional-commits`, and `pr-merge-sequence`. | `npx skills add lucaswilliameufrasio/agent-skills --skill git-workflow --global` |
| [`pr-merge-sequence`](skills/pr-merge-sequence/SKILL.md) | Safely sequence normal GitHub PR merges while rebasing and revalidating remaining branches after each merge. | `npx skills add lucaswilliameufrasio/agent-skills --skill pr-merge-sequence --global` |
| [`single-state-enum`](skills/single-state-enum/SKILL.md) | Model mutually-exclusive UI overlays and modes with one discriminated-union state. | `npx skills add lucaswilliameufrasio/agent-skills --skill single-state-enum --global` |
| [`explicit-code-style`](skills/explicit-code-style/SKILL.md) | Prefer multiline conditionals, explicit loops, and clear absence values. | `npx skills add lucaswilliameufrasio/agent-skills --skill explicit-code-style --global` |
| [`lean-implementation`](skills/lean-implementation/SKILL.md) | In a large or unfamiliar codebase, find who already owns a rule before adding a feature or fix. | `npx skills add lucaswilliameufrasio/agent-skills --skill lean-implementation --global` |
| [`redundancy-review`](skills/redundancy-review/SKILL.md) | Review a diff for duplicated rules, repeated effects and needless layers. Cite both locations and rank by impact. | `npx skills add lucaswilliameufrasio/agent-skills --skill redundancy-review --global` |
| [`verified-simplification`](skills/verified-simplification/SKILL.md) | On explicit request, remove redundant code and replay fixed behavior checks before accepting each change. | `npx skills add lucaswilliameufrasio/agent-skills --skill verified-simplification --global` |
| [`conventional-commits`](skills/conventional-commits/SKILL.md) | Draft and review Conventional Commit messages without committing without authorization. | `npx skills add lucaswilliameufrasio/agent-skills --skill conventional-commits --global` |
| [`semantic-versioning`](skills/semantic-versioning/SKILL.md) | Choose and validate version changes against SemVer 2.0.0 and project release rules. | `npx skills add lucaswilliameufrasio/agent-skills --skill semantic-versioning --global` |
| [`http-api-conventions`](skills/http-api-conventions/SKILL.md) | Standardize JSON contracts, error bodies/statuses, pagination, and safe API boundaries. | `npx skills add lucaswilliameufrasio/agent-skills --skill http-api-conventions --global` |
| [`opencode-session-inventory`](skills/opencode-session-inventory/SKILL.md) | Inventory active OpenCode processes and sessions, then map verified relationships to Herdr workspace and tab labels. | `npx skills add lucaswilliameufrasio/agent-skills --skill opencode-session-inventory --global` |
| [`git-delivery`](skills/git-delivery/SKILL.md) | Coordinate branch, commit, PR, CI, and release handoff using each repository's rules, including review comments on the author's own pull request. | `npx skills add lucaswilliameufrasio/agent-skills --skill git-delivery --global` |
| [`persistent-worktrees`](skills/persistent-worktrees/SKILL.md) | Keep Git worktrees and agent workspaces on persistent storage; default to `~/git-worktrees`, never temporary or RAM-backed paths. | `npx skills add lucaswilliameufrasio/agent-skills --skill persistent-worktrees --global` |
| [`github-gitea-actions`](skills/github-gitea-actions/SKILL.md) | Create and audit GitHub/Gitea Actions workflows with freshly verified, current, and securely pinned action dependencies. | `npx skills add lucaswilliameufrasio/agent-skills --skill github-gitea-actions --global` |
| [`jira-issue-writing`](skills/jira-issue-writing/SKILL.md) | Create complete, privacy-safe Jira issues with duplicate checks, end-to-end scope, repository-specific technical solutions, and verifiable acceptance criteria. | `npx skills add lucaswilliameufrasio/agent-skills --skill jira-issue-writing --global` |
| [`comment-writing`](skills/comment-writing/SKILL.md) | Draft clear, human, concise comments for Jira, PRs, chat, and email without overstating verification or publishing unauthorized. | `npx skills add lucaswilliameufrasio/agent-skills --skill comment-writing --global` |
| [`followable-guides`](skills/followable-guides/SKILL.md) | Write a tutorial or passo a passo a person can follow in order, with the command, the answers, and the line that must appear before they confirm. | `npx skills add lucaswilliameufrasio/agent-skills --skill followable-guides --global` |
| [`engineering-comment-scenarios`](skills/engineering-comment-scenarios/SKILL.md) | Turn engineering analysis into short, direct comments for audit responses, bug triage, PR findings, and blockers. | `npx skills add lucaswilliameufrasio/agent-skills --skill engineering-comment-scenarios --global` |
| [`external-response-writing`](skills/external-response-writing/SKILL.md) | Turn notes or a draft into a ready reply to a partner, vendor, client, or external evaluator when contesting a conclusion, refusing a recommendation, or asking for evidence. | `npx skills add lucaswilliameufrasio/agent-skills --skill external-response-writing --global` |
| [`pr-feedback-triage`](skills/pr-feedback-triage/SKILL.md) | Decide whether review feedback should be fixed, challenged, or clarified, and draft the reply without posting or resolving the thread. | `npx skills add lucaswilliameufrasio/agent-skills --skill pr-feedback-triage --global` |
| [`document-decisions`](skills/document-decisions/SKILL.md) | Record durable decisions in the repository's existing documentation structure. | `npx skills add lucaswilliameufrasio/agent-skills --skill document-decisions --global` |
| [`testing-quality-gate`](skills/testing-quality-gate/SKILL.md) | **Deprecated** (removal 2027-02-16, see [deprecations](docs/deprecations.md)); use `testing-standard`. | `npx skills add lucaswilliameufrasio/agent-skills --skill testing-quality-gate --global` |
| [`testing-standard`](skills/testing-standard/SKILL.md) | Apply repository testing policy for unit, integration, regression, safe execution, coverage, and full quality-gate verification. | `npx skills add lucaswilliameufrasio/agent-skills --skill testing-standard --global` |
| [`cross-repo-standard-sync`](skills/cross-repo-standard-sync/SKILL.md) | Define canonical ownership and safely audit or sync shared standards while preserving repo-specific facts. | `npx skills add lucaswilliameufrasio/agent-skills --skill cross-repo-standard-sync --global` |
| [`privacy-safe-skill-extraction`](skills/privacy-safe-skill-extraction/SKILL.md) | Generalize internal workflows into reusable skills and screen all artifacts for private information before sharing. | `npx skills add lucaswilliameufrasio/agent-skills --skill privacy-safe-skill-extraction --global` |
| [`shell-docker-preflight`](skills/shell-docker-preflight/SKILL.md) | Verify the login and execution shells, detect Docker daemon mode, and prefer rootless access without silent escalation. | `npx skills add lucaswilliameufrasio/agent-skills --skill shell-docker-preflight --global` |
| [`secrets-safety`](skills/secrets-safety/SKILL.md) | Protect credentials during development, infrastructure changes, and incident response. | `npx skills add lucaswilliameufrasio/agent-skills --skill secrets-safety --global` |
| [`credential-lifecycle-and-rotation`](skills/credential-lifecycle-and-rotation/SKILL.md) | Design enrollment, secure custody, recoverable renewal, rotation, revocation, and actual consumer adoption. | `npx skills add lucaswilliameufrasio/agent-skills --skill credential-lifecycle-and-rotation --global` |
| [`runtime-configuration-and-policy`](skills/runtime-configuration-and-policy/SKILL.md) | Separate typed settings/policy authoring, versioned publication, runtime adoption, and operational activation. | `npx skills add lucaswilliameufrasio/agent-skills --skill runtime-configuration-and-policy --global` |
| [`migration-parity-audit`](skills/migration-parity-audit/SKILL.md) | Audit behavioral parity across APIs, workers, data, and clients; separate evidence-backed replacement from approved cutover. | `npx skills add lucaswilliameufrasio/agent-skills --skill migration-parity-audit --global` |
| [`legal-review-packet`](skills/legal-review-packet/SKILL.md) | Draft clauses and questions for counsel, gather every open legal item, and build one PDF to share without claiming legal approval. | `npx skills add lucaswilliameufrasio/agent-skills --skill legal-review-packet --global` |
| [`backup-restore-drills`](skills/backup-restore-drills/SKILL.md) | Prove scoped recoverability with consistent recovery sets, isolated restores, integrity checks, and bounded failure drills. | `npx skills add lucaswilliameufrasio/agent-skills --skill backup-restore-drills --global` |
| [`isolated-worker-execution`](skills/isolated-worker-execution/SKILL.md) | Build enforceable execution boundaries, bounded process trees, safe cancellation, and privacy-preserving evidence promotion. | `npx skills add lucaswilliameufrasio/agent-skills --skill isolated-worker-execution --global` |
| [`ai-jail`](skills/ai-jail/SKILL.md) | Run a coding agent under ai-jail, review grants before saving policy, and keep the jail an accident guard. | `npx skills add lucaswilliameufrasio/agent-skills --skill ai-jail --global` |
| [`system-module-architecture`](skills/system-module-architecture/SKILL.md) | Plan and build journey-first systems, backoffices, modules, screens, and integration boundaries. | `npx skills add lucaswilliameufrasio/agent-skills --skill system-module-architecture --global` |
| [`admin-area-builder`](skills/admin-area-builder/SKILL.md) | Build or review complete admin areas with secure bootstrap, MFA sign-in, per-action authorization, scopes, audit, metrics, privacy, operations, UI, and evidence. | `npx skills add lucaswilliameufrasio/agent-skills --skill admin-area-builder --global` |
| [`untangle-codebase`](skills/untangle-codebase/SKILL.md) | Refactor hidden coupling, needless dependencies, and surplus across any stack using discovered versions, preserved contracts, and verified slices. | `npx skills add lucaswilliameufrasio/agent-skills --skill untangle-codebase --global` |
| [`web-capability-architecture`](skills/web-capability-architecture/SKILL.md) | Structure web features, data sources, and validated API boundaries around domain capabilities. | `npx skills add lucaswilliameufrasio/agent-skills --skill web-capability-architecture --global` |
| [`vps-blue-green-prepare`](skills/vps-blue-green-prepare/SKILL.md) | Prepare project-specific blue-green VPS deployment scripts and runbooks without executing a deployment. | `npx skills add lucaswilliameufrasio/agent-skills --skill vps-blue-green-prepare --global` |
| [`infra-repo-releases`](skills/infra-repo-releases/SKILL.md) | Release by changing an image tag in an infrastructure repository through a pull request, with a ship command, revision checks, and the audit and alerts a direct deploy API would need. | `npx skills add lucaswilliameufrasio/agent-skills --skill infra-repo-releases --global` |
| [`vps-deploy-executor`](skills/vps-deploy-executor/SKILL.md) | Safely execute an approved VPS deployment after inspecting shared-host services and protecting unrelated applications. | `npx skills add lucaswilliameufrasio/agent-skills --skill vps-deploy-executor --global` |
| [`backpressure-and-admission-control`](skills/backpressure-and-admission-control/SKILL.md) | Bound accepted work and protect services with explicit overload, rate, concurrency, and fairness policies. | `npx skills add lucaswilliameufrasio/agent-skills --skill backpressure-and-admission-control --global` |
| [`resilient-async-workflows`](skills/resilient-async-workflows/SKILL.md) | Make asynchronous work recoverable with deadlines, bounded retries, idempotency, and durable acceptance. | `npx skills add lucaswilliameufrasio/agent-skills --skill resilient-async-workflows --global` |
| [`concurrency-contracts`](skills/concurrency-contracts/SKILL.md) | Choose caller-visible safety, ordering, and progress guarantees and test relevant interleavings. | `npx skills add lucaswilliameufrasio/agent-skills --skill concurrency-contracts --global` |
| [`graceful-shutdown-drain`](skills/graceful-shutdown-drain/SKILL.md) | Stop intake and safely drain in-flight work during shutdown within an explicit deadline. | `npx skills add lucaswilliameufrasio/agent-skills --skill graceful-shutdown-drain --global` |
| [`performance-optimization`](skills/performance-optimization/SKILL.md) | Find and remove measured bottlenecks, then verify gains and guardrails under comparable conditions. | `npx skills add lucaswilliameufrasio/agent-skills --skill performance-optimization --global` |
| [`web-performance-regression`](skills/web-performance-regression/SKILL.md) | Audit Core Web Vitals and Lighthouse, rank observed bottlenecks, verify one fix per commit, and keep automated performance checks in the app. | `npx skills add lucaswilliameufrasio/agent-skills --skill web-performance-regression --global` |
| [`performance-benchmarking-and-load-testing`](skills/performance-benchmarking-and-load-testing/SKILL.md) | Build repeatable benchmarks and load tests for performance, saturation, and capacity. | `npx skills add lucaswilliameufrasio/agent-skills --skill performance-benchmarking-and-load-testing --global` |
| [`performance-profiling-ebpf`](skills/performance-profiling-ebpf/SKILL.md) | Profile measured bottlenecks with runtime tools and optional, safely scoped eBPF/perf diagnostics. | `npx skills add lucaswilliameufrasio/agent-skills --skill performance-profiling-ebpf --global` |
| [`rust-cross-platform-builds`](skills/rust-cross-platform-builds/SKILL.md) | Accelerate and validate Rust cross-platform release builds with Zig/cargo-zigbuild and controlled benchmarks. | `npx skills add lucaswilliameufrasio/agent-skills --skill rust-cross-platform-builds --global` |
| [`design-system-definition`](skills/design-system-definition/SKILL.md) | Research external references, compare at least two directions, and define the visual system from the product and audience. Another product's palette applies only when the user says it is that brand. | `npx skills add lucaswilliameufrasio/agent-skills --skill design-system-definition --global` |
| [`html-deck`](skills/html-deck/SKILL.md) | Build and verify a portable HTML slide deck that opens from disk, keeps one deciding fact per slide, credits every image, and prints one page per slide. | `npx skills add lucaswilliameufrasio/agent-skills --skill html-deck --global` |
| [`interface-redesign`](skills/interface-redesign/SKILL.md) | Redesign every screen of a web, mobile, desktop, or TUI app against one documented system, preserving contracts and proving it with real screenshots. | `npx skills add lucaswilliameufrasio/agent-skills --skill interface-redesign --global` |
| [`reference-driven-design`](skills/reference-driven-design/SKILL.md) | Research external references for a new product, compare two directions, and transfer what helps the task. House style applies only when the user says it is an existing brand. | `npx skills add lucaswilliameufrasio/agent-skills --skill reference-driven-design --global` |
| [`user-experience-design`](skills/user-experience-design/SKILL.md) | Design first value and return journeys, clear navigation, complete screen states, responsive feedback, and recovery. | `npx skills add lucaswilliameufrasio/agent-skills --skill user-experience-design --global` |
| [`search-intent-and-comparison`](skills/search-intent-and-comparison/SKILL.md) | Map search intent to destinations and write fair, sourced product comparisons. | `npx skills add lucaswilliameufrasio/agent-skills --skill search-intent-and-comparison --global` |
| [`technical-seo`](skills/technical-seo/SKILL.md) | Audit public URL discovery, crawler access, rendering, canonical signals, and indexing. | `npx skills add lucaswilliameufrasio/agent-skills --skill technical-seo --global` |
| [`programmatic-seo-quality`](skills/programmatic-seo-quality/SKILL.md) | Review template-generated pages for distinct user value, then gate expansion on a pilot. | `npx skills add lucaswilliameufrasio/agent-skills --skill programmatic-seo-quality --global` |
| [`ai-search-visibility`](skills/ai-search-visibility/SKILL.md) | Sample AI search discovery, brand mentions, and citations with comparable runs. | `npx skills add lucaswilliameufrasio/agent-skills --skill ai-search-visibility --global` |
| [`scroll-restoration`](skills/scroll-restoration/SKILL.md) | Restore the list offset on back for Flutter, native iOS and Android, Expo, SvelteKit, Nuxt, Vue, and Laravel, and start a new link at the top. | `npx skills add lucaswilliameufrasio/agent-skills --skill scroll-restoration --global` |
| [`control-room-design`](skills/control-room-design/SKILL.md) | Opt-in dark, arcade-flavoured admin style (navy canvas, brown panels, gold actions, cyan focus, pixel eyebrows); applied only when requested by name. | `npx skills add lucaswilliameufrasio/agent-skills --skill control-room-design --global` |
| [`logo-construction`](skills/logo-construction/SKILL.md) | Construct or review a logo for the surfaces it must survive, and check geometry and whether the mark reads as trustworthy. | `npx skills add lucaswilliameufrasio/agent-skills --skill logo-construction --global` |
| [`brand-favicon`](skills/brand-favicon/SKILL.md) | Ship an optimized favicon from the approved logo, creating a mark first when missing. | `npx skills add lucaswilliameufrasio/agent-skills --skill brand-favicon --global` |
| [`open-graph-previews`](skills/open-graph-previews/SKILL.md) | Add public sharing previews and verify raw metadata, images, canonical URLs and private routes. | `npx skills add lucaswilliameufrasio/agent-skills --skill open-graph-previews --global` |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | Create a project-local, harness-native skill to drive real app workflows and preserve observable verification evidence. | `npx skills add lucaswilliameufrasio/agent-skills --skill create-verification-skill --global` |
| [`desktop-visual-qa`](skills/desktop-visual-qa/SKILL.md) | Verify native desktop UI/UX over SSH with real screenshots, interaction evidence, safe Linux sessions, and egui/Slint/GPUI guidance. | `npx skills add lucaswilliameufrasio/agent-skills --skill desktop-visual-qa --global` |
| [`linux-apple-development`](skills/linux-apple-development/SKILL.md) | Orchestrate Apple app development from CachyOS/Arch, Debian or Ubuntu with upstream xtool tooling and optional Mac build/test stages, explicit compatibility and release gates. | `npx skills add lucaswilliameufrasio/agent-skills --skill linux-apple-development --global` |
| [`acceptance-traceability`](skills/acceptance-traceability/SKILL.md) | Trace requested outcomes and scope changes to current tests/evidence without confusing implementation or green builds with acceptance. | `npx skills add lucaswilliameufrasio/agent-skills --skill acceptance-traceability --global` |
| [`proxy-metric-review`](skills/proxy-metric-review/SKILL.md) | Check whether tests, benchmarks, scores, or approvals can pass without the real goal, and replace them with harder-to-game success criteria. | `npx skills add lucaswilliameufrasio/agent-skills --skill proxy-metric-review --global` |
| [`install-task-progress`](skills/install-task-progress/SKILL.md) | Install an AGENTS.md contract for per-task progress, recovery, and verified durable documentation before exact completed-record cleanup. | `npx skills add lucaswilliameufrasio/agent-skills --skill install-task-progress --global` |
| [`agent-correction-tree`](skills/agent-correction-tree/SKILL.md) | Turn each agent mistake into the cheapest durable check (redesign, lint/type/test, hook, real-app verification) and write a rule only when nothing else can catch it. | `npx skills add lucaswilliameufrasio/agent-skills --skill agent-correction-tree --global` |
| [`pipeline-latency`](skills/pipeline-latency/SKILL.md) | Make CI/CD workflows faster without letting them lie: understand each workflow, measure waiting/setup/running at p50/p95, estimate its floor, and cut overhead one measured change at a time on any platform, runner, or stack. | `npx skills add lucaswilliameufrasio/agent-skills --skill pipeline-latency --global` |
| [`schema-migration-safety`](skills/schema-migration-safety/SKILL.md) | Generate timestamped up/down migrations with the project's CLI, keep old and new code compatible (expand/migrate/contract), assess locks, and rehearse risky changes on a restored copy. | `npx skills add lucaswilliameufrasio/agent-skills --skill schema-migration-safety --global` |
| [`flaky-test-diagnosis`](skills/flaky-test-diagnosis/SKILL.md) | Find and fix the cause of intermittent tests (order, shared state, time, async, parallel workers) instead of retries, sleeps, or skips; prove the fix with repeated runs. | `npx skills add lucaswilliameufrasio/agent-skills --skill flaky-test-diagnosis --global` |
| [`local-fast-gates`](skills/local-fast-gates/SKILL.md) | Add fast pre-commit/pre-push checks on changed files with the repository's own hook manager and CI commands; a hook enforces what instructions only ask for. | `npx skills add lucaswilliameufrasio/agent-skills --skill local-fast-gates --global` |
| [`dependency-freshness`](skills/dependency-freshness/SKILL.md) | Choose current stable versions from upstream at task time instead of model memory or stale global installs; pin per project and upgrade majors with changelogs. | `npx skills add lucaswilliameufrasio/agent-skills --skill dependency-freshness --global` |
| [`stack-upgrade`](skills/stack-upgrade/SKILL.md) | Run a partial or full stack upgrade across major lines with supply-chain checks and local, container, and runtime evidence. | `npx skills add lucaswilliameufrasio/agent-skills --skill stack-upgrade --global` |
| [`remote-host-hardening`](skills/remote-host-hardening/SKILL.md) | Harden SSH and remote management on Linux or macOS without locking the owner out, and optionally build a private status page for health, services, and logins. | `npx skills add lucaswilliameufrasio/agent-skills --skill remote-host-hardening --global` |
| [`postmortem`](skills/postmortem/SKILL.md) | Write blameless, evidence-based incident reviews and turn each contributing factor into a check with an owner and a verifiable outcome. | `npx skills add lucaswilliameufrasio/agent-skills --skill postmortem --global` |
| [`slo-and-alerting`](skills/slo-and-alerting/SKILL.md) | Define SLIs/SLOs from user journeys and replace noisy cause alerts with multi-window burn-rate pages that link runbooks. | `npx skills add lucaswilliameufrasio/agent-skills --skill slo-and-alerting --global` |
| [`incident-response`](skills/incident-response/SKILL.md) | Stabilize production during an incident: reversible mitigation before diagnosis, approval for risky actions, timeline, and regular communication. | `npx skills add lucaswilliameufrasio/agent-skills --skill incident-response --global` |
| [`technical-design-review`](skills/technical-design-review/SKILL.md) | Review designs and RFCs like a principal engineer: problem, alternatives, one-way doors, failure modes, operability, rollout, and a ranked recommendation. | `npx skills add lucaswilliameufrasio/agent-skills --skill technical-design-review --global` |
| [`observability-instrumentation`](skills/observability-instrumentation/SKILL.md) | Instrument services with logs, metrics, and traces that answer real incident questions, with bounded cardinality and no secrets. | `npx skills add lucaswilliameufrasio/agent-skills --skill observability-instrumentation --global` |
| [`progressive-delivery`](skills/progressive-delivery/SKILL.md) | Release gradually with feature flags, canaries, guardrail metrics, and tested rollback; decouple deploy from release. | `npx skills add lucaswilliameufrasio/agent-skills --skill progressive-delivery --global` |
| [`capacity-planning`](skills/capacity-planning/SKILL.md) | Forecast which resource or quota runs out first and when, from measured usage, ceilings, and demand ranges, with costed actions. | `npx skills add lucaswilliameufrasio/agent-skills --skill capacity-planning --global` |
| [`rfc-writing`](skills/rfc-writing/SKILL.md) | Write RFCs and design docs that state the problem with evidence, compare real alternatives, recommend one, and plan rollout. | `npx skills add lucaswilliameufrasio/agent-skills --skill rfc-writing --global` |
| [`tech-debt-portfolio`](skills/tech-debt-portfolio/SKILL.md) | Rank technical debt by measured interest versus effort and turn the top items into scoped, verifiable work. | `npx skills add lucaswilliameufrasio/agent-skills --skill tech-debt-portfolio --global` |
| [`build-vs-buy`](skills/build-vs-buy/SKILL.md) | Decide between building, buying, or adopting open source on fit, total cost, operational burden, lock-in, and exit. | `npx skills add lucaswilliameufrasio/agent-skills --skill build-vs-buy --global` |
| [`dependency-risk-review`](skills/dependency-risk-review/SKILL.md) | Vet a dependency before adopting it: need, identity, maintenance, security, licence, transitive weight, and exit. | `npx skills add lucaswilliameufrasio/agent-skills --skill dependency-risk-review --global` |
| [`project-capability-profile`](skills/project-capability-profile/SKILL.md) | Record a project's stack, constraints, and budget, then choose tools and skills for that project and refresh the profile from the diff. | `npx skills add lucaswilliameufrasio/agent-skills --skill project-capability-profile --global` |
| [`new-project`](skills/new-project/SKILL.md) | Start a project with its official CLI through one script for 17 stacks, verify the result, and block hand-written manifests with an optional hook. | `npx skills add lucaswilliameufrasio/agent-skills --skill new-project --global` |
| [`project-naming`](skills/project-naming/SKILL.md) | Name a software project from the user's persistent name catalog, check conflicts and registries, and update the catalog only after the choice is confirmed. | `npx skills add lucaswilliameufrasio/agent-skills --skill project-naming --global` |
| [`project-readme`](skills/project-readme/SKILL.md) | Write or restructure a README that opens with what the project is, real captures, uses, the problem it solves and the name, before setup and architecture. | `npx skills add lucaswilliameufrasio/agent-skills --skill project-readme --global` |
| [`whatsapp-template-categorization`](skills/whatsapp-template-categorization/SKILL.md) | Draft and audit WhatsApp Business templates using their real purpose, rendered variants, and current Meta category. | `npx skills add lucaswilliameufrasio/agent-skills --skill whatsapp-template-categorization --global` |

Each locally maintained skill lives in its own directory and contains a `SKILL.md` with frontmatter. The [Skills CLI](https://github.com/vercel-labs/skills) installs selected skills into the agent directories it manages.

Choose by the change you want:

- `lean-implementation`: “Add CSV export using the filters we already have.”
- `redundancy-review`: “Check this PR for repeated queries and copies of the account filter. Show me both locations.”
- `verified-simplification`: “Merge the two export paths and prove that the same rows reach each account, in the same order.”
- `untangle-codebase`: “Separate export policy from storage so either can change independently.”

Each skill works independently. Use `lean-implementation` when the rule may already
exist somewhere you have not read, `redundancy-review` on the diff and
`verified-simplification` only for a cleanup someone asked for. In a small project
the first and last cost more tokens without a clear gain; see the
[measured results](docs/workflow-skill-evaluations.md#lean-implementation-and-verified-simplification-over-23-rounds).
In a larger codebase, `lean-implementation` and `redundancy-review` cut copied rules
but did not reliably save tokens; see the
[larger codebase results](docs/workflow-skill-evaluations.md#reusing-distant-rules-in-a-larger-codebase). Installation makes them discoverable. To require a step, name it in
the task or project instructions. A review leaves the checkout and PR unchanged.

The [payout preview](skills/lean-implementation/evals/payout-preview/prompt.md)
and [stock import](skills/verified-simplification/evals/stock-import/prompt.md)
exercises include small Python projects. To evaluate a change locally, copy
only the case's `files/` contents into an empty directory. Give the agent the
prompt and that directory. Keep `check.py` outside its workspace. From each
trusted candidate directory, run `python3 -B -m unittest` and then
`python3 -I -B /absolute/path/to/the/case/check.py`. The preview check expects
the new function; the stock check also runs on the original implementation.

For a comparison, start each run from a fresh copy. Keep the model, prompt,
tools and budget fixed. Record whether the skill actually loaded, both test
results, production and test diff sizes separately, independent rule definitions,
new layers and reported token usage. Inspect the trace for discovery before
editing. A passing example alone cannot establish reuse or lower cost.

`untangle-codebase` is adapted from `caldoai/skills` under MIT, with upstream
attribution and license in its directory. It discovers each project's actual
technologies and dependency versions; it does not require a particular package,
analyzer, or companion skill. See its [evaluation scenarios](skills/untangle-codebase/evals/README.md).

`design-system-definition` and `interface-redesign` work as a pair: the first
audits, researches, and records the design direction; the second applies it to
every screen and verifies the result. `interface-redesign` routes through the
definition workflow when no approved design document exists, so install both.
It uses `create-verification-skill` for repeatable journey proof when available.
Its [evidence plan](skills/interface-redesign/references/evidence-plan.md) maps
every in-scope state to direct, shared, or automated verification.
`reference-driven-design` carries no style of its own. For a new product it
researches external references and compares directions before a palette is
chosen. Another product's system applies only when the user says this product
belongs to that existing brand. `design-system-definition` uses it for that
research.
Install `design-system-definition` alongside `reference-driven-design` or
`user-experience-design` to get the full screen-pattern and task-based review
guides. Both skills include a lightweight procedure for standalone installs.
`logo-construction` builds or reviews a logo, wordmark, app icon, or favicon, and checks the construction against the surfaces where it has to survive.
`user-experience-design` owns how the product works rather than how it looks:
one job per screen, the state matrix every screen must fill (first use, no
results, one item, many, errors, no permission, completion), feedback, and
perceived speed. It also covers
[first value and return](skills/user-experience-design/references/first-value-and-return.md)
and [recovery during slow or failed operations](skills/user-experience-design/references/perceived-performance.md#slow-and-failed-operations).
The three visual skills link to its state matrix.
See their [definition](skills/design-system-definition/evals/README.md) and
[redesign](skills/interface-redesign/evals/README.md) evaluation scenarios.

### Which design skill to use

| Situation | Start with | Then |
| --- | --- | --- |
| Screens that cram several jobs together, flows, missing empty/one/many/error states, or a slow-feeling app | `user-experience-design` | A visual skill below for the look |
| New UI or restyle, and you have screenshots, links, or a component library you like | `reference-driven-design` | It records the result as the project's design system |
| A standalone public landing page, with or without supplied references | [Landing-page workflow](skills/design-system-definition/references/landing-page.md) | Use `reference-driven-design` for the open visual decisions and review the rendered offer, proof, and action |
| New product, no references supplied, and no brand the user has named | `design-system-definition` | Research external references and compare two directions before a palette; then `interface-redesign` to apply the chosen direction |
| Approved design document exists; restyle every screen of an existing app | `interface-redesign` | `create-verification-skill` for journey proof |
| You asked for the "Control Room" look by name | `control-room-design` | Never applied otherwise |
| A logo, wordmark, or app icon | `logo-construction` | Asks what it is for and where it will be seen, then checks the construction |
| A new website or brand change | `brand-favicon` and `open-graph-previews` | Verify the tab icon and link previews in the built site |
| Native desktop app (egui, GPUI, Slint), often over SSH | `desktop-visual-qa` | Pairs with any of the above for evidence |
| Review existing web UI against accessibility and interface guidelines | `web-design-guidelines` (third party) | Fix findings within the project's design system |

An approved design system for this product wins when the user has said the work
belongs to that brand. A skill still does not invent a second palette beside it.
A neighboring product's system is not that approval. A ready-made component kit
is not a starting direction. Only one skill should own the visual direction at
a time: references or a design document, never both inventing in parallel.

For native Rust apps accessed over SSH, see the [desktop visual QA workflow](docs/desktop-visual-qa.md).
The skill guides real screenshot/interaction checks; graphical sessions, MCP tools
and image inspection must be provided and verified separately.

For Apple app development from Linux using a Mac as controller or optional native
stage, see [the Linux/Apple workflow and support boundaries](docs/linux-apple-development.md).

## Which writing skill to use

Pick the skill that matches the job. The reply follows the language of the
user or of the destination conversation.

| Situation | Skill |
| --- | --- |
| A review comment arrived and the question is whether it holds ("o reviewer tem razão?") | [`pr-feedback-triage`](skills/pr-feedback-triage/SKILL.md) |
| The analysis is done and needs to be explained on an issue or pull request ("como explico isso na issue?") | [`engineering-comment-scenarios`](skills/engineering-comment-scenarios/SKILL.md) |
| A status update, handoff, or other work comment for Jira, a pull request, chat, or email | [`comment-writing`](skills/comment-writing/SKILL.md) |
| A reply to a partner, vendor, client, or external evaluator ("recusar uma recomendação", contestar, pedir evidência) | [`external-response-writing`](skills/external-response-writing/SKILL.md) |
| Apply an accepted comment and update the author's own pull request | [`git-delivery`](skills/git-delivery/SKILL.md) |

## Which tool-selection skill to use

| Situation | Skill |
| --- | --- |
| Starting work in a repository, or "quais ferramentas esse projeto precisa" | [`project-capability-profile`](skills/project-capability-profile/SKILL.md) |
| About to add a library, action, or other dependency | [`dependency-risk-review`](skills/dependency-risk-review/SKILL.md) |
| Choosing whether to build, buy, or adopt open source | [`build-vs-buy`](skills/build-vs-buy/SKILL.md) |
| UI motion, easing, and gestures | [emilkowalski/skills](https://github.com/emilkowalski/skills), from the third-party table |
| A Remotion project | [remotion-dev/skills](https://github.com/remotion-dev/skills), from the third-party table |

`project-capability-profile` records the project's own facts and points at the
skill that does the work. It does not replace that skill, and it does not
install a tool the user has not approved.

## Operational additions

New operational skills:

| Skill | Description | Install individually |
| --- | --- | --- |
| [`vault-namespace-ownership`](skills/vault-namespace-ownership/SKILL.md) | Scope secrets by ownership and actual shared consumers, without universal shared fallback. | `npx skills add lucaswilliameufrasio/agent-skills --skill vault-namespace-ownership --global` |
| [`vault-bootstrap-configuration`](skills/vault-bootstrap-configuration/SKILL.md) | Resolve operational configuration consistently across servers, workers, and data commands, leaving only bootstrap/platform inputs in envs. | `npx skills add lucaswilliameufrasio/agent-skills --skill vault-bootstrap-configuration --global` |
| [`actions-billing-local-validation`](skills/actions-billing-local-validation/SKILL.md) | Map billing-blocked CI to complete local evidence without false success claims or implicit bypass. | `npx skills add lucaswilliameufrasio/agent-skills --skill actions-billing-local-validation --global` |
| [`insert-only-predeploy-import`](skills/insert-only-predeploy-import/SKILL.md) | Preserve existing records in repeatable imports and qualify deployment hooks safely with local services. | `npx skills add lucaswilliameufrasio/agent-skills --skill insert-only-predeploy-import --global` |

Shell/session improvements belong to `shell-docker-preflight`; per-feature
rebase and conditional release-promotion guidance belong to `pr-merge-sequence`.
There are no duplicate shell or merge-policy entry points for these additions.
`ai-jail` is the procedure for launching a coding agent with the public
ai-jail CLI. Designing a worker, runner, or plugin host stays in
`isolated-worker-execution`.
See [operational skill verification](docs/operational-skill-verification.md)
for the selection rationale, scenarios, and verification limits.

## Completion and testing policy

`task-completion` owns the portable execution and handoff workflow;
`testing-standard` is the canonical testing policy in this collection.
`concurrency-contracts` defines the guarantees a concurrent operation should
provide; `testing-standard` covers the test setup, negative controls, and gates.
When persistent context is authorized, `context-checkpoint` owns saving and
recovering the working plan at material boundaries where the user's selected
store supports active-task records. It verifies writes and does not treat memory
as fresh authorization. ai-memory-specific guidance uses documented retrieval
and observations, not durable wiki pages or mid-session handoffs for transient
plans; unsupported persistence requires a user-approved suitable backend.
No automatic compaction hook is installed or promised.
When the user deliberately chooses filesystem progress, `install-task-progress`
adds a self-contained rule to the target repository's `AGENTS.md`: one live file
per task/worktree, milestone updates and recovery, retained blocked/partial work,
and durable outcomes/decision links verified before the completed record is
removed. ai-memory can remain available for history; it is not a competing live
plan. Local-only files do not follow clones/worktrees. Installing the skill
globally does not install the rule into any repository or global instructions.
`acceptance-traceability` maps requirements to observable proof, while
`create-verification-skill` authors the project-specific journey driver. Neither
replaces test policy, execution ownership, product sign-off, or decision rationale.
See [task workflow contracts](docs/task-workflow-contracts.md) for ownership,
file lifecycle, design rationale, and evaluation limits. Example requests:
“Use acceptance-traceability to validate this delivery” and “Use
install-task-progress to install the progress rule in this repository.”
`testing-quality-gate`, `quality-gate`, and `test-strategy` are deprecated
compatibility entry points, not independent testing policies; see
[deprecations](docs/deprecations.md) for the removal timeline. `git-workflow` delegates to
`git-delivery` and `conventional-commits`; process requirements never grant
delivery permissions. If installing entry points individually, also install the
skills they reference; the installer does not resolve these dependencies.
Repository-specific commands, mandatory checks, and approved exceptions remain
owned by each target repository.

Installing a skill makes it available to the selected harness; it does not
guarantee activation or enforce a runtime stop condition. This collection does
not require a global harness configuration or plugin.

Existing installations may contain older, separately maintained copies of the
compatibility names above. Before replacing them, back them up privately and
review local rules and intended exceptions. Resolve whether unrelated failures
may be repaired and which delivery actions require authorization. Keep private
or project-specific conventions in their owner's source, not in this public
collection. A backup preserves history; it does not make a retired policy active.
Do not automatically delete other installed skills.

`git-workflow` and `test-strategy` can read an optional, user-owned
`references/local-conventions.md` in their installed directories. This is a
private migration supplement, not a second permission or testing policy. Keep
it out of public packages and preserve it when reinstalling, since an installer
may replace the whole destination directory. Repository instructions and
explicit authorization still govern.

### Evaluating completion behavior

See [`skills/task-completion/evals/README.md`](skills/task-completion/evals/README.md)
for scenario checks and tool-enabled fixtures. Give evaluated agents only the
selected prompt and fixture, not expected outputs, assertions, or grading code.
Keep baseline and with-skill workspaces separate and grade artifacts as well as
the final report. Passing a handoff scenario is not evidence of actual execution
or automatic skill activation.

### Evaluating operational workflows

See [workflow skill evaluations](docs/workflow-skill-evaluations.md) for the five
operational skills' ownership boundaries, synthetic scenarios, paired design
checks, aggregate results, and privacy/validation limits. Raw evaluation outputs
and source-memory details stay outside this public repository.

## Third-party skill recommendations

The recommendations below are upstream skills discovered in the public Skills ecosystem. These recommended skills are **not copied or republished here**; install directly from their maintainers with `npx skills`:

| Upstream | Recommended skills | Install |
| --- | --- | --- |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | `security-audit` — source-first security reviews with coverage tracking, independent finding verification, and evidence-based reporting. | `npx skills add cloudflare/security-audit-skill --skill security-audit` |
| [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | `threejs-gameplay-systems` | `npx skills add https://github.com/majidmanzarpour/threejs-game-skills --skill threejs-gameplay-systems` |
| [mattpocock/skills](https://github.com/mattpocock/skills) | `code-review`, `diagnosing-bugs`, `grill-me`, `grill-with-docs`, `improve-codebase-architecture`, `tdd` | `npx skills add mattpocock/skills --skill <name>` |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `web-design-guidelines` | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines` |
| [juliusbrussee/caveman](https://github.com/juliusbrussee/caveman) | `caveman` | `npx skills add juliusbrussee/caveman --skill caveman` |
| [dart-lang/skills](https://github.com/dart-lang/skills) | Dart language and tooling skills | `npx skills add dart-lang/skills --skill <name>` |
| [flutter/skills](https://github.com/flutter/skills) | Flutter development and testing skills | `npx skills add flutter/skills --skill <name>` |
| [flutter/agent-plugins](https://github.com/flutter/agent-plugins) | Additional Flutter workflow skills | `npx skills add flutter/agent-plugins --skill <name>` |
| [affaan-m/everything-claude-code](https://github.com/affaan-m/everything-claude-code) | `golang-patterns` | `npx skills add affaan-m/everything-claude-code --skill golang-patterns` |
| [jeffallan/claude-skills](https://github.com/jeffallan/claude-skills) | `golang-pro` | `npx skills add jeffallan/claude-skills --skill golang-pro` |
| [apollographql/skills](https://github.com/apollographql/skills) | `rust-best-practices` | `npx skills add apollographql/skills --skill rust-best-practices` |
| [wshobson/agents](https://github.com/wshobson/agents) | `rust-async-patterns` | `npx skills add wshobson/agents --skill rust-async-patterns` |
| [sveltejs/ai-tools](https://github.com/sveltejs/ai-tools) | Svelte authoring and best-practice skills | `npx skills add sveltejs/ai-tools --skill <name>` |
| [huntabyte/shadcn-svelte](https://github.com/huntabyte/shadcn-svelte) | `shadcn-svelte` | `npx skills add huntabyte/shadcn-svelte --skill shadcn-svelte` |
| [onmax/nuxt-skills](https://github.com/onmax/nuxt-skills) | Vue, Nuxt, Vite, Vitest, VueUse, TresJS, and pnpm skills | `npx skills add onmax/nuxt-skills --skill <name>` |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | PostgreSQL and SQL review/optimization skills | `npx skills add github/awesome-copilot --skill <name>` |
| [heliocosta-dev/revenue-centric-design](https://github.com/heliocosta-dev/revenue-centric-design) | `revenue-centric-design` — SaaS product design for conversion, onboarding, pricing, retention, and monetization; not for gambling, betting, or casino products. | `npx skills add heliocosta-dev/revenue-centric-design` |
| [Stripe's official skills](https://docs.stripe.com/skills) | Stripe integration guidance | `npx skills add https://docs.stripe.com` |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | UI motion and taste: `emil-design-eng`, `animate`, `review-animations`, `improve-animations`, `gestures`, `mobile-native`, `break-ui`, `learn-taste`, `pick-ui-library`. | `npx skills add emilkowalski/skills --skill <name>` |
| [remotion-dev/skills](https://github.com/remotion-dev/skills) | Remotion project skills, including `remotion-best-practices`. Use them only in a Remotion project. | `npx skills add remotion-dev/skills --skill <name>` |

Use `npx skills add <owner/repo> --list` to check the upstream repository's current skill names before installing. Third-party skills remain maintained by their authors; review their content and permissions before use.

Cloudflare's full `security-audit` workflow requires subagents and Node.js validators. Executing target-controlled code additionally requires the upstream's OS-enforced sandbox controls; without them, keep source-grounded leads as needing validation rather than running code or probing live services. Adding this recommendation does not install the skill or authorize an audit.

Only locally maintained skills reviewed for public reuse are stored in this repository, including explicitly attributed adaptations with their upstream license notices. Project-specific skills and files from private repositories are not copied here.

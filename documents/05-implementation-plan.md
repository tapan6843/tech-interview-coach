# 05 — Spec-driven implementation plan

All tasks are pending. Codex should implement one small task at a time, validate, record the check and update the checkbox. No dashboard until P0 passes. Do not use real history for test fixtures. Do not automatically commit or push. Each task has a verifiable completion condition.

## P0.1 — Workspace and skill

- [ ] T01 Verify local prerequisites (Git, JDK, agent filesystem/terminal access, isolation). Done: actual versions and capabilities recorded; blockers surfaced.
- [ ] T02 Initialize Git locally if absent. Done: repository status works, no remote/push created.
- [ ] T03 Create target directories and keep empty directories discoverable where needed. Done: layout matches architecture, temp files ignored.
- [ ] T04 Define canonical SKILL.md with practice workflow and minimal output. Done: rules R03–R08/R14 represented.
- [ ] T05 Add skill review/focus/reassessment instructions. Done: rules R09–R13 represented.
- [ ] T06 Create reasoning taxonomy reference. Done: stable IDs, observable evidence, counterevidence and exercises.
- [ ] T07 Create assessment rules reference. Done: complexity conventions, attribution, confidence, denominator and assistance rules documented.
- [ ] T08 Configure Codex invocation using supported local runtime mechanism. Done: skill can be invoked from workspace, with one canonical rule source and documented portable fallback.

## P0.2 — DSA evidence capture and execution

- [ ] T09 Create example/templates for problem and attempt metadata contracts outside real history. Done: JSON parses and required fields present.
- [ ] T10 Implement submission capture and neutral missing-field checks. Done: original logic/time/space/justification preserved before feedback.
- [ ] T11 Implement unique attempt/revision naming and immutability rules. Done: repeated attempt does not overwrite original.
- [ ] T12 Implement faithful Java translation workflow. Done: candidate code preserves deliberately incorrect logic and material assumptions are clarified.
- [ ] T13 Implement reference creation and independent verification workflow. Done: oracle provenance, status and reference source stored.
- [ ] T14 Implement categorized test generation and comparator selection. Done: tests valid under constraints, overlap allowed, alternative outputs supported.
- [ ] T15 Implement actual compilation/execution using existing terminal tools. Done: bounded isolated run records commands, environment and outputs; unavailable execution is reported.
- [ ] T16 Implement result persistence. Done: all cases, including failures/skips, and exact replay artifacts saved and versioned.
- [ ] T17 Implement separate time/space claim judging and justification. Done: correct-but-inefficient, efficient-but-wrong-claim and unknown statuses supported.
- [ ] T18 Implement observation capture and error attribution. Done: positive evidence, agent translation failures and uncertain attribution distinguished.
- [ ] T19 Implement concise response and hint/exposure capture. Done: no unsolicited solution; linked revision preserves original and assistance status.
- [ ] T20 Run DSA acceptance scenarios A01–A10. Done: results saved outside personal learning history; issues fixed or explicit blockers.

## P0.3 — LLD evidence capture

- [ ] T21 Implement LLD submission capture. Done: requirements, design, assumptions, operation complexities and rationale preserved.
- [ ] T22 Implement faithful multi-file Java design and behavioral test workflow. Done: source/harness/reference versioned; executable and qualitative results separated.
- [ ] T23 Implement LLD evaluation rules for alternative valid designs and tradeoffs. Done: no single-reference bias; unavailable dimensions marked appropriately.
- [ ] T24 Run LLD acceptance scenarios A11–A12. Done: results recorded and validated.

## P0.4 — Holistic review and coaching

- [ ] T25 Implement history discovery with record validation. Done: cross-session file-only reconstruction and incomplete records handled.
- [ ] T26 Implement deterministic metric aggregation (agent or minimal helper). Done: per-tag and per-problem rates, distinct opportunities, independent vs assisted, complexity claims, exclusions and denominators.
- [ ] T27 Implement cross-problem root-cause analysis. Done: evidence links, confidence, strengths, recurring vs isolated distinction.
- [ ] T28 Generate learning-profile.md and dated review snapshots. Done: findings reproducible from history and prior reviews.
- [ ] T29 Generate focus-plan.md. Done: at most three priorities, deliberate exercises, measurable outcomes and reassessment protocol.
- [ ] T30 Implement reassessment workflow. Done: unseen/unknown/seen and assistance recorded; no reference leakage, prior evidence retained.
- [ ] T31 Validate with synthetic history A13–A17. Done: no false weakness inflation, empty data handled, metrics reproducible.
- [ ] T32 Document usage and portability in README. Done: invoker setup, commands, practice/review examples and Git/privacy guidance.
- [ ] T33 Run full P0 acceptance suite. Done: actual execution and results recorded, blockers disclosed; user can resume with a new session and files alone.

## P1 — Optional local dashboard (deferred)

- [ ] T34 Define read-only view against progress.json and focus plan.
- [ ] T35 Generate minimal self-contained HTML report with metrics, trends, DSA/LLD filters and skill gaps; no backend or CDN.
- [ ] T36 Validate empty, sparse, assisted and mixed-round datasets; reconcile counts to source history and ensure no source mutations.

## Completion log

Add one entry per completed task: task ID, date, changed files, exact checks/commands and outcome, limitations. If a task is blocked, leave it unchecked and explain the blocker. Do not substitute assumed tests for actual execution. Use the simplest implementation satisfying the contract; request approval for scope changes.

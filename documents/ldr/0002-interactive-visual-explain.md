# LDR-0002: Interactive Visual Explain Workflow (DSA and LLD)

- **Status:** Accepted
- **Date:** 2026-12-21
- **Scope:** Read-only `Explain` workflow inside the canonical `interview-coach` skill for DSA and LLD problems

## Context

`interview-coach` supports Practice, Revision, Review, Focus, and Reassessment while keeping per-attempt feedback brief and avoiding unsolicited full solutions ([01-prd.md](../01-prd.md) R14). When a learner explicitly asks to understand a specific problem (`explain <problem>`), they need a concise, high-retention explanation of the correct approach—not a wall of prose or a static UML diagram—tailored to their saved learning signals when they have already practiced or revised the problem, and clean/general when they have not.

## Decision

1. **Keep one canonical skill (`skills/interview-coach/`).** Add `Explain` as a separate read-only request inside `skills/interview-coach/SKILL.md` backed by `skills/interview-coach/references/explain.md` and routed from `AGENTS.md`. Do not create a duplicate second skill. Invoking `Explain` does not change the active Practice/Revision submission mode or touch the three-hint budget.
2. **Enforce strictly read-only execution.** `Explain` must never write, create, or modify files in `history/`, `assistance/`, `profile/`, or `reviews/`. Because exposure is not persisted during `Explain`, the coach warns before spoiling an active reassessment and reminds learners that future attempts on an explained problem count as `seen` rather than `unseen` independent transfer.
3. **Deterministic read-only signal lookup (`explain_signals.py`).** Before explaining, inspect `history/` with `skills/interview-coach/scripts/explain_signals.py` to enforce two guardrails:
   - **Practiced / revised with signals (`mode: "targeted"`):** Extract verified learner signals across both P2+ structured attempts and legacy P0 attempts (open `coaching.gaps`, confirmed `user_logic`/`user_complexity` weaknesses, failed test tags/cases, complexity errors/omissions, `optimization_opportunity`, and resolved trajectories), strictly excluding non-learner attributions (`agent_translation`, `test_oracle`, `infrastructure`, `uncertain`) and superseded records. Focus the explanation on the top 1–3 focus priorities without over-explaining demonstrated strengths.
   - **Unpracticed (`mode: "general"`):** Follow the general explanation flow directly without fabricating history or dragging unrelated problem gaps into the walkthrough.
4. **Playable interactive visual simulation (not static UML).** Explain the **correct/optimal approach** (reusing validated `reference/vNNN/` artifacts when available) through an animated step-by-step visualization with `Play / Pause`, `Speed (0.5x / 1x / 2x)`, `Prev / Next`, clickable timeline steps, and—in Targeted mode—a `Your gap vs. Correct` highlight/toggle at the critical step:
   - **DSA pattern visuals:** Animate moving pointers & sliding windows, BFS/DFS graph or grid states synced with a live Queue/Stack strip, SVG recursion trees synced with a live Call Stack, DP table cells with subproblem dependency arrows, and HashMap/linked-bucket/heap pointer updates.
   - **LLD visuals:** Animate component interactions, request flow, state-machine transitions, and invalid-transition or concurrency guards across objects (not just static class boxes).
   - **Portable delivery:** Render interactive HTML/SVG/JS directly via host UI (e.g., Antigravity `generative_ui` artifact/embed) when supported; in terminal/Markdown-only hosts (e.g., Codex CLI), render a compact visual diagram + step trace in chat and optionally drop a disposable, zero-CDN offline HTML animation only inside gitignored `workspace/`.
5. **Strict brevity and rough-idea complexity intuition.** Avoid lengthy explanations:
   - **Why this approach fits:** 2–3 crisp bullets linking problem constraints/properties to the chosen pattern or design.
   - **Time & Space Complexity:** Brief headline bounds plus a 1–2 sentence rough mental model built from dominating blocks (e.g., *"recursion with 2 branches -> `2^n`, plus `O(n)` sorting/copying work -> overall `O(n · 2^n)`"*), with per-operation bounds for LLD and a 1-line callout if targeted signals show a TC/SC error or omission.
   - **Next-time cue:** One memorable trigger or invariant check for future interviews.
6. **Keep `schema_version: 1` contracts, metrics, hints, and dashboard unchanged.** No new metadata fields, no database, no backend service, and no external CDN dependencies.

## Alternatives Considered

- **Separate `skills/explain/` skill:** Rejected by user preference to preserve one canonical skill and avoid splitting routing across skills.
- **Auto-writing `assistance/solution.json` during `Explain`:** Rejected by user preference to keep `Explain` 100% read-only; mitigated with an explicit reassessment confirmation guard and prior-exposure reminder.
- **Static UML / text-only walkthrough:** Rejected because dynamic pointer motion, BFS queue evolution, recursion trees, and LLD state transitions are dramatically clearer as playable step-by-step visual animations.

## Consequences

- **Positive:** Learners get concise, animated, visual explanations grounded in their actual saved gaps when practiced and clean general walkthroughs when new, while keeping all historical evidence immutable and all existing scripts/dashboard untouched.
- **Tradeoffs:** Because `Explain` is strictly read-only, automatic exposure tracking does not record that an unpracticed problem was explained; learners self-report `seen` if they later practice it.

## References

- [01-prd.md](../01-prd.md)
- [02-architecture.md](../02-architecture.md)
- [03-data-contracts.md](../03-data-contracts.md)
- [04-coaching-workflows.md](../04-coaching-workflows.md)
- [05-implementation-plan.md](../05-implementation-plan.md)
- [06-acceptance-tests.md](../06-acceptance-tests.md)

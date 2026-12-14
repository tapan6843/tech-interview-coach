# 01 — Product requirements (locked P0)

Status: approved scope from the design discussion; Practice and Revision modes updated in P3. Proposed numeric review thresholds and file details are defaults, not evidence about the user's abilities.

## Objective

Improve independent technical reasoning for DSA and low-level design (LLD) interviews. Collect granular evidence of how the user thinks, discover recurring skill gaps across problems, and produce an adaptive focus plan with measurable reassessment. Code execution is a means of obtaining evidence, not the primary product.

North-star measure: independent success on unfamiliar problems without repeating previously identified reasoning mistakes. Do not equate number of problems solved, memorized answers, or raw test pass percentage with mastery.

## User experience

The user supplies a problem statement (or a sufficiently precise reference), plain-English logic or pseudocode, their own time and space complexity, and justification. For LLD the user additionally supplies requirements, object model, responsibilities, behaviors, tradeoffs, and complexity of relevant operations; irrelevant metrics may be explicitly marked not applicable with a reason. Practice allows one neutral clarification for a material ambiguity. Revision grades the available evidence directly. The agent translates the user's logic into Java, runs independent tests, evaluates it and writes evidence. No user coding is required for this workflow.

The agent reports correctness, testing, time and space analysis, constraint status and evidence-save status briefly per attempt. Practice is the default. Provide one directional hint for an unresolved learner gap in Practice, subject to a lifetime maximum of three hints per question. Give full solutions only on explicit request. Revision grades the learner's submitted approach without hints. Include both modes in overall grading. Keep independent reassessment separate and hint-free. On review, synthesize recurring patterns, supporting evidence, strengths, priorities and a practical improvement plan.

## P0 requirements

| ID | Requirement |
|---|---|
| R01 | Local Git-ready workspace is the source of truth. Plain files; portable across machines and agents. |
| R02 | Agent invoker (Codex initially) uses filesystem and terminal capabilities; Java default. No bespoke execution engine required. |
| R03 | Preserve user's original logic and complexity claims before any evaluative feedback or solution exposure. Evaluate available evidence and record omitted DSA pattern, claims and rationales as learning gaps for the next requested review. |
| R04 | Faithfully translate logic to code. No silent fixes or optimizations. Clarify material ambiguities. |
| R05 | Create independent, constraint-valid, tagged tests and validated reference implementation/design; execute actual code with bounded, isolated tooling. |
| R06 | Persist exact source, harness, tests, expected/actual outputs, passing/failing/skipped results, provenance and reference reasoning. Preserve revisions. |
| R07 | Judge logical correctness, edge cases, efficiency and constraint feasibility separately. Evaluate correctness of the user's time and space complexity and justification independently of efficiency. |
| R08 | Record positive and negative reasoning observations; distinguish user errors, agent translation errors, invalid tests, infrastructure failures and uncertain attribution. |
| R09 | Aggregate across distinct problems, including success and exposure; identify recurring root causes, confidence and evidence links. |
| R10 | Recommend no more than three current skill priorities, deliberate exercises, measurable goals and reassessment on unfamiliar problems. |
| R11 | Track independence, hints, prior exposure, self-correction and progress over time. |
| R12 | Support DSA and LLD; LLD accepts multiple valid designs, validates behaviors when executable, and labels qualitative evaluation separately. |
| R13 | Keep historical evidence immutable by default; preserve versioned corrections and review snapshots. Derived reports must be rebuildable from evidence. |
| R14 | Minimize per-question feedback; focus detailed coaching on holistic reviews and user-requested explanations. |

## Out of scope for P0

Database (including SQLite), custom backend/API, hosted infrastructure, custom LLM integration, multi-agent orchestration, complex mastery scoring, leaderboards, mandatory dashboard, full problem catalog, automatic scheduling, automatic Git commits/pushes. Optional P1: local read-only dashboard with charts, backed by derived JSON. No requirement for a frontend framework.

## Ownership

User: problem interpretation, logic, design, complexity claims/justification, revisions and independent optimization. Agent: faithful implementation, compilation, testing, reference validation, independent complexity analysis, evidence capture, longitudinal review and focus planning. Workspace: durable source of truth. Git: portability/history under user control.

## Success

P0 is complete only when real DSA and LLD sample workflows pass the acceptance scenarios in `06-acceptance-tests.md`, the agent can resume from files alone, and the user receives a holistic focus plan grounded in evidence rather than unsolicited question-by-question tutorials. Actual learner progress requires real practice, not synthetic fixtures.

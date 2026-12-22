# 04 — Coaching workflows and assessment rules

## Practice (default)

Accept a conversational problem and reasoning submission in plain English, informal language-agnostic pseudocode, or a mix of both (see [LDR-0001](ldr/0001-pseudocode-approach-support.md)). Ignore non-semantic pseudocode syntax shorthand and document harmless conventions; bundle material ambiguities into at most one neutral clarification. Score what is available and record omissions for review. Capture user's first independent reasoning and complexity; do not suggest patterns, complexity corrections, test cases or reference solutions before the submission is frozen. Implement exactly what the user described; if details could change outcomes or complexity, clarify instead of guessing. Run independent tests against valid expected behavior. Verify agent translation and oracle before attributing failure to the user. Analyze complexity separately from correctness/efficiency. Save files; confirm persistence only after writing. If tools unavailable record blocked state and tell the user.

Return a single concise verified result. In ordinary practice provide at most one automatic hint for the highest-priority remaining gap. Count requested and automatic hints together across all attempts and chats for the same question. Save the outstanding opportunities with hint three and stop prompting. Evaluate voluntary later attempts without further hints. Preserve each submission's pre-feedback independence and record subsequent exposure. The canonical skill defines the evidence and response procedure.

## Revision

On explicit selection, accept the same DSA or LLD input and grade the approach as submitted. Preserve each attempt and prior assistance. Return the verdict and [evaluation table](../skills/interview-coach/references/revision.md) in chat after every attempt. Stop at the evidence status without hints, a retry prompt or a new question. Accept the learner's next submission directly, keeping Revision active and the hint budget unchanged. A new chat defaults to Practice.

## Review

Report the combined success rate and the Practice and Revision breakdown with counts. Count learner submissions for grading and distinct eligible problems for skill recurrence. Keep Revision outside the independent baseline and reassessment evidence.

Read relevant historical records and previous reviews. Group observations across distinct problems, check contradictions against code/results, and identify root causes rather than tags or symptoms. Report strengths and limitations as well as gaps. Use the first eligible independent attempt per distinct problem for independent baseline; track later revisions separately. Avoid counting a translation retry as a new learning opportunity. Include counts and denominators for each conclusion. Compare similar difficulty, skill exposure, round, test suite and assistance; if not comparable, say so. Do not infer a habit from a single failure or unobserved behavior.

Proposed defaults: after 10–15 varied problems provide a baseline review; earlier reports are provisional. A recurring weakness generally requires evidence from at least 3 distinct eligible problems, preferably across multiple patterns. Confidence depends on evidence quality and diversity, not just count. Prioritize 1–3 gaps by severity, frequency per eligible opportunity, cross-topic transfer and persistence. Include tentative gaps separately. A failure on one boundary test suggests investigation, not a diagnosis. If evidence is insufficient, prescribe diagnostic exercises rather than strong conclusions. These thresholds are tunable, not an approved clinical/standardized scoring system.

## Focus

For each priority, explain the specific thinking habit to change, the concept to learn, deliberate exercises, targeted problems and observable success. Use practice time flexibly; user may supply time budget. Example (hypothetical): standard tests pass on most problems but initialization/termination errors occur across several unrelated problems. Confirm root cause from original logic and code. Recommend dry-running the smallest legal inputs, articulating initial state/invariant and termination conditions before implementation. Assess on 5 unfamiliar problems without hints; require correct independent boundary reasoning on 4/5 and no recurrence of the targeted initialization mistake across the passing cases. Track both behavior and result. Adjust plan to new evidence rather than mechanically advancing by calendar week.

## Reassessment

Choose genuinely unfamiliar or user-confirmed unseen problems, avoid revealing category/hints/reference, capture logic and complexity as usual. Mark uncertain exposure unknown. Evaluate targeted skills without prompting the specific thinking habit during the assessment. Contrast against baseline at similar difficulty. A default retirement rule is independent demonstration across at least 5 unseen opportunities (4/5 or better, with no repeated target error in the latest successful cases); use confidence and diversity, not a single numeric cutoff. Keep historical evidence even after a weakness improves. Repeated familiar problems are useful for practice, not independent transfer proof.

## Explain (read-only)

On an explicit request to explain a specific DSA or LLD problem (see [LDR-0002](ldr/0002-interactive-visual-explain.md) and [interactive visual explain](../skills/interview-coach/references/explain.md)), keep the active Practice/Revision mode and three-hint budget unchanged and never write to `history/`, `assistance/`, `profile/`, or `reviews/`. Inspect saved history read-only via `skills/interview-coach/scripts/explain_signals.py` before answering:

- **Practiced or revised with signals (`targeted`):** Focus the explanation on the learner's verified gaps, failed test cases, complexity errors/omissions, optimization opportunities, or resolved-mistake reinforcement, excluding non-learner error attributions (`agent_translation`, `test_oracle`, `infrastructure`, `uncertain`) and skipping over-explanation of demonstrated strengths.
- **Not yet practiced (`general`):** Follow the general explanation flow directly without fabricating prior history. Warn before revealing solutions during an active reassessment, and remind learners that viewing an explanation makes future attempts `seen` rather than unseen transfer.

Keep explanations concise and visual: (1) why the correct/optimal approach or design fits the problem in 2–3 bullets, (2) a playable interactive visual simulation of the correct approach (Play/Pause, speed, step scrubber, and a gap-vs-correct contrast when targeted—animating pointers, BFS queues, recursion trees + call stacks, DP tables, linked structures, or LLD component/state flows, with a portable Mermaid/ASCII fallback in CLI-only hosts), (3) brief rough-idea time and space complexity from the dominating building blocks, and (4) a one-line next-time cue.

## Taxonomy (initial stable skill IDs)

Shared: `problem_comprehension`, `decomposition`, `assumption_validation`, `counterexample_thinking`, `boundary_reasoning`, `state_modeling`, `invariant_reasoning`, `complexity_analysis`, `tradeoff_reasoning`, `self_correction`, `communication`, `optimization_reasoning`.

DSA: `pattern_recognition`, `pattern_applicability`, `data_structure_selection`, `pointer_index_reasoning`, `initialization`, `termination`, `recursive_decomposition`, `dp_state_transition`, `greedy_correctness`, `monotonicity`, `repeated_computation`, `nested_iteration`, `operation_counting`, `amortized_analysis`, `recurrence_analysis`, `stack_space`, `auxiliary_space`, `output_space`, `constraint_awareness`, `numerical_overflow`, `time_space_tradeoff`.

LLD: `requirement_discovery`, `domain_modeling`, `responsibility_allocation`, `abstraction`, `coupling_cohesion`, `extensibility`, `state_transition`, `concurrency_reasoning`, `failure_reasoning`, `testability`, `simplicity`, `operation_efficiency`, `resource_efficiency`.

Map test tags to candidate skills but confirm attribution from evidence. Preserve stable IDs; add new IDs with definition and migration/alias notes when required. For each ID define observable strengths, failure signals, counterevidence and suggested deliberate exercises in the implemented skill references. Do not infer time spent or mental process from code alone.

## LLD adaptations

Capture requirements, original design and rationale (prose, class/method/state-transition pseudocode sketches, or both), class/interfaces and method behaviors, operation complexity claims, assumptions about concurrency and workloads. Generate faithful code where possible. Use behavioral scenarios for normal flows, invalid transitions, concurrency when relevant, requirement changes, failure paths and extensibility. Separate executable behavior from qualitative design review. Alternative valid designs are not errors; evaluate against requirements and explicit tradeoffs. Avoid artificially demanding design patterns or O(1) for operations without such requirements. If design-only (including interface-only or representation-free pseudocode), mark execution/complexity dimensions not applicable or blocked with reasons; do not claim executed code.

## Dashboard (P1)

Local read-only visualization of progress.json and human-readable plan. Show DSA/LLD filters, period, independent/assisted distinction, first-attempt correctness, test categories with denominators, time and space claim accuracy/justification, recurring skills, trends and focus plan. Handle empty data gracefully. A generated self-contained HTML report is sufficient; no web service, analytics tracking or external CDN needed. Dashboard never mutates source evidence.

---
name: interview-coach
description: Grade DSA approaches and low-level designs in Practice (default with hints) or Revision (no hints), deliver read-only interactive visual explanations, review interview evidence, plan exercises and reassess independence.
---

# Interview coach

Work from the project root. Use [the file contracts](../../documents/03-data-contracts.md) for paths, fields, versions, and statuses. Keep personal history local. Preserve completed records, link corrections with reasons, and write derived files separately.

## Select a submission mode

Start each chat in **Practice**. Honor explicit switches such as “Revision mode”, “Mode: Revision”, “Revision DSA” or “Practice mode”. Keep the selected mode for subsequent submissions in this chat unless the learner limits it to one question or switches again. A mode switch alone needs only a brief acknowledgment. A retry like “here's my revised approach” keeps the current mode. Review, Focus, Reassessment and Explain remain separate requests.

## Grade a Practice or Revision submission

1. Use [submission capture](references/submission.md) for Type, Question, Pattern, Approach (plain English, informal pseudocode, or both—see [pseudocode rules](references/pseudocode.md)), TC and SC. Read the [question hint ledger](references/hints.md) and freeze original text and prior assistance before feedback. In Practice only, ask at most one consolidated neutral question if an ambiguity prevents faithful evaluation. In Revision, assess the submission as given and mark ambiguous dimensions inconclusive. Record missing answers for review and proceed with assessable dimensions.
2. Translate the confirmed plain-English or pseudocode logic faithfully into Java following [pseudocode rules](references/pseudocode.md). Ignore non-semantic pseudocode syntax shorthand, but preserve mistakes, implied operation costs and stated assumptions. Freeze candidate source before consulting expected outputs where feasible.
3. Follow [verification and fast revisions](references/verification.md) for validated artifact reuse. Otherwise derive constraint-valid tagged cases from the specification. Choose a comparator that accepts all valid outputs. Validate the reference independently and preserve its reasoning and provenance. Unverified expectations yield an inconclusive judgment.
4. Unless reusing an eligible verified result, compile and run with the terminal in an isolated temporary directory with bounded time, heap and output, restricted filesystem and network access. If unavailable, record blocked execution. Save the exact source, harness, fixtures, commands, environment, exit status, bounded logs, and expected and actual outcomes for every case including skips.
5. Use the [assessment rules](references/assessment-rules.md) and, for DSA, the [internal pattern guide](references/dsa-patterns.md). Check translation and oracle before attributing an error. Preserve corrections in linked records. Analyze the submitted algorithm's time, space and justification independently of behavioral correctness and constraint feasibility. Record demonstrated strengths and weaknesses with specific evidence and confidence.
6. Reopen the saved evidence. Give **one verified response** starting with mode and verdict (success, needs work or inconclusive). Include pattern verdict (DSA), approach or design, tests passed/executed plus errors and skips, TC, SC, constraints and save status. Flag missing reasoning briefly. Avoid routine progress narration and invitations to retry.
   - **Revision** must use the [Revision evaluation table](references/revision.md) after every attempt, including retries, blocked runs and incomplete saves. End immediately after the evidence status. Keep diagnoses for a requested review. Give no hints, revealing counterexamples, corrections, solutions or leading questions, even on a hint request. Never issue assistance events in this mode.
   - **Practice** follows [the hint policy and ledger](references/hints.md). Give one targeted automatic prompt for an eligible gap, labeled **Hint n/3**. After H3 close with outstanding skills and save status. Further attempts get results only. Full solutions require an explicit request.

For LLD, capture requirements, responsibilities, operation costs, workload and tradeoffs. Test specified behaviors where executable. Assess qualitative design separately and accept alternative designs satisfying the requirements.

## Review

Read the saved attempts and previous review in the requested window. Report strengths, possible root causes, confidence and contradictory evidence with links to original claims or cases. Count distinct eligible problems and opportunities. Report overall, Practice and Revision grades. Use the first eligible independent attempt for the baseline, tracking assistance, exposure, self-correction and revisions separately. With sparse evidence give a provisional review. Use the [workflow defaults](../../documents/04-coaching-workflows.md) when judging recurrence. Regenerate the profile and progress metrics from evidence and write a new dated review snapshot.

## Focus

Choose up to three priorities supported by the review. For each, specify the thinking habit, exercise, time allocation, measurable target and an unfamiliar reassessment. If evidence is sparse, choose a diagnostic exercise. Save the current plan and compare outcomes with its predecessor.

## Reassessment

Use existing familiarity evidence or a neutral familiarity question. Give no hints in reassessment. Present only the problem and its constraints. Withhold the target pattern, prior reference, hints and reminders of the habit under assessment. Capture a fresh attempt and compare independent performance with comparable baseline opportunities. Preserve earlier findings and explain whether the evidence supports continuing, adjusting or retiring each priority.

## Explain (read-only)

Follow [interactive visual explain](references/explain.md) when the learner asks to explain a specific DSA or LLD problem. Keep the active submission mode and hint budget unchanged, and never write to `history/`, `assistance/`, `profile/`, or `reviews/`. First run `python3 skills/interview-coach/scripts/explain_signals.py . "<query>"`:

- If the problem has saved Practice/Revision signals (`mode: "targeted"`), focus the interactive visual explanation on the learner's recorded gaps, optimization opportunities, or resolved-mistake invariants while ignoring non-learner error attributions and avoiding over-explanation of demonstrated strengths.
- If the problem is unpracticed (`mode: "general"`), deliver the general interactive visual explanation directly. Warn before revealing solutions during an active reassessment.

Keep the explanation concise: (1) why the correct/optimal approach fits in 2–3 bullets, (2) a playable interactive visual walkthrough of the correct approach (Play/Pause, speed, step scrubber, and a gap-vs-correct contrast when targeted, with a portable Mermaid/ASCII fallback in CLI-only hosts), (3) brief rough-idea time and space complexity from dominating blocks, and (4) a one-line next-time cue.

Use the [reasoning taxonomy](references/reasoning-taxonomy.md) when recording observations and choosing exercises.

Apply the [assessment rules](references/assessment-rules.md) when judging claims, attributing errors and calculating review denominators.

Start new records with [the problem template](assets/problem.md) and [draft metadata](assets/metadata.json). Fill identifiers, round, timestamp and available versions at capture.

For reference validation and suite construction use [verification](references/verification.md).

For design submissions follow the [LLD intake and behavioral evaluation](references/lld.md).

Begin a review with `python3 skills/interview-coach/scripts/history_records.py .`. Inspect excluded records and report their reasons. Resolve ambiguous correction chains against the original evidence before drawing conclusions.

Generate descriptive metrics with `python3 skills/interview-coach/scripts/progress.py .` into a temporary file, validate it, then atomically replace `profile/progress.json`. The overall group mixes suites; use comparable filtered records for trend claims. Inspect exclusions and correct unsupported attributions first.

Use [review and focus records](references/review.md) to publish evidence-based findings and compare reassessments.

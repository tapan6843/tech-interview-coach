---
name: interview-coach
description: Coach interview practice from the learner's DSA reasoning or low-level design, review saved evidence, plan focused exercises, and reassess independence.
---

# Interview coach

Work from the project root. Use [the file contracts](../../documents/03-data-contracts.md) for paths, fields, versions, and statuses. Keep personal history local. Preserve completed records, link corrections with reasons, and write derived files separately.

## Practice

1. Use [submission capture](references/submission.md) for Type, Question, Pattern, Approach, TC and SC. Read the [question hint ledger](references/hints.md) and freeze original text and prior assistance before feedback. Ask at most one consolidated neutral question only if an ambiguity prevents faithful evaluation. Record missing answers for review and proceed with assessable dimensions.
2. Translate the confirmed logic faithfully into Java. Preserve mistakes and stated assumptions. Freeze candidate source before consulting expected outputs where feasible.
3. Follow [verification and fast revisions](references/verification.md) for validated artifact reuse. Otherwise derive constraint-valid tagged cases from the specification. Choose a comparator that accepts all valid outputs. Validate the reference independently and preserve its reasoning and provenance. Unverified expectations yield an inconclusive judgment.
4. Unless reusing an eligible verified result, compile and run with the terminal in an isolated temporary directory with bounded time, heap and output, restricted filesystem and network access. If unavailable, record blocked execution. Save the exact source, harness, fixtures, commands, environment, exit status, bounded logs, and expected and actual outcomes for every case including skips.
5. Use the [assessment rules](references/assessment-rules.md) and, for DSA, the [internal pattern guide](references/dsa-patterns.md). Check translation and oracle before attributing an error. Preserve corrections in linked records. Analyze the submitted algorithm's time, space and justification independently of behavioral correctness and constraint feasibility. Record demonstrated strengths and weaknesses with specific evidence and confidence.
6. Reopen the saved evidence. Apply [the hint policy and ledger](references/hints.md) before returning **one verified response**. Give the pattern verdict (DSA), approach, tests passed/executed plus errors and skips, TC and SC, constraint status and save status. Flag missing reasoning briefly. Give one targeted automatic prompt for an eligible gap, labeled **Hint n/3**. No routine progress narrative, duplicate summary or invitation to retry. After H3 close with the outstanding skills and save status. Further revisions get results only. Full solutions require an explicit request outside reassessment.

For LLD, capture requirements, responsibilities, operation costs, workload and tradeoffs. Test specified behaviors where executable. Assess qualitative design separately and accept alternative designs satisfying the requirements.

## Review

Read the saved attempts and previous review in the requested window. Report strengths, possible root causes, confidence and contradictory evidence with links to original claims or cases. Count distinct eligible problems and opportunities. Use the first independent attempt for the baseline, tracking assistance, exposure, self-correction and revisions separately. With sparse evidence give a provisional review. Use the [workflow defaults](../../documents/04-coaching-workflows.md) when judging recurrence. Regenerate the profile and progress metrics from evidence and write a new dated review snapshot.

## Focus

Choose up to three priorities supported by the review. For each, specify the thinking habit, exercise, time allocation, measurable target and an unfamiliar reassessment. If evidence is sparse, choose a diagnostic exercise. Save the current plan and compare outcomes with its predecessor.

## Reassessment

Use existing familiarity evidence or a neutral familiarity question. Give no hints in reassessment. Present only the problem and its constraints. Withhold the target pattern, prior reference, hints and reminders of the habit under assessment. Capture a fresh attempt and compare independent performance with comparable baseline opportunities. Preserve earlier findings and explain whether the evidence supports continuing, adjusting or retiring each priority.

Use the [reasoning taxonomy](references/reasoning-taxonomy.md) when recording observations and choosing exercises.

Apply the [assessment rules](references/assessment-rules.md) when judging claims, attributing errors and calculating review denominators.

Start new records with [the problem template](assets/problem.md) and [draft metadata](assets/metadata.json). Fill identifiers, round, timestamp and available versions at capture.

For reference validation and suite construction use [verification](references/verification.md).

For design submissions follow the [LLD intake and behavioral evaluation](references/lld.md).

Begin a review with `python3 skills/interview-coach/scripts/history_records.py .`. Inspect excluded records and report their reasons. Resolve ambiguous correction chains against the original evidence before drawing conclusions.

Generate descriptive metrics with `python3 skills/interview-coach/scripts/progress.py .` into a temporary file, validate it, then atomically replace `profile/progress.json`. The overall group mixes suites; use comparable filtered records for trend claims. Inspect exclusions and correct unsupported attributions first.

Use [review and focus records](references/review.md) to publish evidence-based findings and compare reassessments.

# 03 — File and evidence contracts

Use UTF-8, ISO-8601 timestamps with offset, stable repo-relative paths, `schema_version: 1` for machine-readable records, and JSON null for unavailable facts. Do not invent measurements. Example IDs and records are illustrative only; never seed the real history with them. A completed attempt is immutable; corrections create a new record or version with a supersedes link and reason. Derived profiles may be regenerated. Preserve interrupted submissions and label their state. Write final JSON atomically where practical.

## Problem and reference

`problem.md`: stable problem ID, round, title, source (if permitted), full specification or sufficient user-provided description, constraints, required behavior, known input/output conventions, acceptable output equivalence, performance requirements, and any clarifications. Record versions if the problem changes materially.

`reference/vNNN/`: exact reference source, `approach.md` with correctness reasoning, assumptions, complexity and valid alternatives, `validation.json` with validation method, status, commands and limitations. Validate independently via small exhaustive/brute-force oracle, known examples, independent derivation or other defensible verification. Passing only the same tests as the candidate does not prove correctness. For multiple valid outputs use a property-based validator; for LLD use behavioral contracts and plausible alternatives rather than a single canonical design. Mark provisional or unavailable references explicitly; no definitive wrong-answer judgment when expected behavior is unverified.

## Test suite

`tests/vNNN/test-cases.json` contains `schema_version`, `suite_id`, `problem_version`, `reference_version`, `generator`, and `cases` with unique `test_id`, `tags`, `input` or fixture path, expected output or expected predicate, oracle/derivation, and optional seed/size/timeout. Preserve exact harness and fixtures. Add new suite versions instead of modifying old suites used by attempts. Include standard, boundary, adversarial, randomized and stress tests where relevant. Use only valid inputs unless invalid-input handling is part of the spec. Examples of tags: `standard`, `edge_case`, `empty`, `single_element`, `duplicates`, `min_value`, `max_value`, `overflow`, `off_by_one`, `adversarial`, `randomized`, `stress`, `state_transition`, `concurrency`, `extension`, `dependency_failure`. Tags may overlap; totals by tag are not additive.

## Attempt files

`reasoning.md`: original user text verbatim (preserving exact indentation, blank lines, code fences, operators, and inline comments for pseudocode or mixed submissions), user time and space complexity claims and justification, timestamp, relevant neutral clarifications and user responses, revision linkage. Clearly distinguish the user's words from agent notes. Capture before any feedback. Never fill missing claims on the user's behalf. Record omitted answers as not_provided. Evaluate available dimensions. Preserve an incomplete draft when essential ambiguity prevents evaluation.

`metadata.json`: `schema_version`, `attempt_id`, `problem_id`, `round`, `created_at`, `previous_attempt_id`, `status` (draft/evaluated/blocked/superseded), `agent` and `model` (unknown if unavailable), `problem_version`, `reference_version`, `test_suite_version`, `source_paths`, `exposure` (unseen/seen/unknown), `hints` (ordered events with timestamp, type and content or reference), `assistance` (none/neutral_clarification/hint/solution_exposed), `self_correction` (true/false/null with evidence), `confirmed_assumptions`, `translation_status`, and `supersedes` if applicable. Use a unique ID per attempt. Preserve subsequent revisions, even if only complexity changes. Do not count neutral clarification as a hint unless it supplies solution information.

`Solution.java` or `src/`: exact source executed, no post-hoc fixes. If a translation bug is discovered, preserve the original execution and link a corrected translation record without treating it as a user revision or extra independent problem. Distinguish candidate source from test harness and reference.

`results.json` example (illustrative, not a real run):

```json
{
  "schema_version": 1,
  "attempt_id": "dsa-example-001",
  "suite_id": "v001",
  "execution_status": "completed",
  "commands": ["javac Solution.java TestRunner.java", "java TestRunner"],
  "environment": {"java_version": "example", "timeout_ms": 5000},
  "summary": {"passed": 1, "failed": 1, "skipped": 0, "error": 0},
  "cases": [
    {"test_id":"T01","tags":["standard"],"input":[1,2],"expected":3,"actual":3,"status":"passed","duration_ms":null},
    {"test_id":"T02","tags":["edge_case","single_element"],"input":[1],"expected":1,"actual":0,"status":"failed","duration_ms":null}
  ],
  "failure_attribution": "user_logic",
  "limitations": []
}
```

Allowed run statuses: completed, compile_error, timeout, runtime_error, blocked, not_executed. Case statuses: passed, failed, skipped, error, timeout. Record all cases (not only failures), input/expected/actual or durable fixture references, comparator, errors and elapsed time/memory if measured. Capture command exit codes, bounded logs, source/harness references and versions. Distinguish candidate timeout from harness/infrastructure failure. Report finite-test evidence as such, not proof. For mixed attribution use per-case or per-observation attribution. Do not count unexecuted cases as failures or passes. Never fabricate a run.

`complexity.json` example:

```json
{
  "schema_version": 1,
  "user_assessment": {"time":"O(n)","space":"O(1)","justification":"One loop over the array."},
  "analysis_context": {"variables":{"n":"input length"},"space_convention":"auxiliary including stack; output separate","time_case":"worst"},
  "agent_assessment": {"time_worst":"Theta(n^2)","time_expected":null,"time_best":null,"auxiliary_space":"Theta(1)","recursion_stack":"Theta(1)","output_space":"Theta(1)","derivation":"Outer loop performs a triangular number of inner comparisons."},
  "reference_assessment": {"time_expected":"Theta(n)","auxiliary_space":"Theta(n)","assumptions":"Expected constant-time hash operations."},
  "judgment": {"time_accuracy":"incorrect","space_accuracy":"correct","time_justification":"incorrect","space_justification":"not_provided","constraint_feasibility":"unknown","optimization_opportunity":"yes"},
  "skill_tags":["nested_iteration","operation_counting"]
}
```

Judge tight/asymptotically appropriate bounds with stated conventions; accept equivalent notation and distinguish a loose but valid Big-O upper bound from a tight answer. Default requested time is worst-case, auxiliary space includes recursion stack; record expected/amortized where relevant and explain assumptions. Record output separately. Analyze relevant input dimensions, library costs, recursion depth, aggregate operations, allocations and early exits. Compare to an efficient validated reference without treating every tradeoff as a mistake. If user logic is incorrect, complexity of the actual algorithm may still be correct; if nonterminating, qualify or mark not assessable. Complexity accuracy statuses: correct, incorrect, partially_correct, ambiguous, not_provided, not_assessable, not_applicable. Feasibility: meets/does_not_meet/unknown/not_applicable. Optimization: yes/no/unknown/tradeoff. User claims are never overwritten. For LLD, use operation-specific entries and workload assumptions where applicable. Empirical runtime and memory are not Big-O proof.

`observations.json`: `schema_version`, `attempt_id`, `observations[]` with `observation_id`, `skill_id`, `polarity` (strength/weakness/neutral), `symptom`, `root_cause_hypothesis`, `evidence_refs` (file plus case/claim/line where practical), `attribution` (user_logic/user_complexity/agent_translation/test_oracle/infrastructure/uncertain), `confidence` (low/medium/high), `severity`, `independent`, and `notes`. Record skill opportunities demonstrated, including successful reasoning; unknown is not failure. Exclude agent/test/infrastructure errors and uncertain user attribution from confirmed weakness counts. One underlying weakness per problem/skill should not be multiplied by many failing tests. Evidence from complexity and code may support the same observation.

## P2 additions to version 1

The metadata template includes coaching for new submissions. Older attempts without it retain their existing evidence and are outside P2 coverage. A missing field in legacy data carries no omission penalty.

- mode is practice (default), revision or reassessment. Store the selected mode on each submission and retain it on corrections. previous_attempt_id tracks a retry independently of mode. verdict is success, needs_work or inconclusive. Use needs_work for a confirmed learner gap including omission. A successful approach with an omitted answer still gets credit in the relevant behavioral and complexity metrics. Reserve success for a complete, supported solution. Record clarification_rounds (0 or 1) and measured evaluation_ms excluding learner and permission waits, otherwise null.
- pattern includes verbatim wording or null, normalized ids, and separate recognition and applicability judgments. Use the complexity accuracy vocabulary. For LLD use null for pattern. Link evidence in observations.
- gaps contains all open items as objects with skill_id, detail and evidence_refs (repo-relative paths with optional anchors). Use pattern_recognition for omitted patterns and complexity_analysis for omitted applicable claims or rationales. Keep each missing judgment as not_provided in complexity.json. resolved_skills lists IDs with evidence of resolution in this attempt’s positive observations. Keep unresolved prior gaps until demonstrably resolved.
- The pre-feedback hints list records prior assistance. Append each new hint under assistance/ at the problem root using the skill helper. Each hint has a stable event_id, timestamp, attempt_id, level, target_skill, trigger and content. The third includes learning_opportunities, an immutable copy of the current gaps. Later revisions link by previous_attempt_id. A solution exposure is a separate event. Count a hint referenced by multiple attempts only once per problem.

## Derived profile and reviews

In each progress summary, `coaching.grades` contains `practice`, `revision` and `overall` rates. Count successful submissions over successes plus needs_work. Pool the two modes by attempt for overall. Count an agent correction once under the original submission mode. Exclude inconclusive and blocked attempts from the denominator. Report no rate for an empty denominator. Keep legacy ungraded submissions, unavailable coaching evidence and independent reassessments outside these rates. Revision contributes to component metrics and learning opportunities, never to first independent correctness or unseen reassessment. The assistance filter describes prior help, independently of mode.

`learning-profile.md`: as-of date, evidence window, counts and limitations, strengths, recurring weaknesses and tentative hypotheses, confidence, references to distinct attempt/problem IDs, trends vs prior review, and reassessment outcomes. Separate DSA, LLD and shared skills. Distinguish current from historical weaknesses. `reviews/` contains immutable dated snapshots.

`progress.json`: schema version, generated_at, evidence scope, total distinct problems, attempts, assessed vs excluded counts; metrics with numerator, denominator, rate (null if denominator zero), period, round and filters. Include first independent correctness, hint dependency, self-correction, time and space claim accuracy and justification, feasible/correct solution rate, per-tag execution rate and distinct problems affected, skill opportunities and recurring weakness frequency. Keep unseen vs seen/unknown, initial vs revision, and assisted vs independent separate. For category rates report micro test pass rate and per-problem macro rate with denominators; use comparable suites/time windows or explicitly qualify changes. Do not inflate learning signals by randomized test volume or repeated attempts.

`focus-plan.md`: as-of and next review target, 1–3 priorities with evidence references, root cause hypothesis/confidence, learning objective, thinking habit, concept study, deliberate exercise, suggested practice mix, time allocation, measurable success criteria, unfamiliar reassessment protocol and criteria to continue/adjust/retire. No fixed arbitrary mastery score. Keep review and plan reproducible from evidence; include prior-plan comparison where available.

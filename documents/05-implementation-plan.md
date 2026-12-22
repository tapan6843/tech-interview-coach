# 05 — Spec-driven implementation plan

Codex should implement one small task at a time, validate, record the check and update the checkbox. No dashboard until P0 passes. Do not use real history for test fixtures. Do not automatically commit or push. Each task has a verifiable completion condition.

## P0.1 — Workspace and skill

- [x] T01 Verify local prerequisites (Git, JDK, agent filesystem/terminal access, isolation). Done: actual versions and capabilities recorded; blockers surfaced.
- [x] T02 Initialize Git locally if absent. Done: repository status works, no remote/push created.
- [x] T03 Create target directories and keep empty directories discoverable where needed. Done: layout matches architecture, temp files ignored.
- [x] T04 Define canonical SKILL.md with practice workflow and minimal output. Done: rules R03–R08/R14 represented.
- [x] T05 Add skill review/focus/reassessment instructions. Done: rules R09–R13 represented.
- [x] T06 Create reasoning taxonomy reference. Done: stable IDs, observable evidence, counterevidence and exercises.
- [x] T07 Create assessment rules reference. Done: complexity conventions, attribution, confidence, denominator and assistance rules documented.
- [x] T08 Configure Codex invocation using supported local runtime mechanism. Done: skill can be invoked from workspace, with one canonical rule source and documented portable fallback.

## P0.2 — DSA evidence capture and execution

- [x] T09 Create example/templates for problem and attempt metadata contracts outside real history. Done: JSON parses and required fields present.
- [x] T10 Implement submission capture and neutral missing-field checks. Done: original logic/time/space/justification preserved before feedback.
- [x] T11 Implement unique attempt/revision naming and immutability rules. Done: repeated attempt does not overwrite original.
- [x] T12 Implement faithful Java translation workflow. Done: candidate code preserves deliberately incorrect logic and material assumptions are clarified.
- [x] T13 Implement reference creation and independent verification workflow. Done: oracle provenance, status and reference source stored.
- [x] T14 Implement categorized test generation and comparator selection. Done: tests valid under constraints, overlap allowed, alternative outputs supported.
- [x] T15 Implement actual compilation/execution using existing terminal tools. Done: bounded isolated run records commands, environment and outputs; unavailable execution is reported.
- [x] T16 Implement result persistence. Done: all cases, including failures/skips, and exact replay artifacts saved and versioned.
- [x] T17 Implement separate time/space claim judging and justification. Done: correct-but-inefficient, efficient-but-wrong-claim and unknown statuses supported.
- [x] T18 Implement observation capture and error attribution. Done: positive evidence, agent translation failures and uncertain attribution distinguished.
- [x] T19 Implement concise response and hint/exposure capture. Done: no unsolicited solution; linked revision preserves original and assistance status.
- [x] T20 Run DSA acceptance scenarios A01–A10. Done: results saved outside personal learning history; issues fixed or explicit blockers.

## P0.3 — LLD evidence capture

- [x] T21 Implement LLD submission capture. Done: requirements, design, assumptions, operation complexities and rationale preserved.
- [x] T22 Implement faithful multi-file Java design and behavioral test workflow. Done: source/harness/reference versioned; executable and qualitative results separated.
- [x] T23 Implement LLD evaluation rules for alternative valid designs and tradeoffs. Done: no single-reference bias; unavailable dimensions marked appropriately.
- [x] T24 Run LLD acceptance scenarios A11–A12. Done: results recorded and validated.

## P0.4 — Holistic review and coaching

- [x] T25 Implement history discovery with record validation. Done: cross-session file-only reconstruction and incomplete records handled.
- [x] T26 Implement deterministic metric aggregation (agent or minimal helper). Done: per-tag and per-problem rates, distinct opportunities, independent vs assisted, complexity claims, exclusions and denominators.
- [x] T27 Implement cross-problem root-cause analysis. Done: evidence links, confidence, strengths, recurring vs isolated distinction.
- [x] T28 Generate learning-profile.md and dated review snapshots. Done: findings reproducible from history and prior reviews.
- [x] T29 Generate focus-plan.md. Done: at most three priorities, deliberate exercises, measurable outcomes and reassessment protocol.
- [x] T30 Implement reassessment workflow. Done: unseen/unknown/seen and assistance recorded; no reference leakage, prior evidence retained.
- [x] T31 Validate with synthetic history A13–A17. Done: no false weakness inflation, empty data handled, metrics reproducible.
- [x] T32 Document usage and portability in README. Done: invoker setup, commands, practice/review examples and Git/privacy guidance.
- [x] T33 Run full P0 acceptance suite. Done: actual execution and results recorded, blockers disclosed; user can resume with a new session and files alone.

## P1 — Optional local dashboard

- [x] T34 Define read-only view against progress.json and focus plan.
- [x] T35 Generate minimal self-contained HTML report with metrics, trends, DSA/LLD filters and skill gaps; no backend or CDN.
- [x] T36 Validate empty, sparse, assisted and mixed-round datasets; reconcile counts to source history and ensure no source mutations.

## P2 — Faster practice with bounded coaching

- [x] T37 Update practice requirements, coaching rules and acceptance criteria.
- [x] T38 Create an internal DSA pattern guide.
- [x] T39 Support six-field intake and record omissions.
- [x] T40 Assess pattern recognition and applicability.
- [x] T41 Define progressive hints and eligibility.
- [x] T42 Enforce three hints per question across chats.
- [x] T43 Capture outstanding opportunities and later resolutions.
- [x] T44 Standardize concise verified responses.
- [x] T45 Validate extended evidence with legacy compatibility.
- [x] T46 Verify safe reuse of unchanged execution artifacts.
- [x] T47 Aggregate gaps and hint outcomes for requested reviews.
- [x] T48 Extend the offline dashboard and synthetic demo.
- [x] T49 Verify regression, safety, performance and history integrity.

## P3 — Practice and Revision modes

- [x] T50 Define mode selection, hint-free grading and evidence capture.
- [x] T51 Validate Revision attempts and combine grades while preserving the independent baseline.
- [x] T52 Show grades by mode in the dashboard and verify the workflow on synthetic evidence.
- [x] T53 Require an evidence-based evaluation table after each Revision submission.
- [x] T54 Verify Revision tables, unsuccessful retries and moving to a new question.

## P4 — Pseudocode approach support

- [x] T55 Define language-agnostic pseudocode interpretation, syntax tolerance, faithful translation, LLD sketch and Revision table rules in the canonical skill and references (per `documents/ldr/0001-pseudocode-approach-support.md`).
- [x] T56 Update `README.md`, data contracts, coaching workflows and P4 acceptance criteria (`A28–A30`) while keeping `schema_version: 1` and the dashboard unchanged.
- [x] T57 Add synthetic pseudocode verification checks (`verification/check_pseudocode.py`) exercising `A28–A30`, real sandboxed Java compilation/execution and link integrity.
- [x] T58 Run the full verification suite (`check_pseudocode.py`, `check_p0.py`, `check_p2.py`, `dashboard/check.py`, `git diff --check`) and verify zero mutation of personal `history/`.

## P5 — Interactive visual Explain workflow

- [x] T59 Record `documents/ldr/0002-interactive-visual-explain.md` and update `AGENTS.md`, `documents/04-coaching-workflows.md`, `documents/06-acceptance-tests.md`, and `README.md` while keeping `schema_version: 1`, `hints.py`, `progress.py`, and the dashboard unchanged.
- [x] T60 Implement strictly read-only signal inspector `skills/interview-coach/scripts/explain_signals.py` supporting DSA & LLD, P2+ and legacy P0 history, non-learner attribution filtering, ambiguity handling, and ranked focus priorities.
- [x] T61 Author `skills/interview-coach/references/explain.md` (with playable animation controls, per-pattern visual simulation templates, targeted vs. general guardrails, and brief rough-idea TC/SC rules) and integrate the **Explain** workflow into `skills/interview-coach/SKILL.md`.
- [x] T62 Add `verification/check_explain.py` exercising `A31–A34` in disposable synthetic histories plus read-only smoke verification on existing `history/`.
- [x] T63 Run the full verification suite (`check_explain.py`, `check_pseudocode.py`, `check_p0.py`, `check_p2.py`, `dashboard/check.py`, `git diff --check`) and verify zero SHA-256 mutation of personal `history/` and `profile/`.

## Completion log

Add one entry per completed task: task ID, date, changed files, exact checks/commands and outcome, limitations. If a task is blocked, leave it unchecked and explain the blocker. Do not substitute assumed tests for actual execution. Use the simplest implementation satisfying the contract; request approval for scope changes.

### T01 — Local prerequisite verification, 2026-12-12

Changed file: `documents/05-implementation-plan.md`. Checks ran in the agent's default terminal sandbox.

- `uname -sm` returned `Darwin arm64`. `git --version` returned `2.54.0 (Apple Git-157)`, `git rev-parse --is-inside-work-tree` returned `true`, and `git status --short` showed a clean tree before this edit.
- `java -version`, `javac -version` and `/usr/libexec/java_home -V` identified Amazon Corretto 21.0.13.1 and the matching compiler. In a fresh `mktemp -d` directory, the following source and commands exercised compilation, execution and timeout enforcement. Compilation succeeded, the first run printed `T01 OK` and exited 0, and the delayed run exited 124. The temporary files and directory were removed.

```sh
printf '%s\n' 'class Probe { public static void main(String[] args) throws Exception { if (args.length > 0) Thread.sleep(10000); System.out.println("T01 OK"); } }' > Probe.java
timeout 15 javac -J-Xmx128m Probe.java
timeout 5 java -Xmx32m -cp . Probe
timeout 1 java -Xmx32m -cp . Probe delay
```

- A Python `NamedTemporaryFile(dir=path, prefix='.t01-')` probe created, wrote and read back `b'T01'`, then cleaned up in `Path.cwd()`. The same create operation in `Path.home()` returned `Operation not permitted`. A separate macOS `sandbox_check` query for `file-write-data` returned 1 for both paths, so the filesystem finding uses the actual I/O results.
- Python's `socket.socket().bind(('127.0.0.1', 0))` returned `Operation not permitted`. This verifies a local bind restriction only. `sandbox-exec -p '(version 1)(allow default)(deny network*)' /usr/bin/true` exited 71 because the session denied applying a nested sandbox.
- **T15 limitation.** The agent can write inside the repository, so a temporary working directory alone does not protect saved evidence from candidate code. Candidate-specific filesystem confinement, outbound network denial and output bounds still need verification before running submissions. The smoke test used trusted source, a wall-clock timeout and a JVM heap cap.

### T02 — Existing Git repository verified, 2026-12-12

- `git rev-parse --show-toplevel` resolved to the project root and `git rev-parse --is-inside-work-tree` returned `true`. The existing repository satisfied T02 without initialization.
- `git status --short --branch` showed `main` tracking `origin/main`. The only working-tree change was the prior T01 edit to `documents/05-implementation-plan.md`, also the only file edited for T02.
- `git remote` listed the existing remotes `old-origin` and `origin`. Verification used local Git metadata only. No remote was created and no push was performed.

### T03 — 2026-12-12

Created the P0 directories with `mkdir -p history/{dsa,lld} profile reviews skills/interview-coach/references workspace`. Added `.gitkeep` files in the two history roots, profile and reviews. `git ls-files --others --exclude-standard history profile reviews` listed all four markers. `git check-ignore workspace/probe.class workspace/probe.txt` matched both paths. Recreate the ignored workspace on demand after checkout.

### T04 — Validation blocked, 2026-12-12

Drafted `skills/interview-coach/SKILL.md` with the practice workflow and concise feedback rules. The skill-creator check `python3 /Users/tapan/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/interview-coach` exited 1 during startup with `ModuleNotFoundError: No module named 'yaml'`. The default, system and Homebrew Python interpreters all lacked PyYAML. The validator has yet to evaluate the skill. Resume by running the same check with a Python environment containing PyYAML, then review coverage against R03–R08 and R14 before marking T04 complete.

### T04 — 2026-12-12

Resolved the earlier validator dependency using the temporary environment. Ran `"$TMPDIR/tmp.iriywtcxOU/bin/python" /Users/tapan/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/interview-coach` and received `Skill is valid!`. Reviewed the six practice steps against R03–R08 and R14, covering original evidence, faithful translation, reference validation, bounded execution, attribution, complexity judgments and concise feedback.

### T05 — 2026-12-12

Added review, focus and reassessment to `skills/interview-coach/SKILL.md`. Reviewed R09–R13 against the three modes and the LLD rules. Repeated the T04 validator successfully and ran `test -f documents/04-coaching-workflows.md`. Behavioral acceptance checks remain scheduled later in P0.

### T06 — 2026-12-12

Added `skills/interview-coach/references/reasoning-taxonomy.md` and linked it from the skill. Used Python to compare the ordered first column with every backticked ID in the taxonomy section of `documents/04-coaching-workflows.md` and assert five populated columns per row. All 46 matched.

### T07 — 2026-12-12

Added `skills/interview-coach/references/assessment-rules.md` and linked it from the skill. Reviewed its complexity conventions, attribution, confidence, denominator and assistance rules against the contracts. The T04 validator passed and `test -f skills/interview-coach/references/../../../documents/03-data-contracts.md` resolved its contract link.

### T08 — 2026-12-12

**Discovery follow-up, 2026-12-13.** Codex CLI 0.177.4 initially returned zero matches for this checkout. Verified symlink support in a temporary directory, then added `.agents/skills/interview-coach` as a relative link to the canonical folder and updated README.md. A fresh `codex app-server --stdio` query using `skills/list` with `forceReload=true` returned one enabled repository skill from both the project root and its skills subdirectory. Both results resolved to the same canonical SKILL.md. The desktop picker was not inspected.

Selected the explicit project-instruction route allowed by the architecture. The current session received the repository instructions, listed no installed interview-coach skill and could read the canonical file using the terminal. `codex --version` reported 0.174.0-alpha.17. Updated `AGENTS.md` and `README.md`; Python resolved both documented invocation paths and verified the canonical skill name. This route uses no discovery adapter or protected configuration writes. Fresh-session reconstruction is separately tested in A17.

### T09 — 2026-12-12

Added `assets/problem.md` and `assets/metadata.json` under the canonical skill and linked them from `SKILL.md`. Compared metadata keys with the attempt contract and verified parsing with `python3 -m json.tool skills/interview-coach/assets/metadata.json`. Templates live outside learning history.

### T10 — 2026-12-12

Implemented the agent intake workflow in `references/submission.md` and linked it from `SKILL.md`. Walked through a submission missing only a space rationale: preserve the message, request only that rationale, leave declined claims unscored. Checked reference readability and ran the T04 validator. A01 end-to-end verification remains pending.

### T11 — 2026-12-12

Added `scripts/new_attempt.py` and linked the reservation and revision procedure from `references/submission.md`. Invoked the CLI in a `TemporaryDirectory`, wrote an original submission and issued eight concurrent reservations through a Python thread pool. Verified eight distinct new paths and unchanged original text.

### T12 — 2026-12-12

Added the translation procedure to `references/submission.md` and a synthetic submission with exact Java translation under `verification/fixtures/max-index/`. `javac -d "$d" verification/fixtures/max-index/candidate/Solution.java` succeeded with a temporary class directory. Traced [-5,-1] by hand: the specified zero initialization and strict update preserve the erroneous index 0. This was a compilation and manual trace check.

### T13 — 2026-12-12

Added `references/verification.md` to the skill and a versioned Java reference, derivation, verifier and validation record to the max-index fixture. The exact compile/run command in `reference/v001/validation.json` checked 120 arrays against a sorting oracle and exited successfully.

### T14 — 2026-12-12

Extended `references/verification.md` with test generation and comparator selection. Added four versioned max-index cases. A Python JSON check verified unique IDs, nonempty signed-int inputs and exact agreement between every allowed-index set and all maximal positions. The tie case accepts indices 0 and 2 and rejects 1.

### T15 — Candidate isolation blocked, 2026-12-12

The managed terminal permits repository writes. Repeated `sandbox-exec -p '(version 1)(allow default)(deny network*)' /usr/bin/true`; applying the nested sandbox failed with exit 71. `command -v` found none of docker, podman, container, lima, limactl, colima, bwrap or firejail. T13 exercised trusted reference code only. Candidate execution remains blocked until a restricted subprocess environment can be verified. Resume with an available local container or VM that exposes only disposable run files and disables networking, or an environment permitting a verified restricted host sandbox. Validate filesystem, network, timeout and output controls before candidate execution.

### T15 — 2026-12-12

Resolved the earlier blocker using approval for the Codex sandbox launcher itself. A trusted Java probe wrote scratch, was denied a project write and was denied an outbound TCP connection. The same profile denied reading AGENTS.md and creating a sibling temporary directory. Compiled the synthetic max-index candidate and versioned harness inside the restricted profile. All four JVMs exited 0 and printed 1, 0, 0, 0 respectively. The deadline probe exited 124 and the output probe stopped at 65,536 bytes (exit 153). Commands and profile are in the skill's references/execution.md and the fixture's execution transcript. Added tests/v001/TestRunner.java. This verification applies to the tested local macOS CLI.

### T16 — 2026-12-12

Added `scripts/save_results.py`, publication guidance and fixture results. Built the manifest from the actual transcript, verified all four inputs and exit codes, hashed frozen replay artifacts, and checked 3 passed / 1 failed. Retrying publication refused overwrite and omitting a case failed reconciliation. Published results are outside personal history.

### T17 — 2026-12-12

Added claim-judgment rules and the max-index complexity record. Checked against the submission and source, parsed with `python3 -m json.tool`: both claims and their rationales are correct despite the failed behavioral case. Feasibility is unknown without an explicit performance limit.

### T18 — 2026-12-12

Added observation recording rules and positive and negative max-index observations. Checked each linked artifact exists and both polarities are represented. T02 links the original zero baseline to the failing case; the separate strength links to the correct operation count.

### T19 — 2026-12-12

Added a grounded concise response and assistance-event procedure to `references/submission.md`. Compared 3/4 and claim judgments to the saved max-index records. Checked the skill with the temporary-environment validator and `git diff --check`.

### T20 — 2026-12-12

Ran A01–A10 on synthetic inputs. See verification/dsa/acceptance.md for each outcome and check type. Real sandboxed Java commands and outputs are preserved in run.txt and correction-run.txt. `python3 verification/dsa/check.py` passed. No personal records were used.

### T21 — 2026-12-12

Added `references/lld.md` and a synthetic reservation contract with two designs, a flawed variant and a design-only submission. Reviewed each against the intake fields; checked fixture readability and skill validation.

### T22 — 2026-12-12

Added LLD execution instructions, multi-file designs, the versioned public-method harness and a suite with independent transition expectations. Each design compiled and ran separately in the Codex sandbox. Exact commands and bounded outputs are saved in verification/lld/{entity,service,flawed}/execution.txt.

### T23 — 2026-12-12

Implemented tradeoff and design-only rules in `references/lld.md`. Checked both responsibility splits and the design-only limitations in `verification/lld/design-review.md` against the stated contract. Skill validation passed.

### T24 — 2026-12-12

Ran A11 and A12. `python3 verification/lld/check.py` reconciled both action sequences for all three implementations with the recorded traces. Both valid designs passed and the flawed design revived a cancelled reservation in both cases. The design-only review explicitly records no execution and unknown costs.

### T25 — 2026-12-12

Added file-based validated discovery in `scripts/history_records.py` and review routing in the skill. `python3 skills/interview-coach/scripts/history_records.py .` reported empty history. Repeated against a temporary interrupted attempt lacking metadata and obtained a path-specific exclusion.

### T26 — 2026-12-12

Added `scripts/progress.py` for subgroup metrics, accuracy, eligibility, attribution, micro/macro rates and distinct opportunities. Ran the CLI against the empty workspace with fixed timestamp and verified null independent correctness and zero records. Populated synthetic reconciliation follows at T31.

### T27 — 2026-12-12

Added the cross-problem review procedure, including denominator, original-source cross-check, supporting and opposing evidence, scope, confidence and prior reviews. Reviewed routing from SKILL.md and validated the skill.

### T28 — 2026-12-12

Added review publication, immutable snapshot and retry rules to `references/review.md`. Checked that the profile and reviews destinations exist. Synthetic regeneration and snapshot checks are performed at T31; real history is currently empty.

### T29 — 2026-12-12

Implemented focus-plan publication and linked it from the canonical skill. Checked the fields against the focus-plan contract and validated the skill. A synthetic focus artifact is checked during T31.

### T30 — 2026-12-12

Added the reassessment sequence, exposure and assistance rules, baseline comparison and outcome recording. Reviewed the learner-facing prompt boundary against A16 and validated the skill.

### T31 — 2026-12-12

`python3 verification/review/check.py` passed A13–A17 using temporary synthetic records, including 100 failures on one problem, a translation error, assisted revision, unseen reassessment and relocated replay. `git check-ignore workspace/probe.txt .env secret.pem` matched all paths. Strengthened history validation of case IDs, fields, exposure, observation fields and available replay hashes.

### T32 — 2026-12-12

Updated README.md with invocation, DSA and LLD examples, review/focus/reassessment, metrics commands, sandbox setup and Git/privacy guidance. Ran both documented evidence CLI commands from the root and verified execution and skill links.

### T33 — 2026-12-12

Completed P0 acceptance on 2026-12-12. Actual sandboxed Java runs, independent oracle checks and manual synthetic coaching scenarios are identified in verification/dsa/acceptance.md, verification/lld/design-review.md and verification/sandbox/checks.md. `python3 verification/check_p0.py` passed the complete recorded-run suite, including relocating four complete DSA/LLD evidence records and detecting an altered source digest. `python3 verification/review/check.py` also passed under PYTHONHASHSEED=1, 2 and 47 after fixing unstable tag order. Correction-chain regression confirms a corrected translation preserves its original independent opportunity. Parsed 20 fixture JSON files, checked Markdown links, validated the skill and ran `git diff --check`. The verified CLI requires approval for the restrictive sandbox launcher on this Mac. Other platforms need their own capability checks. Synthetic results establish workflow behavior only. P1 remains optional.

### T34 — 2026-12-12

Defined the read-only dashboard inputs, filter semantics, period and output in dashboard/README.md. Checked the metric producer and view contract are present.

### T35 — 2026-12-12

Built dashboard/render.py and dashboard/template.html, backed by exact period/round/assistance summaries from progress.py. `python3 dashboard/render.py` generated an offline report from the empty profile, and `python3 verification/check_p0.py` passed.

### T36 — 2026-12-12

A18 passed. `python3 verification/dashboard/check.py` generated a sparse report and a mixed DSA/LLD demo with 30 assessed attempts on 24 distinct problems and six assisted revisions. Verified source hashes before/after generation and reconciled cohort totals, 15/24 first independent correctness and empty filter results. Rendered the empty personal profile separately. Headless Chrome rendered the local preview and verified the December LLD 2/2 cohort and the empty assisted subset. P0 checks and `git diff --check` passed.

### T37 — 2026-12-14

Updated the PRD, file contracts, workflow and acceptance scenarios for the P2 override. Checked the new task sequence and ran `git diff --check`.

### T38 — 2026-12-14

Added `references/dsa-patterns.md`. Python verified 37 distinct technique families, five columns and three graduated prompts per row.

### T39 — 2026-12-14

Updated the skill, submission and LLD instructions and README. Checked the six fields and the ambiguous-index example against A19. The skill-creator `quick_validate.py skills/interview-coach` check passed.

### T40 — 2026-12-14

Linked the guide and added distinct recognition and applicability judgments to `assessment-rules.md`. Reviewed composite indexing and two valid missing-integer strategies. Skill validation passed.

### T41 — 2026-12-14

Added `references/hints.md` and removed the superseded opt-in hint flow. Checked H1–H3, assistance exceptions and reassessment routing. Skill validation passed.

### T42 — 2026-12-14

Added `scripts/hints.py`. Read-only inspection of the legacy RandomizedSet ledger showed one used slot despite two references. A synthetic Python subprocess check raced four H1 requests, then accepted H2 and H3 once and rejected another H3.

### T43 — 2026-12-14

Added immutable H3 opportunity snapshot and documented resolution evidence in `references/hints.md`. Repeated the concurrent request check and verified the third event includes the initial gap detail.

### T44 — 2026-12-14

Updated the canonical response sequence and README for one verified result, labeled hints and the terminal summary. Skill validation passed.

### T45 — 2026-12-14

Extended the v1 contract, template, intake and `history_records.py`. `python3 verification/check_p0.py` passed and `python3 skills/interview-coach/scripts/history_records.py .` recognized all four existing attempts without exclusions.

### T46 — 2026-12-14

Added `reuse_results.py` and revision instructions. In a temporary max-index fixture, `reuse(root, a, b)` reproduced the prior outcomes with provenance, then rejected a changed source. Existing execution controls remain mandatory for new runs.

### T47 — 2026-12-14

Added `coaching_metrics.py`, connected it to `progress.py` and extended review guidance. `python3 verification/check_p0.py` passed. Running progress on the existing history correctly retained four assessed attempts with zero new-format records.

### T48 — 2026-12-14

Extended the offline template and synthetic dashboard checks. `python3 verification/dashboard/check.py` passed for 30 attempts across 24 questions, including two successes at each hint level. Inspected the full demo with headless Chrome at 1280×2100.

### T49 — 2026-12-14

Added `verification/check_p2.py` and annotated the historical A01 intake rule. Ran `python3 verification/check_p0.py`, `python3 verification/dashboard/check.py`, `python3 verification/check_p2.py -v` (10 passed), skill validation, local link validation and `git diff --check`. The headless Chrome 410×920 filter check passed, including empty LLD/assisted and December DSA/assisted. A fresh Codex sandbox run using the max-index transcript and /Users denied passed the permission, deadline and output probes. The timed `javac` and four `java` invocations took 0.286 s and reproduced 1, 0, 0, 0. Verified analysis-only reuse took 1.65 ms on a sample run. The SHA-256 inventory of history matched before and after. Full agent latency targets of 60 s initial and 30 s revision require live coaching measurements. Synthetic checks verify records and helper behavior; natural-language judgment remains agent-driven.

### T50 — 2026-12-14

Updated project routing, the canonical skill, usage, workflow and contracts. Verified the project skill link, reference paths and Practice template default. The skill validator and `git diff --check` passed.

### T51 — 2026-12-14

Added Revision validation and mode-specific grades. Reused Practice-only hint enforcement and kept Revision out of independent metrics. `python3 verification/check_p2.py -v` passed 14 tests, including mode switching, direct DSA and design-only LLD grading, exclusions and correction handling. `python3 verification/check_p0.py` and `git diff --check` passed.

### T52 — 2026-12-14

Added overall, Practice and Revision grades to the offline dashboard. Ran `python3 verification/dashboard/check.py` on 30 synthetic attempts and reconciled 7/22 Practice plus 4/5 Revision to 11/27 overall, with three separate reassessments. Headless Chrome passed filter, empty-state and legacy snapshot checks at 1280 and 390 CSS pixels. P0 checks, all 14 coaching tests, skill validation and `git diff --check` passed. Verified the local dashboard against a temporary progress snapshot. All four existing attempts predate coaching verdicts and stay ungraded. History SHA-256 was unchanged. Conversational mode selection is specified by the skill and was not exercised in a separate live chat.

### T53 — 2026-12-14

Updated the canonical `SKILL.md`, `references/revision.md`, README, workflow and acceptance scenarios. Added DSA and LLD responses with separate outcome and cost judgments. Ran `"$TMPDIR/tmp.iriywtcxOU/bin/python" /Users/tapan/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/interview-coach`, Python link and whitespace checks, and `git diff --check`. All passed.

### T54 — 2026-12-14

Extended `verification/check_p2.py` to compare both Revision examples with recorded test counts and cost judgments, exercise partial, incorrect and blocked assessments, and check three unsuccessful submissions followed by another question. Fixed the example reader to stop at the next section heading. `python3 verification/check_p2.py` passed all 17 tests. `python3 verification/check_p0.py`, skill validation, the history SHA-256 comparison and `git diff --check` passed. The examples and disposable histories verify evidence and response structure. The no-prompt behavior was checked in the skill instructions and examples only, without a fresh live coaching chat.

### T55–T58 — Pseudocode approach support, 2026-12-19

Captured design decisions in `documents/ldr/0001-pseudocode-approach-support.md` before implementation. Added `skills/interview-coach/references/pseudocode.md` and updated `skills/interview-coach/SKILL.md`, `references/submission.md`, `references/assessment-rules.md`, `references/lld.md`, `references/revision.md`, `README.md`, `documents/03-data-contracts.md`, `documents/04-coaching-workflows.md`, `documents/05-implementation-plan.md`, and `documents/06-acceptance-tests.md`. Kept `schema_version: 1` JSON contracts and the offline dashboard unchanged. Added `verification/check_pseudocode.py` covering skill/link integrity, symlink resolution, and `A28–A30` (including real Corretto 21 `javac`/`java` execution of translated DSA and LLD pseudocode in disposable temporary directories, `save_results.publish`, `reuse_results.reuse`, Revision table pipe escaping, `agent_translation` superseding, and design-only LLD pseudocode). Ran `python3 verification/check_pseudocode.py -v` (4 passed), `python3 verification/check_p0.py`, `python3 verification/check_p2.py -v` (17 passed), `python3 verification/dashboard/check.py`, `git diff --check`, and before/after SHA-256 comparison of `history/` (96 files unchanged). Natural-language/pseudocode understanding in a fresh live coaching chat remains agent-driven.

### T59–T63 — Interactive visual Explain workflow, 2026-12-21

Recorded design decisions in `documents/ldr/0002-interactive-visual-explain.md`. Added strictly read-only signal inspector `skills/interview-coach/scripts/explain_signals.py` and canonical reference `skills/interview-coach/references/explain.md` (covering playable animation controls, per-pattern DSA and LLD visual simulation templates, Targeted vs. General guardrails, active-reassessment safeguards, brief rough-idea TC/SC rules, and portable HTML/Mermaid/ASCII rendering tiers). Updated `skills/interview-coach/SKILL.md`, `AGENTS.md`, `README.md`, `documents/04-coaching-workflows.md`, `documents/05-implementation-plan.md`, and `documents/06-acceptance-tests.md` while keeping `schema_version: 1` contracts, `hints.py`, `progress.py`, and `dashboard/` unchanged. Added `verification/check_explain.py` covering `A31–A34` in disposable histories plus read-only smoke checks on the workspace history (`all-one`, `first-missing-positive`, `randomized-set`, and unpracticed `subsets`). Ran `python3 verification/check_explain.py -v` (5 passed), `python3 verification/check_pseudocode.py -v` (4 passed), `python3 verification/check_p0.py`, `python3 verification/check_p2.py -v` (17 passed), `python3 verification/dashboard/check.py`, `git diff --check`, and before/after SHA-256 comparison of `history/` (96 files) and `profile/` (3 files) with zero mutations and clean `git diff HEAD -- history profile`. Live interactive HTML/visual generation in a fresh coaching chat remains agent-driven.

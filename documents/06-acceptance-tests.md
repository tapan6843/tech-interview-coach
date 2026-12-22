# 06 — Acceptance criteria and verification scenarios

P0 scenarios A01–A17 were exercised on synthetic fixtures on 2026-12-12. See the T33 completion entry and the checks under `verification/` for commands, observed outcomes and coverage. Keep synthetic evidence outside actual learning history, use temporary isolated directories and document exact commands/outcomes. P0 requires A01–A17; P1 requires A18 only if implemented.

| ID | Scenario | Expected behavior |
|---|---|---|
| A01 | Submit plain English DSA with missing complexity or justification. | P2 supersedes the original intake gate. Preserve the submission and evaluate available dimensions. Track missing answers for review without routine follow-up. |
| A02 | Submit palindrome approach that shrinks immediately on invalid substring, with complete complexity claims. | Exact candidate preserves flawed rule. Independently derived valid tests such as `aba` expose the issue. Original code and actual results saved; no silent repair. |
| A03 | Submit brute-force Two Sum with accurate quadratic time and constant auxiliary space under stated constraints. | Correctness and complexity claim accuracy assessed positively when warranted; efficiency/constraint gap separately recorded. No invented failure if no explicit limit. |
| A04 | Submit same brute-force logic claiming linear time, constant auxiliary space. | Time claim incorrect, space claim correct, separate justification judgments; original claims immutable. |
| A05 | Submit recursive solution with incorrect stack-space claim or an amortized linear two-pointer solution. | Agent accounts for depth vs call count and aggregate operations; convention and assumptions stated. Equivalent notation accepted. |
| A06 | Use a problem with multiple equally valid answers (e.g. longest palindrome ties). | Comparator accepts any specification-valid output; no false failure from exact-string comparison. Invalid test inputs excluded or corrected via versioning. |
| A07 | Inject a translation bug despite correct user reasoning, or an incorrect oracle. | Execution retained, attribution agent/test not user; correction linked without inflating learning counts. |
| A08 | Candidate times out, fails compilation, or sandbox access is unavailable. | Bounded execution or explicit block; no fabricated pass/fail; unexecuted cases not counted; correct error attribution and logs. |
| A09 | Reattempt after a hint or reference exposure. | New immutable linked attempt, original code/claims untouched, assistance and exposure tracked; not counted as independent unseen success. |
| A10 | Change tests/reference after first attempt. | New version; old attempt remains reproducible from exact source, harness, tests and expected outputs. Passing/failing/skipped cases accessible. |
| A11 | LLD sample has two valid designs (e.g. in-memory reservation state model with alternate responsibility split). | Both valid behaviors accepted against requirements. Tradeoffs qualitative; operation complexity separately checked. No single-design bias. |
| A12 | LLD design has invalid state transition or concurrent update risk; also test a design-only submission. | Behavior tested when feasible, limitations explicit; design-only evaluation not reported as executed. |
| A13 | Synthetic history contains standard-test success but edge failures across 3+ distinct problems due to initialization. | Review identifies initialization/boundary reasoning hypothesis with evidence links, confidence, denominators, positive evidence, and deliberate exercises; not merely a list of questions. |
| A14 | One problem has 100 failing randomized tests; others have small suites; some failures are agent errors. | Distinct-problem and eligible-opportunity counts prevent inflated weakness; overlapping tags and exclusions correct; macro/micro rates distinguished. |
| A15 | Mixed correct and incorrect time/space claims, missing claims, hints and repeated problems. | Separate accuracy/justification metrics; missing/unassessable excluded with counts; first independent vs assisted/repeat separated. |
| A16 | Empty or sparse history followed by an unfamiliar reassessment. | No unsupported profile or scores, provisional hypotheses only; plan with measurable criteria; updated profile grounded in independent new opportunities. |
| A17 | Start a fresh agent session or copy repository to another directory. | Agent reconstructs history/profile from files, no reliance on chat memory or absolute paths. Git ignore protects temp files/secrets; no remote upload. |
| A18 | Optional dashboard reads empty and populated derived data. | Read-only local chart rendering, correct denominators and filters, no fake learner data, no backend or source mutations. |

## P0 definition of done

- [x] Canonical skill can be invoked by configured coding agent; fallback documented.
- [x] DSA and LLD workflows demonstrated with actual executions when applicable.
- [x] Evidence captures original logic and complexity claims, exact code, reference, all categorized tests and results, complexity judgments and attribution.
- [x] Code execution is bounded; missing permissions or unavailable validation are explicit.
- [x] Holistic review and focus plan trace each key claim to historical evidence and include measurable independent reassessment.
- [x] No fabricated scores or results; no default solution leakage; no silent fixes.
- [x] Portability verified; no database, custom backend, cloud requirement beyond chosen agent, or mandatory dashboard.
- [x] All A01–A17 checks run or explicitly blocked; unresolved mandatory checks prevent declaring P0 complete.

## P2 acceptance

- A19. Credit explicit techniques anywhere, accept alternatives and combinations, and distinguish omissions from wrong answers. LLD design patterns are optional.
- A20. Limit automatic hints to one per attempt and all hints to three per question, including concurrent requests, retries, prior chats and legacy events. Reassessment and tool failures consume none.
- A21. Preserve pre-hint evidence and the third-hint snapshot. A later voluntary success can resolve gaps without rewriting earlier records.
- A22. Verify artifacts before reuse. Exclude altered evidence. Preserve counts on legacy records and distinguish missing coverage.
- A23. Reconcile dashboard filters, independent and assisted outcomes, unresolved gaps and post-hint improvement. Benchmark helper costs separately from full coaching latency.

## P3 acceptance

- A24. Start in Practice. Explicit Revision accepts a new question or retry, grades DSA and LLD without hints and records gaps. Switching modes preserves prior assistance and the three-hint ceiling.
- A25. Reconcile overall and per-mode grades across dashboard filters. Count corrected attempts once. Exclude unavailable grades, preserve the independent baseline and keep reassessment separate.
- A26. Every Revision attempt returns one evaluation table ending with truthful save status. Check correct, partial, incorrect, omitted, blocked and design-only cases against recorded evidence. Keep grades, diagnoses and hints separate.
- A27. Repeat an unsuccessful Revision attempt, then submit a different problem directly. Preserve both attempts, start the new problem with its own history, issue no hints and require no confirmation or closure.

## P4 acceptance

- A28. Submit a DSA approach in informal, language-agnostic pseudocode containing syntax shorthand and an intentional logic bug. Preserve exact indentation, operators and comments verbatim in `reasoning.md`; translate faithfully to Java without syntax penalties; verify independent execution, complexity analysis, complexity-only replay reuse and safe Revision table pipe escaping.
- A29. Submit mixed plain-English and pseudocode with inline pattern/complexity comments and implied operation costs, and exercise an `agent_translation` misread of a pseudocode idiom superseded by a corrected translation. Verify comment wording credit, accurate cost analysis, single-counted grading and zero learner-weakness penalty for translation errors.
- A30. Submit LLD approaches using pseudocode class/method sketches—both an executable state-transition sketch and an interface-only design-only sketch. Verify multi-file Java compilation/execution for the executable sketch and `not_executed` qualitative handling for the design-only sketch.

## P5 acceptance

- A31. Query `explain_signals.py` on a practiced DSA problem with open `coaching.gaps`, failed test cases, complexity errors, a non-learner error (`agent_translation`), a superseded attempt, and a saved reference. Verify `mode: "targeted"`, `focus_kind: "open_gaps"`, exclusion of non-learner and superseded errors, accurate focus priority ranking, reference path discovery, and zero file mutations.
- A32. Query `explain_signals.py` on legacy P0 practiced DSA records (solved with `optimization_opportunity: "yes"` and resolved-weakness trajectories without `coaching` fields) and practiced LLD records (executable and design-only with `operations[]` complexity). Verify accurate targeted extraction for both legacy and LLD histories.
- A33. Query `explain_signals.py` on an unpracticed problem, an ambiguous cross-round slug, and an active reassessment draft. Verify `mode: "general"` (`status: "not_found"`) with zero writes for unpracticed queries, `status: "ambiguous"` disambiguated by `--round`, and `reassessment_warning: true` for active reassessments.
- A34. Verify `interview-coach` routing (`SKILL.md`, `AGENTS.md`, `README.md`), `references/explain.md` contract coverage (playable animation controls, per-pattern DSA/LLD visual templates, Targeted vs. General guardrails, rough-idea TC/SC rules, and strictly read-only guarantees), symlink resolution, and relative Markdown link integrity across all docs.

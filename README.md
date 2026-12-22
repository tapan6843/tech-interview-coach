# Tech Interview Coach

A local-first reasoning coach for data structures and algorithms (DSA) and low-level design (LLD). You supply the approach, design and complexity reasoning. The coach implements it in Java, tests it, and keeps evidence for later reviews.

## Start a session

Open a chat in this project and select `interview-coach` in the skill picker. In Codex CLI or the IDE, type `$interview-coach`. The project link `.agents/skills/interview-coach` points to the canonical `skills/interview-coach/` directory. If the picker hasn't refreshed, restart Codex.

Project instructions in `AGENTS.md` also route practice, revision, review, focus, reassessment and explain to `skills/interview-coach/SKILL.md`. In another coding agent, explicitly ask it to read that file and follow the requested mode. Python 3.9+ supports the local evidence helpers. Use a JDK supporting the submitted source and a verified sandbox for execution. The bundled fixtures use Java 21.

**Practice** is the default in a new chat. Say `Revision mode` or include `Mode: Revision` with your submission to get a grade without hints. Say `Practice mode` to switch back. Editing an answer keeps the current mode.

Send a single message in free text or use this template.

```text
Type: DSA or LLD
Question: statement and constraints
Pattern: techniques identified (optional for LLD)
Approach: plain English, pseudocode, or both
TC: time and reasoning
SC: space and reasoning
```

You can write `Approach` (or a `Pseudocode:` section) in plain English, informal language-agnostic pseudocode (Python-like, Java-like, indented blocks, or fenced code), or a mix of both for DSA and LLD. Syntax shorthand such as untyped variables, `len(a)`, `a[-1]`, or missing semicolons is ignored while logical bugs and implied operation costs are preserved faithfully. A technique or rationale stated in your approach or inline comments counts. The coach records missing answers for the next review and asks at most one clarification for ambiguity that would change the evaluation.

Example DSA pseudocode snippet:

```text
Approach:
  // two pointers
  l = 0, r = len(nums) - 1
  while l < r:
    if nums[l] + nums[r] == target: return [l, r]
    ...
```

- **Practice LLD.** Provide requirements, object responsibilities, operations, workload and tradeoffs. Include costs and rationale for the important operations. A design-only submission can receive a qualitative review.
- **Review.** “Review my saved attempts across distinct problems. Show the evidence for recurring strengths and weaknesses.”
- **Focus.** “Use my review to plan three 30-minute practice sessions.”
- **Reassess.** “Give me an unfamiliar problem to reassess my current focus.” Exposure and assistance are recorded.
- **Explain (read-only).** “Explain `all-one`” or “Explain subsets.” Renders a concise, playable interactive visual walkthrough of the correct DSA or LLD approach (why it fits, animated state/pointer/queue/recursion/component stepper, brief rough-idea TC/SC, and a one-line cue). When you have already practiced or revised the problem, it focuses on your saved gaps without modifying `history/` or `assistance/`; when unpracticed, it gives a clean general walkthrough. See [interactive visual explain](skills/interview-coach/references/explain.md).

Expect one verified result with pattern, approach, test counts, time, space and save status. In Practice, a gap can trigger one automatic hint. Requested and automatic hints share a three-hint budget per question across chats. At hint three the coach saves open gaps for review. Voluntary revisions still receive evaluation. Independent reassessments are hint-free.

**Revision** returns an overall verdict and a [row-by-row evaluation](skills/interview-coach/references/revision.md) after every DSA or LLD attempt. The table shows your submission, the result and a brief assessment for each area. The response ends with the evidence status. Submit another attempt or move straight to a different question whenever you like. Revision stays active and your hint budget stays unchanged.

Overall grading counts successful attempts out of graded attempts across Practice and Revision. For example, two successes in three Practice attempts and one in two Revision attempts give **3/5 overall**. Inconclusive attempts and independent reassessments are separate. Revision never raises or lowers your first independent correctness rate.

## Evidence and execution

Attempts live under `history/<round>/<problem>/attempts/`. Original reasoning, revisions, exact source, versioned tests, reference validation, per-case results, complexity and observations remain available for replay. Current reports live in `profile/` and dated reviews in `reviews/`. Synthetic verification material lives under `verification/`.

The tested macOS route uses the Codex sandbox with a disposable write directory, denied project access and disabled networking. The launcher may require approval. See [execution instructions](skills/interview-coach/references/execution.md). A blocked run records its reason and skipped cases. Use the CLI to inspect saved evidence and preview current metrics:

```sh
python3 skills/interview-coach/scripts/history_records.py .
python3 skills/interview-coach/scripts/progress.py .
python3 skills/interview-coach/scripts/explain_signals.py . <problem>
```

## Portability and privacy

Copy the repository including the desired history to resume in a new session. Paths in records are project-relative. Keep Git commits, backup and remote publication under your control. A model provider may receive content the agent reads. Do not include confidential materials you lack permission to retain. Review [the architecture](documents/02-architecture.md) for the workspace layout and privacy model.

## Verification

Run the fixture checks from the repository root. The DSA and LLD checks reconcile recorded executions. Replay Java only with the bounded sandbox procedure and command records in the fixtures.

```sh
python3 verification/check_p0.py
python3 verification/dashboard/check.py
python3 verification/check_p2.py
python3 verification/check_pseudocode.py
python3 verification/check_explain.py
```

See [the implementation plan](documents/05-implementation-plan.md) for task status, executed checks and limitations. For the local offline dashboard and synthetic demo, see [dashboard usage](dashboard/README.md).

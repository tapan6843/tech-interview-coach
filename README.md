# Tech Interview Coach

A local-first reasoning coach for data structures and algorithms (DSA) and low-level design (LLD). You supply the approach, design and complexity reasoning. The coach implements it in Java, tests it, and keeps evidence for later reviews.

## Start a session

Open a chat in this project and select `interview-coach` in the skill picker. In Codex CLI or the IDE, type `$interview-coach`. The project link `.agents/skills/interview-coach` points to the canonical `skills/interview-coach/` directory. If the picker hasn't refreshed, restart Codex.

Project instructions in `AGENTS.md` also route practice, review, focus and reassessment to `skills/interview-coach/SKILL.md`. In another coding agent, explicitly ask it to read that file and follow the requested mode. Python 3.9+ supports the local evidence helpers. Use a JDK supporting the submitted source and a verified sandbox for execution. The bundled fixtures use Java 21.

- **Practice DSA.** “Practice this problem. [Statement and constraints.] My algorithm is … I think the time is … because … and auxiliary space is … because …”
- **Practice LLD.** Provide requirements, object responsibilities, operations, workload and tradeoffs. Include costs and rationale for the important operations. A design-only submission can receive a qualitative review.
- **Review.** “Review my saved attempts across distinct problems. Show the evidence for recurring strengths and weaknesses.”
- **Focus.** “Use my review to plan three 30-minute practice sessions.”
- **Reassess.** “Give me an unfamiliar problem to reassess my current focus.” Exposure and assistance are recorded.

## Evidence and execution

Attempts live under `history/<round>/<problem>/attempts/`. Original reasoning, revisions, exact source, versioned tests, reference validation, per-case results, complexity and observations remain available for replay. Current reports live in `profile/` and dated reviews in `reviews/`. Synthetic verification material lives under `verification/`.

The tested macOS route uses the Codex sandbox with a disposable write directory, denied project access and disabled networking. The launcher may require approval. See [execution instructions](skills/interview-coach/references/execution.md). A blocked run records its reason and skipped cases. Use the CLI to inspect saved evidence and preview current metrics:

```sh
python3 skills/interview-coach/scripts/history_records.py .
python3 skills/interview-coach/scripts/progress.py .
```

## Portability and privacy

Copy the repository including the desired history to resume in a new session. Paths in records are project-relative. Keep Git commits, backup and remote publication under your control. A model provider may receive content the agent reads. Do not include confidential materials you lack permission to retain. Review [the architecture](documents/02-architecture.md) for the workspace layout and privacy model.

## Verification

Run the fixture checks from the repository root. The DSA and LLD checks reconcile recorded executions. Replay Java only with the bounded sandbox procedure and command records in the fixtures.

```sh
python3 verification/check_p0.py
```

See [the implementation plan](documents/05-implementation-plan.md) for task status, executed checks and limitations. For the local offline dashboard and synthetic demo, see [dashboard usage](dashboard/README.md).

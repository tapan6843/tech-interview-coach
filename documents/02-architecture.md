# 02 — Architecture and workspace layout

## Locked decisions

Local-first file workspace; coding agent as replaceable invoker, interpreter, evaluator and executor; Git for portability; Java as default; Markdown and JSON for history and reports; optional dashboard after P0. No database or running service. The agent uses its existing terminal tools rather than a custom execution engine. Small scripts for repetitive checks/aggregation are allowed only if needed; standard-library tooling preferred.

## Target layout (implementation creates these paths)

```text
tech-interview-coach/
  AGENTS.md
  README.md
  .gitignore
  documents/
  skills/interview-coach/
    SKILL.md
    references/
      reasoning-taxonomy.md
      assessment-rules.md
  history/
    dsa/<problem-id>/
      problem.md
      reference/v001/
        Solution.java
        approach.md
        validation.json
      tests/v001/
        test-cases.json
        TestRunner.java
      attempts/001/
        reasoning.md
        metadata.json
        Solution.java
        results.json
        complexity.json
        observations.json
    lld/<problem-id>/
      problem.md
      reference/v001/...
      tests/v001/...
      attempts/001/...
  profile/
    learning-profile.md
    focus-plan.md
    progress.json
  reviews/
    YYYY-MM-DD-<id>.md
  workspace/                # ignored temporary execution files
  dashboard/                # P1 only
```

For LLD/multi-file solutions use `src/` within the attempt/reference instead of a single Java file. Store exact harness, fixtures and manifests used in versioned tests or attempt-scoped artifacts, referenced from results. Keep any necessary build metadata and dependencies pinned. If execution needs a helper, keep its source in the skill or a small `scripts/` folder; no long-running process.

The canonical skill lives in `skills/interview-coach/`. Codex's discovery integration should be implemented using the actual installed runtime's supported project skill location or explicit invocation; keep one authoritative copy of the rules and document how to invoke it. Other agents can read `AGENTS.md` and the canonical skill. No reliance on proprietary chat history.

## Evidence flow

1. Capture and freeze original submission, user complexity and exposure state.
2. Generate faithful candidate source and record material assumptions confirmed by the user. Freeze before inspecting reference/test expectations where feasible.
3. Generate tests independently from the specification; create and validate a reference, or record why verification remains provisional. For reassessment do not leak old reference or pattern to the learner.
4. Compile and run actual candidate with test runner. Capture structured results. Reconcile translation issues before assigning blame.
5. Independently analyze complexity of the submitted algorithm (not the reference); evaluate user claims. Persist raw evidence and derived observations.
6. Review records across problems, generate profile, metrics and focus plan. Reassess with unfamiliar tasks. Dashboard reads derived files only.

## Execution and safety

Require a working JDK and agent terminal permissions. Record Java/tool versions and commands. Use a temporary execution directory; enforce timeouts, bounded heap and output, restrict filesystem and network, and use the coding agent's sandbox or another available isolation boundary. A JVM heap limit is not a complete process-memory or OS sandbox. If isolation or execution is unavailable, do not bypass permissions: label the run blocked/not executed. Do not run destructive or external commands from generated code. Test oracle and candidate should not be able to alter each other's evidence; run separately when appropriate. Capture stdout/stderr boundedly, and clean temporary files without deleting history. Persist reproducible fixtures/seed and hashes or stable artifact references.

## Git and privacy

Commit skill, specifications and optionally personal history/reports to a private repo only by user choice. Ignore temporary/compiled files, secrets and dependencies. No automatic remote or push. Cloud model invocations may transmit relevant workspace content; local files do not imply local inference. A remote repository creates an additional copy. Prefer local Git plus user-managed private backup when privacy matters. Never include confidential employer code or interview materials that may not be retained. Use repo-relative paths and no machine-specific secrets.

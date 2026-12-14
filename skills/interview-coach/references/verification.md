# References and tests

Derive a reference from the versioned problem specification in its own reference/vNNN directory. Save exact source and approach.md with correctness reasoning, alternatives, assumptions and complexity. Before using expected outcomes, verify the reference with an independent method such as exhaustive enumeration against a simpler algorithm. In validation.json record the method, commands, status, actual outcome and limitations. If validation is unavailable, mark it provisional and withhold definitive wrong-answer judgments dependent on it. Keep candidate and reference compilation outputs separate.

Build tests from the specification independently of candidate branches. Choose normal cases and legal extremes; add randomized, adversarial and stress cases where relevant, preserving generator, seed and limits. Check constraints before assigning tags. Use exact equality only for uniquely specified representations. For nonunique answers validate legality and the required property or objective. Check that the comparator accepts valid alternatives and rejects illegal or suboptimal outputs. Save cases, derivations, harness and fixtures together under a new tests/vNNN and pin versions before execution.

Follow [bounded Java execution](execution.md) before compiling and running submissions.

## Fast revisions

Reuse a previously validated reference and suite when the specification, constraints and coverage still apply. Confirm the version links and hashes. Add a new version for new failure modes. For a code change rerun the candidate. Batch compatible independent cases in a bounded harness with fresh per-case state and recorded outcomes. Preserve individual process isolation when cases can interfere. Keep skipped cases explicit after interruption.

For a reasoning or complexity-only revision, create the linked draft, copy unchanged source files at the same relative locations, and run `python3 skills/interview-coach/scripts/reuse_results.py "$earlier" "$revision"`. Require the same validated reference, harness, input fixtures, and execution contract. If inputs differ, a hash is unavailable or the helper rejects reuse, perform a fresh isolated run. Results marked execution_reused retain the earlier commands, environment, timings and outputs. Label them reused in feedback. Always assess the new claims independently. Exclude reused behavioral cases from execution totals.

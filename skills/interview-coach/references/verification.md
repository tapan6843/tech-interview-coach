# References and tests

Derive a reference from the versioned problem specification in its own reference/vNNN directory. Save exact source and approach.md with correctness reasoning, alternatives, assumptions and complexity. Before using expected outcomes, verify the reference with an independent method such as exhaustive enumeration against a simpler algorithm. In validation.json record the method, commands, status, actual outcome and limitations. If validation is unavailable, mark it provisional and withhold definitive wrong-answer judgments dependent on it. Keep candidate and reference compilation outputs separate.

Build tests from the specification independently of candidate branches. Choose normal cases and legal extremes; add randomized, adversarial and stress cases where relevant, preserving generator, seed and limits. Check constraints before assigning tags. Use exact equality only for uniquely specified representations. For nonunique answers validate legality and the required property or objective. Check that the comparator accepts valid alternatives and rejects illegal or suboptimal outputs. Save cases, derivations, harness and fixtures together under a new tests/vNNN and pin versions before execution.

Follow [bounded Java execution](execution.md) before compiling and running submissions.

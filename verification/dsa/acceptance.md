# Synthetic DSA acceptance record

Historical P0 inputs and the neutral intake exchange are in submissions.md. Examples.java and run.txt preserve the executed A02–A04 candidate methods, exact inputs, commands, exits and outputs. The independent Python checks are in check.py. The macOS execution profile and limits are recorded in the max-index execution transcript. Use disposable copies when replaying.

| Scenario | Observed result and basis |
|---|---|
| A01 | Historical P0 behavior, superseded by the omission checks in verification/check_p2.py. Walked the incomplete submission through intake. Requested only the missing complexity and reasoning. The declined claims remain unscored. The temporary record check preserves the original. |
| A02 | The flawed sliding window returns a for aba. Independent substring enumeration finds aba. On bb the same candidate returns bb. |
| A03 | The pair scan returned 0,1 and none on the two fixtures. The quadratic time and constant auxiliary space claims and rationales are accurate. No performance requirement was given. |
| A04 | The revision reuses A03 execution. Time claim and rationale incorrect because the nested scan examines n(n−1)/2 pairs in the worst case. Space claim and rationale correct. Both original claims remain in submissions.md. |
| A05 | The recursive length submission has n+1 simultaneous frames. Linear time and justification correct. Constant auxiliary space and justification incorrect. This is an analytical check. |
| A06 | The predicate for the tied maximum accepts either 0 or 2. The bounds exclude empty arrays. check.py rechecks the frozen suite and its digests. |
| A07 | Under the separately supplied correct max-index reasoning, the injected translation returned 0 on [-5,-1]. Its corrected translation (reference/v001/Solution.java) returned 1. Preserve both runs. Attribute the first result in this scenario to agent_translation and count one learner submission. See correction-run.txt. |
| A08 | Incomplete.java failed compilation with exit 1. check.py publishes a two-case result with both skipped and null actuals. No pass/fail was assigned. |
| A09 | Walked the requested hint and subsequent revision in submissions.md through the linked-attempt procedure. The original flawed attempt stays independent only if its initial exposure permits. The revised attempt is assisted. check.py verifies directory reservation and revision linkage in scratch. |
| A10 | In scratch, check.py creates a second suite version, publishes a new result, verifies the original suite still has four cases, and compares the initial result and its exact artifact digests. |

These tests combine actual Java execution, deterministic fixture checks and manual synthetic coaching interactions. They measure implementation behavior only.

# Revision evaluation table

Reply in chat with the question title and learner attempt number, the existing overall verdict, one four-column Markdown table and the actual evidence status, in that order. Stop there. The learner can submit a retry or a different question directly. Never ask for a choice, close the session or start a new question automatically.

Count learner submissions for this problem across modes, including unsuccessful attempts. A translation or oracle correction retains the original attempt number. A different problem uses its own history and hint ledger. Keep Revision active.

## Populate the table

- Use the learner's wording or a faithful short summary. For pseudocode approaches, summarize the core steps faithfully on one line, escaping literal pipes (`|` and `||` as `\|` and `\|\|`) and flattening code fences and line breaks so the four-column table stays intact. Keep each assessment to one factual phrase. Omit solution details, suggested changes, corrected bounds and failing inputs. Do not penalize non-semantic pseudocode syntax shorthand in Approach or Design correctness; judge only actual logic/design defects or mark material ambiguities Inconclusive.
- Copy the saved verdict as **Success**, **Needs work** or **Inconclusive**. Never compute it from the number of green rows. If grading is blocked or unfinished, show **Inconclusive** and retain any supported component judgments.
- Use ✅ Correct, ❌ Incorrect, 🟡 Partially correct, ⚪ Missing, ⚪ Inconclusive or — Not applicable. For an omitted applicable answer, put “Not provided” in the submission column and mark it Missing. Use Inconclusive for ambiguous, unknown or unassessable evidence. Use Not applicable only for irrelevant dimensions.
- For DSA show all eight rows below. If pattern recognition and applicability differ, split Pattern into two rows. Assess the actual approach independently of the pattern and performance target. Judge each bound separately from its justification.
- For LLD use the design rows below. Evaluate only required behaviors and tradeoffs. Group operations only when claims, workload and judgments agree. Separate time, space and their justifications whenever results differ. Include applicable constraints. Leave optional design patterns ungraded.
- Show passed/executed counts, with failures, errors, timeouts and skipped cases identified separately when present. Label reused results. Use ✅ Passed for a fully verified suite and ❌ Failed for confirmed learner failures. Mark unresolved execution Inconclusive. For blocked runs show “Not run” and the reason. For a design-only submission show Not applicable for execution. Never count skips as executed or blame the learner for tool failures.
- For constraints use ✅ Met, ❌ Not met, Inconclusive or Not applicable according to feasibility. Keep test outcomes separate from feasibility.
- End with **Evidence saved ✓** only after verifying the saved attempt. If only a draft or blocked record was verified, name that status. If persistence failed, end with **Evidence not saved** and a brief reason. Do not claim a verified save when verification failed.

## DSA example

**Revision · Index of the maximum · Attempt 1**

**Overall verdict — Needs work**

| Evaluation | Your submission | Result | Assessment |
|---|---|---|---|
| Pattern | Left-to-right scan | ✅ Correct | Technique fits the problem |
| Approach | Track the best value and index | ❌ Incorrect | Returns a wrong index in one case |
| Test cases | 3/4 passed | ❌ Failed | 1 failed |
| Time complexity | O(n) | ✅ Correct | Matches the submitted algorithm |
| Space complexity | O(1) | ✅ Correct | Matches auxiliary storage |
| Time justification | One scan | ✅ Correct | Accounts for the work |
| Space justification | Fixed number of integers | ✅ Correct | Accounts for working storage |
| Constraints | No performance target given | ⚪ Inconclusive | Feasibility unknown |

**Evidence saved ✓**

## LLD example

**Revision · Reservation service · Attempt 1**

**Overall verdict — Needs work**

| Evaluation | Your submission | Result | Assessment |
|---|---|---|---|
| Requirements | Confirm and cancel | 🟡 Partially correct | One required behavior is unmet |
| Responsibilities | Service owns transitions | ✅ Correct | Ownership is clear |
| Design correctness | Allow confirmation after cancellation | ❌ Incorrect | Violates the state contract |
| Behavioral scenarios | 0/2 passed | ❌ Failed | 2 failed |
| Tradeoffs | No comparison required | — Not applicable | Outside the stated task |
| Operation complexity | Confirm and cancel take O(1) time and space | ✅ Correct | Both bounds hold for serial calls |
| Justifications | Single state value | ✅ Correct | Supports both bounds |
| Constraints | No performance target given | ⚪ Inconclusive | Feasibility unknown |

**Evidence saved ✓**

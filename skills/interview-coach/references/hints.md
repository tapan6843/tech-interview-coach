# Progressive practice hints

For Revision and Reassessment, read the ledger only. Preserve prior assistance without displaying old hints or issuing new ones. Switching modes never resets the budget. The following instructions apply to Practice only.

After freezing, testing, checking attribution and saving the attempt, choose the most consequential unresolved learner gap. Prioritize an invalid pattern or missing capability, then a correctness defect, then a cost error, then missing reasoning or identification. Record all gaps even when only one is discussed. If a solution meets requirements, treat optional optimizations as review material. Give no automatic hint after success, an inconclusive or blocked run, a translation repair or a test or infrastructure failure. Keep reassessments hint-free, including explicit hint requests during independent evaluation.

- H1 points to an overlooked operation or property.
- H2 probes the invariant or assumption that failed.
- H3 narrows the reasoning to a specific boundary or choice. Keep the answer private.

Use one short directional prompt, adapted to the latest revision. Avoid naming the missing technique or giving solution steps. For LLD ask about ownership, a transition, workload or failure path. For omitted analysis, prompt the relevant cost or working storage. Never repeat a previous hint. If the learner requests a full solution, record solution exposure before giving it and end independent scoring.

Allow one automatic hint per unsuccessful practice attempt. An explicit request can advance the level on the same attempt. Both draw from the same three-hint lifetime budget for the problem. H3 ends the loop. Save outstanding gaps immediately and give no further prompts. Evaluate a voluntary revision normally and record subsequent resolutions without another hint.

## Persistence protocol

Run these from the project root, substituting the numbered attempt path. On every submission, including a new chat, reserve the new directory under the existing problem and read the budget before filling its metadata.

```sh
python3 skills/interview-coach/scripts/hints.py "$attempt"
python3 skills/interview-coach/scripts/hints.py "$attempt" --issue 1 --target pattern_applicability --content 'Which operation requires positional access?'
```

The second line illustrates issuing a first hint. Use the returned used count plus one, the actual recorded skill ID and your single prompt. Append --requested only for a separate explicit request. Issue against the latest eligible evaluated attempt. Copy the pre-submission events into metadata.hints and set assistance accordingly, giving solution_exposed precedence. Record an explicit full solution via --solution-exposed. Preserve a solution event already on file. Issue only after validating saved results and coaching fields. Show only the successfully persisted prompt. On a collision, error or retry, reread the ledger, withhold new prompts and never automatically advance a level.

Hint three stores a snapshot of all open learning opportunities in the same immutable file. For later voluntary revisions preserve open gaps until evidence resolves them. Record resolved_skills with supporting observations in the new attempt. Report the outstanding skills at the cap without giving another clue or inviting retries. Record subsequent success as assisted and retain the original snapshot. Defer focus-plan changes to a requested review.

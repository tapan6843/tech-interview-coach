# DSA review · December 14, 2026

**Provisional first review** · Generated 2026-12-14T19:59:30.992131+00:00

All saved practice through December 14. Four assessed attempts on two DSA problems, all from December 13 Pacific time. No exclusions, no LLD attempts and no earlier review to compare.

## What to practice next

Before claiming constant time, name the exact operation and explain what it changes. Your space estimates were accurate on both first attempts. The difficulty appeared when an update could move several elements and invalidate saved positions.

## First attempts and revisions

| Problem | First attempt without hints | Later evidence |
| --- | --- | --- |
| First Missing Positive | [You clarified the return value](../history/dsa/first-missing-positive/attempts/001/reasoning.md) from `i+1` to `i` before feedback. [117/117 passed](../history/dsa/first-missing-positive/attempts/001/results.json), including T116 where all 100,000 positive values were present. | No revision or hint. Prior familiarity unknown. |
| RandomizedSet | [You assumed positional access to map keys](../history/dsa/randomized-set/attempts/001/reasoning.md). The [coach’s Java probe](../history/dsa/randomized-set/attempts/001/execution.json) could not compile that operation. All six tests were skipped. | You added a list before receiving a hint. [Attempt 2](../history/dsa/randomized-set/attempts/002/results.json) passed 6/8 with one wrong answer and one exception. After [one hint](../history/dsa/randomized-set/assistance/dsa-randomized-set-002-hint-001.json), [attempt 3](../history/dsa/randomized-set/attempts/003/results.json) passed 8/8 on the same suite. |

Both initial attempts involved neutral clarification and unknown prior exposure. No first attempt qualifies for a verified unfamiliar-problem score. The two revisions are repeat exposure. The hint-assisted success demonstrates improvement on this question. Independent transfer remains untested.

## What the evidence supports

**Space and time reasoning.** High confidence for these cases. You correctly justified linear storage on 2/2 first attempts by counting possible entries. Time claims and explanations were fully correct on 1/2 and partially correct on 1/2. Your [two-pass analysis](../history/dsa/first-missing-positive/attempts/001/complexity.json) accounted for average hash lookup, and you correctly identified average hash insertion and removal costs in [RandomizedSet](../history/dsa/randomized-set/attempts/001/complexity.json). Neither statement supplied an explicit efficiency limit.

**DSA updates.** In [your second removal procedure](../history/dsa/randomized-set/attempts/002/reasoning.md), finding a position was constant time. Removing from that position shifted later entries. In [T07](../history/dsa/randomized-set/attempts/002/observations.json), removing 20 from [10, 20, 30, 40] moved 30 to index 1 while its map entry still said 2. The next removal deleted 40, so the final draw returned 30. T08 accessed an invalid index. [Your revision](../history/dsa/randomized-set/attempts/003/reasoning.md) moved only the last value and updated its mapping. [Both traces](../history/dsa/randomized-set/attempts/003/observations.json) then returned their sole remaining members, 40 and 2. Equal selection probability follows from one slot per member and a uniform index.

**Confidence and limits.** High confidence in the observed failure mechanism. Moderate confidence that focusing on the cost of finding an index obscured the work of changing the list. Operation counting showed a gap on 1/2 problems across all attempts. Only one problem tested maintaining a map and list together, and you corrected it with assistance. No recurring weakness established. Look for repetition on at least three distinct independent problems before drawing a broader conclusion.

## Diagnostic exercise

On the next two unfamiliar problems involving updates, spend three minutes per problem before feedback. Name each library operation, state its cost and write one condition that must stay true. Trace two consecutive updates including a boundary case. Aim for accurate costs and a preserved condition on both problems without hints.

## Coverage

All four attempts predate structured coaching fields. Their absence carries no omission penalty. The original text and hint record support the findings above. No third-hint snapshot or solution exposure was recorded. Self-correction was recorded on two of three rated attempts, with one unknown. One of four attempts used a hint. These are attempt counts, not independent problem rates. [Progress metrics](../profile/progress.json) include mixed suites, so pooled pass rates cannot establish a trend.

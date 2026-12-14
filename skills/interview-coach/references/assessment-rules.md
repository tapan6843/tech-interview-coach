# Assessment rules

## DSA patterns

Record the learner’s exact technique wording and normalized IDs from the [internal guide](dsa-patterns.md). Map aliases such as HashMap and hash set to hash_lookup, depth-first search to dfs, and random positional access plus keyed updates to index_map. Allow additional documented IDs for alternatives. Judge recognition and applicability separately, using correct, partially_correct, incorrect, not_provided or not_assessable. Use not_applicable for LLD. Name recognition needs explicit evidence anywhere in the answer. An unnamed but demonstrably sound method can earn correct applicability with not_provided recognition. An unexplained label alone gives insufficient evidence for applicability.

Check the required operations, input guarantees, output equivalence and complexity constraints before judging. A set-based search for a missing integer is valid when linear extra storage is allowed. In-place placement is also valid. A hash map alone supports membership but lacks positional sampling. A map with a dense list can be appropriate even if a specific removal implementation shifts indices. Attribute that defect to the implementation. Separate recognition of a valid method from opportunities to optimize it.

## Complexity and feasibility

Analyze the frozen algorithm. Define input dimensions, default to worst-case time, include peak recursion depth in auxiliary space, and record output space separately. State the workload for LLD operations. Account for allocations, library calls and aggregate loop work. Identify assumptions for expected or amortized costs. Distinguish loose valid upper bounds from tight answers and accept equivalent notation. Judge each time and space claim and each justification separately using the [file contracts](../../../documents/03-data-contracts.md). A quadratic algorithm may earn correct complexity judgments even when it misses a performance requirement. Missing, ambiguous, nonterminating or inapplicable dimensions need explicit status and reason. Measurements supplement the derivation.

## Attribution and confidence

Trace a failing case through specification, oracle, harness, candidate and original reasoning. Preserve a correction with its supersedes link when a test or translation changes. Assign learner attribution only if the original submission supports it. Exclude infrastructure, oracle, translation and uncertain errors from confirmed gap counts. Record evidence for successes as well. Low confidence signals ambiguity or sparse evidence. Increase confidence with independently verified, diverse opportunities and check counterexamples. Three distinct eligible problems is a provisional recurrence guideline. Report severity separately.

## Eligibility and denominators

Grade Practice and Revision using the same verdict rules in the [file contracts](../../../documents/03-data-contracts.md). Count each graded learner submission once for the combined success rate. Exclude Revision from independent baselines even when it is the first saved attempt. A successful approach can earn behavioral credit while missing analysis leaves the submission grade at needs_work.

Group by distinct problem and skill opportunity. For a baseline select the first eligible independent attempt and distinguish unseen from seen or unknown exposure. Keep revisions, assisted attempts and translation retries separate. A neutral clarification supplies no solution information. A hint or exposed solution changes assistance even if the next run passes. Record self-correction only when evidence identifies who corrected what and when.

Publish the numerator, denominator, exclusions and evidence window per metric. Count only assessable claims for accuracy. For each tag, report execution coverage over scheduled cases, pass rate over eligible executed cases, and a macro average of eligible per-problem rates. Give overlapping tags their own denominators. Zero denominator yields null. Document treatment of errors/timeouts and exclude invalid tests. Compare like suites, rounds and assistance levels, or disclose differences. One hundred failures on one problem supply one affected problem for a particular skill.

Write complexity.json even when a behavioral case fails. Quote original claims and rationale, then derive the actual submitted algorithm’s costs under explicit variables and conventions. Record each accuracy and justification judgment separately. An accurate quadratic claim can coexist with a missed linear-time requirement. An efficient implementation can still have an incorrect claim. With no specified performance limit or insufficient workload evidence record feasibility as unknown.

For each supported observation save the contract fields in observations.json. Link the original claim, relevant source, and test ID or complexity judgment. If they disagree, inspect translation first. A faithful reproduction of a bad rule can support user_logic; a different translated rule implies agent_translation. An unverified oracle or ambiguous original statement precludes a confirmed user weakness. Use uncertain when the evidence cannot distinguish explanations. Count a skill at most once per distinct problem for recurrence.

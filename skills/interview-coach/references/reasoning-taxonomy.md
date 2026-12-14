# Reasoning taxonomy

Use each row as a hypothesis. Verify attribution against the original submission and consider counterevidence before counting a weakness. Preserve stable IDs and document aliases when extending the taxonomy.

| Skill ID | Observable strength | Possible failure signal | Counterevidence to check | Deliberate exercise |
|---|---|---|---|---|
| problem_comprehension | States the required output | Solves a different question | Specification changed | Restate the contract with an example |
| decomposition | Separates verifiable subproblems | Subtasks omit a dependency | Direct solution suffices | Draw dependency arrows |
| assumption_validation | Checks preconditions | Assumes sorted input | Ordering is guaranteed | List assumptions and locate guarantees |
| counterexample_thinking | Finds a valid falsifying input | Dismisses a legal counterexample | Input violates constraints | Minimize a failing input |
| boundary_reasoning | Explains smallest legal case | Fails at a legal endpoint | Endpoint excluded | Trace first and last legal cases |
| state_modeling | Names sufficient state | Merges distinguishable histories | Histories have identical futures | Find two histories needing different futures |
| invariant_reasoning | Explains preservation | Update breaks stated invariant | Invariant holds at another loop boundary | Write entry and exit assertions |
| complexity_analysis | Derives a bound from operations | Claim contradicts operation growth | Different stated cost model | Name dimensions and count work |
| tradeoff_reasoning | Connects cost to workload | Assumes improvement on all axes | Dominance follows from constraints | Compare two workload extremes |
| self_correction | Revises reasoning unaided | Repeats a documented error after checking | Revision followed a hint | Record the observation that triggered revision |
| communication | States executable decisions | Ambiguous update changes outcomes | Transcription lost detail | Explain the next step on a tie |
| optimization_reasoning | Identifies a costly repeated step | Proposed shortcut changes behavior | Shortcut preconditions guaranteed | Prove a shortcut preserves outputs |
| pattern_recognition | Identifies reusable structure | Misses equivalence after describing examples | Alternative approach works | Group problems by shared invariant |
| pattern_applicability | Checks pattern preconditions | Applies sliding window without required ordering | Monotonicity proven locally | Construct a precondition violation |
| data_structure_selection | Matches operations to representation | Chooses linear lookup assuming constant cost | Input size fixed | Tabulate required operations and costs |
| pointer_index_reasoning | Maintains legal index ranges | Skips or reuses an element | Intentional overlap | Trace indices on three elements |
| initialization | Establishes base state | Initial sentinel excludes a valid answer | Domain excludes sentinel collision | Test the initial state alone |
| termination | Shows decreasing measure | A branch repeats unchanged state | Input makes branch unreachable | Give each branch a progress measure |
| recursive_decomposition | Reduces to sufficient smaller inputs | Recursive result lacks required context | Context carried in arguments | Trace a two-level call tree |
| dp_state_transition | Derives next value from valid states | Uses a state too early | Layer intentionally updated in place | Derive dependencies before loop order |
| greedy_correctness | Justifies irreversible choice | Local optimum blocks global solution | Exchange argument holds | Try exchanging the first choice |
| monotonicity | Proves predicate changes direction once | Binary searches oscillating predicate | Restricted domain is monotone | Plot truth values over legal inputs |
| repeated_computation | Identifies duplicate subproblems | Recomputes assuming disjoint calls | Calls have distinct state | Label a call tree by full state |
| nested_iteration | Counts actual inner iterations | Multiplies bounds despite shared pointer | Pointer resets each iteration | Sum the inner trip counts |
| operation_counting | Includes copies and library calls | Treats growing slice as constant | Library returns a view | Annotate each operation cost |
| amortized_analysis | Bounds total work over a sequence | Assumes a costly resize each time | Capacity policy differs | Sum costs through two resizes |
| recurrence_analysis | Relates child sizes and local cost | Omits a recursive branch | Branches mutually exclusive | Derive recurrence from one call |
| stack_space | Uses maximum live call depth | Counts only local scalar variables | Iterative translation was faithful | Draw deepest simultaneous frames |
| auxiliary_space | Counts peak live working storage | Omits a growing collection | Collection is required output | Mark allocations and lifetimes |
| output_space | States result size separately | Claims constant output for materialized items | Output streams incrementally | Compare list and streaming outputs |
| constraint_awareness | Checks worst legal input against limits | Ignores explicit performance requirement | Limit absent | Estimate work at maximum size |
| numerical_overflow | Bounds intermediates | Multiplies before widening | Constraints bound the product | Trace extreme legal operands |
| time_space_tradeoff | Prices caching against memory | Assumes a table has constant space | Key domain bounded | Compare recomputation and memoization |
| requirement_discovery | Clarifies observable behaviors | Omits required cancellation | Cancellation outside scope | Write acceptance examples |
| domain_modeling | Represents meaningful entities and identity | Conflates distinct lifecycles | Identity intentionally shared | Trace creation and retirement |
| responsibility_allocation | Places invariant with owner | Two owners update inconsistently | Single transaction coordinates them | Assign each invariant an owner |
| abstraction | Interface describes required behavior | Interface leaks representation | Representation is contractual | Swap in an alternate implementation |
| coupling_cohesion | Groups related changes | One rule duplicated across modules | Independent policies differ | Trace one policy change |
| extensibility | Localizes a requested variation | New variant rewrites unrelated logic | Variation outside stated needs | Add one required variant on paper |
| state_transition | Defines legal transitions | Permits invalid transition | Requirements permit reversal | Construct a transition table |
| concurrency_reasoning | Identifies atomic operation | Interleaving loses an update | Execution serialized by contract | Interleave two calls by hand |
| failure_reasoning | Defines outcome on partial failure | Retry duplicates an effect | Dependency guarantees idempotence | Trace failure before and after commit |
| testability | Can observe specified outcomes | Tests require uncontrolled external state | A deterministic fixture exists | Specify a controllable dependency |
| simplicity | Uses components justified by requirements | Adds layers without distinct behavior | Layer enforces a required boundary | Remove one layer and trace impact |
| operation_efficiency | Analyzes each important operation | Hides a scan inside a cheap operation | Index serves the lookup | Count calls per operation |
| resource_efficiency | Bounds retained resources | Retains completed work indefinitely | Retention explicitly required | Trace release on completion and failure |

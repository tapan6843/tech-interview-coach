# Pseudocode interpretation and faithful translation

Accept plain English, informal pseudocode, or a mix of both under `Approach:` (as well as a `Pseudocode:` label, indented block, or fenced code block) for both DSA and LLD submissions. Treat Python-like, Java-like, C-like, and mathematical/CLRS notation (`<-`, `:=`, `..`, `≤`, `≠`) identically as reasoning expressions, not compilable source.

## Verbatim capture

Copy the learner's submission into `reasoning.md` without modifying indentation, blank lines, code fences, operators, punctuation, or inline comments. Indentation and delimiters carry control-flow meaning in pseudocode; never auto-format or silently repair syntax in the original learner text.

## Syntax tolerance versus logic preservation

Ignore non-semantic syntax shorthand and infer routine Java scaffolding from the problem signature. Do not penalize or treat as compile errors:

- Missing semicolons, braces, access modifiers, imports, or explicit variable types.
- Language-agnostic operations such as `len(a)`, `a[-1]`, `map[k]++`, `push`/`pop`/`append`/`add`/`remove`/`contains`/`size`/`empty`, `swap(a, b)`, `min`/`max`, `tuple`/`pair`, or `!=`/`<>`.
- Unambiguous assignment versus equality from context (e.g., `if x = 0` as comparison vs `x = 0` as assignment) and standard 0-based indexing when consistent throughout the snippet.

Document harmless normalized conventions in `confirmed_assumptions` or the Coach capture note without consuming the clarification round.

Never silently fix logical or efficiency defects expressed by the pseudocode. Preserve verbatim in the translated Java:

- Exact loop bounds and off-by-one expressions (`<` vs `<=`, `0..n` vs `0..n-1`, inclusive vs exclusive limits).
- Initializations, sentinels (such as `best = 0`), and missing empty, null, or single-element guards.
- Update ordering, mutation, aliasing, and missing copies or clones.
- Condition polarity (`>` vs `>=`, `&&` vs `||`), `break`/`continue`, and early returns.
- Integer versus floating-point division and potential overflow implied by the pseudocode.
- Expensive operations written inside loops (such as slicing/copying `a[l:r]`, string concatenation `s += c`, linear membership checks `x in list`, linear removals, or repeated sorting).

## Material ambiguities

Reserve the Practice single-clarification allowance (or `inconclusive` on affected dimensions in Revision) for ambiguities that can change behavioral outcomes or asymptotic complexity:

- Contradictory 0-based versus 1-based indexing.
- Ambiguous range inclusivity (`for i in 1..n`, `slice(l, r)`) when boundary cases depend on it.
- Unspecified heap ordering (min-heap vs max-heap), tie-breaking, or custom comparator.
- An abstract operation or helper whose backing structure or copy-versus-view semantics is unspecified and changes behavior or complexity (e.g., `remove(x)` on an unspecified collection, `find_min()` without a maintenance strategy, or `subarray(l, r)` as a copy vs index bounds).
- An undefined core helper function whose logic is the heart of the problem.
- Ambiguous indentation or block nesting that alters control flow (e.g., whether `return` sits inside or outside a loop).

## Pattern, complexity, and attribution

- **Patterns (DSA):** Credit explicit technique wording anywhere in the submission, including inline pseudocode comments (`// two pointers`, `# sliding window`) and unambiguous canonical data structures or techniques from the [internal pattern guide](dsa-patterns.md) (`HashMap`, `minHeap`, `Trie`). Quote the matched wording in `pattern.wording`. Generic variable names or unnamed control flow (such as two index variables `l, r` with no technique named) earn `applicability` without `recognition` (`not_provided`).
- **Complexity:** Derive worst-case time and auxiliary space from the actual operations implied by the pseudocode—including slices/copies, list membership scans, string concatenation, sorting, recursion call-stack depth, and LLD per-operation data-structure costs.
- **Translation audit:** Before freezing `Solution.java` or `src/`, map every translated Java block back to the exact pseudocode lines in `reasoning.md`. If a failure comes from misinterpreting a pseudocode idiom (e.g., translating Python `range(n)` as `i <= n`, misreading `a[-1]`, confusing `for x in arr` values with indices, or mismatching floor vs truncating division), attribute the failure to `agent_translation`—never `user_logic`—preserve the original record, and link a `supersedes` correction.

## LLD pseudocode

Accept class and interface sketches, field lists, method signatures, pseudocode method bodies, and state-transition blocks alongside prose. Translate executable sketches faithfully into multi-file Java under `src/` following [LLD practice](lld.md). Treat interface-only or representation-free pseudocode sketches as design-only (`execution_status: "not_executed"`) and mark unsupported complexity dimensions `not_assessable` or `not_applicable` with a reason.

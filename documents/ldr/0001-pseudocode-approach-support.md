# LDR-0001: Support Language-Agnostic Pseudocode Approaches (DSA and LLD)

- **Status:** Accepted
- **Date:** 2026-12-19
- **Scope:** DSA and LLD submissions across Practice, Revision, and Reassessment modes

## Context

[01-prd.md](../01-prd.md) allows the learner to submit *"plain-English logic or pseudocode"*, yet the canonical skill (`skills/interview-coach/SKILL.md`), its intake/translation/assessment references, the `README.md` template, and the verification suite currently specify and test plain-English prose only.

In real technical interview practice, learners frequently write informal pseudocode—or mix high-level English explanations with pseudocode loops, data-structure updates, or LLD class/method sketches. Without explicit coaching rules, an agent could either penalize harmless pseudocode syntax shorthand, silently fix off-by-one or cost bugs during Java translation, misattribute its own idiom misreadings to the learner, or break Revision Markdown tables when pseudocode contains operators such as `|` or `||`.

## Decision

1. **Support both DSA and LLD, including mixed input.** Accept plain English, informal pseudocode, or a mix of both under `Approach:` (as well as a `Pseudocode:` label or fenced/indented blocks) for DSA algorithms and LLD designs.
2. **Adopt flexible, language-agnostic syntax tolerance.** Accept Python-like, Java-like, C-like, and mathematical/CLRS-style pseudocode (`<-`, `:=`, `..`, `len(a)`, `a[-1]`, `map[k]++`, untyped variables, missing semicolons/braces, inferred problem-signature types, unambiguous `=` in conditionals). Ignore non-semantic syntax noise and document harmless conventions in `confirmed_assumptions` or the Coach capture note without consuming a clarification turn.
3. **Preserve logic faithfully and isolate material ambiguities.**
   - Save the learner's submission verbatim in `reasoning.md`, preserving exact indentation, blank lines, code fences, operators, and comments.
   - Translate pseudocode line-by-line into Java without silently repairing logic defects (loop bounds, off-by-one errors, initializations/sentinels, missing guards, update order, aliasing, or costly operations inside loops such as slicing/copying, list membership scans, string concatenation, or repeated sorting).
   - Treat material ambiguities (contradictory 0- vs. 1-based indexing, ambiguous range inclusivity, unspecified heap ordering/comparator/tie-breaking, abstract helpers whose backing structure or copy-vs-view semantics changes behavior or complexity, undefined core helpers, or ambiguous block nesting) under existing mode rules: at most one consolidated neutral clarification in Practice, or `inconclusive` on affected dimensions in Revision.
4. **Keep pattern recognition, complexity, and attribution rules consistent.**
   - Credit explicit technique wording anywhere in the submission, including inline pseudocode comments (e.g., `// two pointers`, `# sliding window`) and unambiguous canonical structures from `dsa-patterns.md` (e.g., `HashMap`, `minHeap`, `Trie`). Generic unnamed control flow (e.g., two index variables `l, r` with no technique named) earns `applicability` with `recognition = "not_provided"`.
   - Derive time and space complexity from the actual operations implied by the pseudocode.
   - Attribute coach misinterpretation of pseudocode idioms (e.g., translating Python `range(n)` as `<= n`, negative indexing, or floor vs. truncating division) to `agent_translation`—never `user_logic`—and record corrections via the existing `supersedes` chain.
5. **Handle LLD pseudocode according to executability.** Translate executable class/method/state-transition pseudocode into multi-file Java under `src/`. Evaluate interface-only or representation-free pseudocode sketches as design-only (`execution_status: "not_executed"`).
6. **Keep existing JSON schema (`schema_version: 1`) and dashboard unchanged.** Do not add an `approach_format` metadata field or dashboard slice. Keep Revision table rendering safe by summarizing pseudocode concisely on one line, escaping literal pipes (`|`, `||`), and flattening code fences/newlines.

## Alternatives Considered

- **DSA-only pseudocode support:** Rejected because LLD practice naturally uses class/interface sketches, method signatures, and state-transition pseudocode alongside prose.
- **Strict Java-leaning pseudocode syntax:** Rejected because the coach assesses algorithmic and design reasoning, not syntax memorization; penalizing informal syntax would conflict with the no-user-coding workflow in [01-prd.md](../01-prd.md) and R04/R07.
- **Track `approach_format` in `metadata.json`, `progress.py`, and `dashboard/`:** Rejected to avoid schema churn, metric fragmentation, and unnecessary complexity when no format-specific analytics are currently needed. An optional backward-compatible field can be added in a future LDR if desired.

## Consequences

- **Positive:** Learners can seamlessly use plain English, informal pseudocode, or both across DSA and LLD without syntax friction; existing history records, scripts, and the offline dashboard remain 100% backward-compatible; explicit translation and attribution guardrails protect grading fairness.
- **Tradeoffs:** Progress metrics do not break down accuracy by plain English vs. pseudocode; faithful translation still depends on agent discipline, mitigated by a dedicated `skills/interview-coach/references/pseudocode.md` reference and synthetic acceptance tests (`A28–A30`).

## References

- [01-prd.md](../01-prd.md)
- [03-data-contracts.md](../03-data-contracts.md)
- [04-coaching-workflows.md](../04-coaching-workflows.md)
- [05-implementation-plan.md](../05-implementation-plan.md)
- [06-acceptance-tests.md](../06-acceptance-tests.md)

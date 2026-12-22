# Interactive visual explain (read-only)

Explain a specific DSA or LLD problem concisely using a playable, interactive visual walkthrough of the **correct / optimal approach**. Keep explanations short, concrete, and focused on retention for the next interview.

## Strict read-only and mode guardrails

- **Never write to `history/`, `assistance/`, `profile/`, or `reviews/`.** Do not create draft attempts, emit hints, touch the three-hint budget, or write `solution.json`.
- **Do not switch the active submission mode.** If the learner was in Practice or Revision, keep that mode active for subsequent submissions.
- **Reassessment guard:** If `reassessment_warning` is `true` (or an independent reassessment is active in the current chat), warn briefly that viewing the explanation reveals the solution and wait for explicit confirmation before proceeding.
- **Prior-exposure note:** Because `Explain` is strictly read-only, add a short 1-line note when explaining an unpracticed problem that any future Practice or Reassessment attempt on it should be treated as `seen`.

## Step 1 — Inspect saved signals read-only

Run from the repository root before composing the explanation:

```sh
python3 skills/interview-coach/scripts/explain_signals.py . "<problem query>"
```

Pass `--round dsa` or `--round lld` if the learner specified the round or to resolve an `ambiguous` match.

Apply the two routing guardrails strictly based on the tool output:

1. **Practiced or revised with signals (`mode: "targeted"`):**
   - Read the latest `reasoning.md` and, when available, the latest validated `reference/vNNN/approach.md` (and `Solution.java` / `src/` or `solution/vNNN/`) so the explanation uses verified correct logic.
   - Ignore non-learner errors (`agent_translation`, `test_oracle`, `infrastructure`, `uncertain`)—never lecture the learner on a coach or harness mistake.
   - Tailor the explanation to `signals.focus_kind` and the top 1–3 `signals.focus_priorities`:
     - **`open_gaps`:** Anchor the visual walkthrough on the learner's unresolved pattern, invariant, boundary, state-transition, or complexity gaps. Prefer a concrete failing test input from `signals.failed_cases` (or a minimal version of it) and include a **"Your gap vs. Correct"** visual contrast at the critical step. Do not over-explain `signals.strengths` they already got right.
     - **`optimization_only`:** Acknowledge their working approach in one line and focus the visual walkthrough on *why* and *how* the optimal approach beats their submitted time or space bound.
     - **`resolved_reinforcement`:** Briefly acknowledge the fix from their later attempt and visually highlight the invariant that prevented their earlier mistake so it sticks next time.
     - **`clean_review`:** Acknowledge their clean solution briefly and give a crisp visual recap of the key invariant and complexity intuition.
2. **Not yet practiced (`mode: "general"`, `status: "not_found"` or zero attempts):**
   - Follow the general interactive visual explanation directly using the standard optimal approach.
   - Never fabricate prior attempts or drag unrelated problem gaps into the walkthrough.
3. **Ambiguous match (`status: "ambiguous"`):**
   - Ask the learner which matching problem ID / round they want explained before proceeding.

## Step 2 — Concise response structure (avoid lengthy prose)

Keep surrounding chat prose short and scannable—let the interactive visual carry the step-by-step mechanics:

1. **Header:** `Explain · <Problem Title> · Targeted` (or `General`). In Targeted mode, add 1 line naming the focus area(s) from saved signals.
2. **Why this approach fits (2–3 crisp bullets max):**
   - State the core pattern/technique (DSA) or design choice (LLD), the specific problem constraint or property that points to it, and why the naive alternative falls short.
3. **Playable interactive visual walkthrough (correct approach):**
   - Walk through a small, revealing concrete example step by step using the **correct / optimal approach**.
   - **Not static UML:** Build an animated simulation showing live state transitions with playback controls:
     - `Play / Pause`
     - `Speed` (`0.5x` / `1x` / `2x`)
     - `Prev / Next` step buttons + clickable timeline/scrubber
     - 1-sentence caption per step explaining *why* that transition preserves the invariant
     - In Targeted mode (`open_gaps` or `resolved_reinforcement`), badge the critical **Focus Step** and provide a `Your gap vs. Correct` toggle or side-by-side state diff at that step.
   - Choose the visual model that matches the algorithm or design family:
     - **Pointers / Sliding Window / Binary Search / Cyclic Placement:** Animated array cells with sliding `L` / `R` / `mid` pointer badges, highlighted active window or swap arc, and live variable readouts.
     - **BFS / DFS / Shortest Path / Grid:** Graph nodes or 2D grid cells transitioning `unvisited -> queued -> visiting -> visited` synced frame-by-frame with a live **Queue / Stack / PriorityQueue strip** (enqueue at back, dequeue from front, level markers).
     - **Recursion / Backtracking / Tree:** Animated SVG recursion tree growing and unwinding branch-by-branch synced with a **live Call Stack** and current path/output panel.
     - **Dynamic Programming / Prefix / Intervals:** Animated table or timeline where dependency arrows light up from the subproblems feeding the active cell.
     - **HashMap + Linked Structure / Heap / Design DSA:** Live key-to-node or key-to-index links showing exact pointer rewiring, bucket moves, or swap-with-last updates.
     - **LLD:** Interactive component + state-machine flow where `Play / Step` animates an incoming call across classes/services, mutates entity state, and visually shows how invalid transitions, concurrency guards, or failure paths are handled (alongside a compact responsibility overview).
4. **Time & Space Complexity (brief rough-idea intuition, 2–4 lines max):**
   - Give the headline TC and SC plus a short intuitive mental model built from the dominating building blocks—avoid textbook proofs or long recurrence algebra unless the learner asks to go deeper.
   - Example style: *"Recursion with 2 branches -> `2^n`, plus sorting/copying `O(n)` work -> overall `O(n · 2^n)`. Recursion depth is `n` -> `O(n)` auxiliary space."*
   - For LLD, list brief per-operation TC/SC for the key operations (e.g., `confirm` / `cancel`: `O(1)` time, `O(1)` extra space per call).
   - In Targeted mode with `signals.complexity.issues`, add one targeted 1-line callout addressing the exact mistake or missing rationale.
5. **Next-time cue (1 line):**
   - One memorable trigger or invariant check to recall in a future interview (anchored to the learner's recorded gap when targeted).

## Portable visual rendering tiers

- **Rich interactive HTML UI host (e.g., Antigravity `generative_ui`):** Create a self-contained HTML/SVG/JS stepper artifact in the host's artifact directory (never inside `history/` or tracked repo files). Embed inline when compact (`<= 450px` tall, single control bar) or link as a standalone side-pane artifact when larger space is needed (e.g., recursion trees, BFS grids, or multi-component LLD flows). Use host semantic theme tokens (`var(--foreground)`, `var(--card)`, `var(--primary)`, etc.) and avoid repeating long prose in chat.
- **Terminal / Markdown-only host (e.g., Codex CLI without inline HTML):** Render a compact visual diagram directly in chat (Mermaid flowchart/state diagram or clean ASCII step frames with a tight state table) so the explanation is immediately visual in the terminal. When browser playback is helpful, you may write a disposable, zero-CDN offline HTML animation **only** under gitignored `workspace/explain-<problem-id>.html` and provide its local path—never write to `history/`, `assistance/`, `profile/`, or `reviews/`.

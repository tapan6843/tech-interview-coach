# Repository instructions for coding agents

## Bootstrap / implementation mode

This repository contains approved plans, not a working coach yet. Before editing, read all files under `documents/`. Follow `05-implementation-plan.md` in order. Implement one small task at a time, validate it, then mark it complete in the plan. Keep changes reviewable. Do not mark tests as passed unless actually executed. Do not commit or push without the user's request. Preserve existing user data and unrelated changes.

The user owns the architecture decisions in `01-prd.md`. Do not introduce a database, backend service, custom execution engine, orchestration framework, cloud storage, or dashboard dependency in P0. The canonical skill must be portable; verify the current coding agent's actual skill discovery and permission mechanism locally before creating any adapter. Do not duplicate the coaching rules across agent integrations.

## Runtime behavior

For practice, revision, review, focus, reassessment and explain requests, read and follow `skills/interview-coach/SKILL.md` from the repository root. Explain is strictly read-only and must never modify `history/`, `assistance/`, `profile/` or `reviews/`. In Practice and Revision, the user provides the algorithm and their time/space complexity and justification. The agent must not silently repair or optimize the logic, provide unsolicited full solutions, fabricate execution, or attribute its own translation errors to the user. Persist original evidence; give concise attempt feedback and detailed cross-problem coaching only on request. Do not expose references during an independent assessment. No remote upload of personal history without explicit permission.

## Engineering discipline

Prefer plain Markdown, JSON, Java and Git. Use the available terminal for compilation and execution; enforce appropriate isolation and bounded execution. Use small deterministic helpers only where needed for reliable metrics or validation. Keep paths relative and portable. Record unsupported features or failed checks honestly. If a proposed change conflicts with the locked scope, explain the conflict before changing the design.

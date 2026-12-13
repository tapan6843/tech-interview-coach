# Tech Interview Coach

A local-first, agent-driven personal reasoning coach for DSA and LLD interview preparation. This repository starts with the approved specifications; implementation is intentionally left to Codex.

## Start here

1. Read `AGENTS.md` for the implementation instructions.
2. Read `documents/01-prd.md` and `documents/02-architecture.md` for the locked scope.
3. Read `documents/03-data-contracts.md` and `documents/04-coaching-workflows.md` for behavior and evidence requirements.
4. Implement the atomic tasks in `documents/05-implementation-plan.md` in order. Validate against `documents/06-acceptance-tests.md`.

The dashboard is optional P1. There is no database, custom backend, hosted service, or required custom execution engine. Java is the default implementation language; the coding agent translates and executes the user's reasoning with local tools.

## On your machine

Open a coding agent in this directory. Ask it to read `AGENTS.md` and all documents, then implement P0 task by task. Do not begin P1 until P0 acceptance criteria pass.

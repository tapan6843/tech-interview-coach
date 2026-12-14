# Learner revision of dsa-randomized-set-002 — 2026-12-13T19:14:19.280338-08:00

Order does not matter. We can replace the val to be removed with the last val, update the index of last val in map and then remove the last element from list and remove the original val from map. TC O(1) SC O(n)

## Coach notes

After hint 1. Retain previous insertion, sampling, guards, average-time convention, hashing and storage rationale from attempts 001 and 002. Only removal changes.

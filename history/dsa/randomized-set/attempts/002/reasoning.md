# Learner revision of dsa-randomized-set-001 — 2026-12-13T16:44:23.396505-08:00

Update

- We store val and index in the map&#x20;
- We separate ArrayList which also store the val&#x20;
- Random will be generate a random number prodive the value from the list 

## Coach clarification — 2026-12-13T16:44:23.396505-08:00

How are the list and map updated on insert and removal, including a middle removal? What time per operation and total space do you claim for this revision, and why?

## Learner clarification — 2026-12-13T16:55:32.357220-08:00

1. Insert - we store val -> lastIndex (calculated from list size) in map and list we store the val
2. Remove - Get the index from map for val that needs to be removed. Get the last value from the list. Now remove the val based on the index and update last element index in map and also remove the val from the map&#x20;
3. TC: average o(1) SC: o(n)

## Coach clarification — 2026-12-13T16:55:32.357220-08:00

What exact list changes and map index updates occur during removal? Why is each operation average O(1) and total space O(n)?

## Learner clarification — 2026-12-13T16:58:49-08:00

1.Removal

- Get index for 20
- Get lastVal from the list&#x20;
- list.remove(index) - step-1
- map.update(lastVal, list.size-1) -> last value&#x20;
- map.remove(removalval)

2.Complexity

- Everything is handled via index so o(1) and space is handling the all the elements o(n)
